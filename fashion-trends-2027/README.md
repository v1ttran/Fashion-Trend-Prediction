# 2027 fashion trend predictor

A small, just-for-fun model that ranks 31 possible 2027 fashion trends by how much published evidence supports each one. Data was collected on 25 December 2026.

![Top 15 trends](output/top_trends.png)

## Run it

```bash
pip install -r requirements.txt
python model.py
```

This rewrites `output/predictions.csv` and `output/top_trends.png`.

## The website

`site/index.html` is an interactive lookbook: one illustrated look per trend, with its fabric, score and sources, and sliders to re-rank the trends yourself.

```bash
python build_site.py --serve
```

Python builds the whole page from the model's data. `swatches.py` draws the fabrics, `looks.py` draws the figures that wear them, `site_template.html` holds the layout and browser script, and `views/` holds the Fashion weeks and Math tabs, and `data/style_notes.csv` holds the descriptions and styling tips, which are suggestions and not evidence. Re-run it after changing any data or weights.

The Fashion weeks tab uses `data/city_stats.csv` and `data/season_stats.csv` (T-Fashion runway counts), `data/media_value.csv` (Launchmetrics and Lefty) and `data/brands.csv` (what published reports said each label showed). `weeks.py` loads and checks them. They don't affect the trend scores, and a trend missing from a brand only means the reports used here didn't mention it.

## How the score works

Each trend gets four signals from 0 to 1, combined into a score from 0 to 100.

| Signal | Weight | What it measures |
|---|---|---|
| `runway` | 45% | Average coverage across six publishers' Spring/Summer 2027 reports |
| `forecast` | 20% | Strongest support from FashionUnited (Fall/Winter 2027/28), WGSN x Coloro or Pantone |
| `search` | 20% | Median growth of related Pinterest searches, on a log scale |
| `history` | 15% | Average coverage across four 2026 trend reports |

In `data/evidence.csv`, a source scores 1 if it names the trend and 0.5 if it only mentions it. Two articles from one publisher count once.

The model then runs 10,000 simulations that vary the weights and resample the runway publishers. `rank_low` and `rank_high` cover the middle 80% of those runs, and `top10_share` is how often a trend lands in the top 10. That measures how stable the ranking is, not the chance that a trend happens.

## Limits

- This is a scoring model, not a trained one. The weights and the 1 / 0.5 coding are judgment calls.
- It has not been tested against real 2027 outcomes, sales or wear data.
- Colors have an advantage, because WGSN and Pantone only forecast colors.
- Pinterest published numbers for a limited set of terms. A trend with no listed term scores 0 on search, even if people do search for it. Nail, hair, makeup and tattoo terms were left out.
- L'Officiel, Essence, WGSN and Pantone were read as excerpts, so their coverage may be undercounted. See `access` in `data/sources.csv`.
- The sources are mostly English-language and focus on womenswear.

## Change it

- Edit `WEIGHTS` in `model.py` to change what matters most.
- Add rows to `data/sources.csv` and `data/evidence.csv` to include another report.
- Add a new trend to `data/trends.csv` first, then its evidence.
