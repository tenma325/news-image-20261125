# The World in One Day: 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/tenma325/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/tenma325/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

An entry for the make.fun bounty **"Sum up 25 November's world news in one image"** (`news-image-20261125`).

## The image

`entry.png` is a single 1024×1024 editorial illustration that compresses the world news of 25 November 2026 into six panels around a globe, each with a short headline so the day reads from the picture alone:

- **Markets surge** — Nvidia reinstated Jensen Huang as chief executive and global stocks rallied, with the S&P 500 and Nasdaq posting their best day in over a year.
- **Climate summit ends without a fossil-fuel deal** — the UN climate summit (COP31, Antalya) closed without adopting its pact, split over fossil fuels and climate finance.
- **UN chief urges global AI safety rules** — Secretary-General António Guterres called for a multilateral framework to manage AI risks.
- **NATO warns over reports of a nuclear satellite** — NATO responded to reports that Russia could place a nuclear weapon in orbit, vowing to defend space.
- **Ukraine: power plant hit, air-defence race goes on** — the Zaporizhzhia nuclear plant lost external power after an attack while Ukraine scaled up air-defence production and awaited Patriot deliveries.
- **Nepal: 5.6 earthquake near the China border** — a magnitude 5.6 earthquake struck Koshi province, near the border with China.

The stories were selected from several independent reports of the day, among them Principia's daily edition and Horizon's world news and markets summary for 25 November 2026, the South China Morning Post world desk, and Ukrinform's economy coverage.

## Running the entry

`main.py` uses only the Python 3 standard library. It checks that `entry.png` is the expected PNG, copies it to `/output/entry.png`, and verifies the copy. No network, no randomness — the output bytes are identical on every run.

```bash
python3 main.py
# writes /output/entry.png
```

Set `ENTRY_OUTPUT_PATH` to redirect the output when testing locally.

## Limits

This is a snapshot of one day as reported on 25 November 2026; later corrections are not reflected. Six stories were chosen for legibility — the day held more news than one image can.

## License

MIT — see [LICENSE](LICENSE).
