"""Loads and checks the fashion week data for the website."""
import pandas as pd

import model

DATA = model.HERE / "data"


def load(trends, sources):
    cities = pd.read_csv(DATA / "cities.csv", sep="|")
    brands = pd.read_csv(DATA / "brands.csv", sep="|", keep_default_na=False)
    stats = pd.read_csv(DATA / "city_stats.csv")
    seasons = pd.read_csv(DATA / "season_stats.csv")
    media = pd.read_csv(DATA / "media_value.csv")
    src = pd.read_csv(DATA / "week_sources.csv", sep="|")
    ids = {t: i for i, t in enumerate(trends)}
    links = {**dict(zip(sources.source_id, zip(sources.publisher, sources.url))),
             **dict(zip(src.id, zip(src.publisher, src.url)))}

    bad = {
        "trend": (set(brands.trend) - {""} | set(cities.look)) - set(ids),
        "source": (set(brands.source) | set(cities.source)) - set(links),
        "city": (set(brands.city) | set(stats.city) | set(seasons.city)) - set(cities.city),
        "season": set(brands.season) - {"SS27", "FW26"},
    }
    if any(bad.values()):
        raise ValueError(f"unknown names in the fashion week data: {bad}")
    if (brands.groupby("brand").city.nunique() > 1).any():
        raise ValueError("a brand is listed under two cities")

    num = lambda v: None if pd.isna(v) else float(v)
    return {
        "cities": [{"name": c.city, "dates": c.dates, "looks": int(c.looks), "designers": int(c.designers),
                    "look": ids[c.look], "line": c.line, "detail": c.detail, "u": links[c.source][1]}
                   for c in cities.itertuples()],
        "measures": {m: [[r.city, float(r.share), num(r.change)] for r in g.itertuples()]
                     for m, g in stats.groupby("measure", sort=False)},
        "seasons": {m: [[r.city, float(r.fw26), float(r.ss27)] for r in g.itertuples()]
                    for m, g in seasons.groupby("measure", sort=False)},
        "media": {g: [[r.brand, float(r.value)] for r in d.itertuples()] for g, d in media.groupby("group")},
        "brands": [{"name": b, "city": g.city.iloc[0],
                    "items": [{"s": r.season, "t": ids.get(r.trend), "n": r.note,
                               "p": links[r.source][0], "u": links[r.source][1]} for r in g.itertuples()]}
                   for b, g in brands.groupby("brand", sort=False)],
        "sources": [{"p": s.publisher, "t": s.title, "u": s.url, "partial": s.access != "full page"}
                    for s in src.itertuples()],
    }
