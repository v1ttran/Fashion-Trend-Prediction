"""Turn the model's data into a one-file website.

python build_site.py           writes site/index.html
python build_site.py --serve   also opens it at http://localhost:8000
"""
import argparse
import functools
import http.server
import json

import numpy as np
import pandas as pd

import looks
import model
import swatches
import weeks

SIMS, SEED = 10_000, 2027


def site_data():
    trends, sources, ev, search = model.load()
    f, runway = model.features(trends, sources, ev, search)
    _, ranks = model.simulate(f, runway, SIMS, SEED)
    low, high = np.percentile(ranks, [10, 90], axis=1).round().astype(int)
    n = len(trends)
    # How often each trend landed on each rank, as whole percentages.
    spread = np.stack([(ranks == k).mean(axis=1) for k in range(1, n + 1)], axis=1) * 100
    parts = {role: model.matrix(ev, sources, trends, role, key)
             for role, key in (("runway", "publisher"), ("forecast", "publisher"), ("history", "source_id"))}
    titles = sources.set_index("source_id")
    label = {"history": lambda c: f"{titles.publisher[c]} {titles.season[c]}"}
    notes = pd.read_csv(model.HERE / "data" / "style_notes.csv", sep="|").set_index("trend")
    if set(notes.index) != set(trends.trend):
        raise ValueError(f"style_notes.csv mismatch: {set(notes.index) ^ set(trends.trend)}")

    items = []
    for i, r in enumerate(trends.itertuples()):
        e = ev[(ev.trend == r.trend)]
        items.append({
            "id": i, "name": r.trend, "cat": r.category,
            "look": notes.look[r.trend], "wear": notes.wear[r.trend],
            "sig": {k: float(f.at[r.trend, k]) for k in model.WEIGHTS},
            "low": int(low[i]), "high": int(high[i]), "isNew": bool(f.at[r.trend, "history"] == 0),
            "ev": [{"p": x.publisher, "s": x.season, "n": x.note, "full": x.strength == 1, "u": x.url}
                   for x in e.itertuples()],
            "parts": {role: m.loc[r.trend].tolist() for role, m in parts.items()},
            "spread": [round(float(x), 1) for x in spread[i]],
            "terms": [[x.term, int(x.pct_growth)] for x in search[search.trend == r.trend].itertuples()],
        })
    src = [{"p": s.publisher, "t": s.title, "s": str(s.season), "u": s.url, "partial": s.access != "full page"}
           for s in sources.itertuples()]
    top = search.groupby("trend").pct_growth.median()
    return {"trends": items, "weights": model.WEIGHTS, "sources": src,
            "cols": {role: [label.get(role, str)(c) for c in m.columns] for role, m in parts.items()},
            "topSearch": [top.idxmax(), float(top.max())],
            "check": round(float(f.history.rank().corr(f.runway.rank())), 2),
            "weeks": weeks.load(list(trends.trend), sources)}


def build():
    data = site_data()
    page = (model.HERE / "site_template.html").read_text(encoding="utf-8")
    for part in ("weeks", "math"):
        page = page.replace("{{" + part.upper() + "}}", (model.HERE / "views" / f"{part}.html").read_text(encoding="utf-8"))
    page = page.replace("{{VIEWJS}}", (model.HERE / "views" / "views.js").read_text(encoding="utf-8"))
    # "<\/" keeps any "</script>" inside the data from ending the script early.
    page = page.replace("{{DATA}}", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    page = page.replace("{{PATTERNS}}", swatches.defs([t["name"] for t in data["trends"]]))
    page = page.replace("{{FIGURES}}", looks.symbols([t["name"] for t in data["trends"]]))
    page = page.replace("{{COUNT}}", str(len(data["trends"])))
    out = model.HERE / "site" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--serve", action="store_true")
    p.add_argument("--port", type=int, default=8000)
    a = p.parse_args()
    out = build()
    print(f"Wrote {out}")
    if a.serve:
        print(f"Open http://localhost:{a.port}  (Ctrl+C to stop)")
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out.parent))
        try:
            http.server.ThreadingHTTPServer(("127.0.0.1", a.port), handler).serve_forever()
        except KeyboardInterrupt:
            pass
