# Drone range by ZIP

Enter a US ZIP code to see its distance from Havana, which of four long-range drone models could reach it on paper, and the flight time for each.

This shows theoretical reach only. It is not a threat rating or an alert tool. As of December 28, 2026, no drone model is publicly confirmed in Cuba.

## Run it

1. Open a terminal in this folder.
2. Run `python3 -m http.server 8000`.
3. Open http://localhost:8000 in a browser.

Opening `index.html` directly will not work, because the page loads its data files over HTTP.

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole page: layout, styles and logic |
| `zips.csv` | ZIP code, latitude, longitude, city, state |
| `map.json` | Simplified map outlines |
| `scripts/` | Rebuilds the two data files |

## Drone figures

| Drone | Lower range | Highest claim | Speed |
|---|---|---|---|
| Shahed-131 | 435 mi | 559 mi | 112 mph |
| Shahed-136 | 620 mi | 1,553 mi | 115 mph |
| FP-1 (Ukrainian, comparison only) | 621 mi | 994 mi | 87 to 112 mph |
| FP-1ER (Ukrainian, comparison only) | 1,553 mi | 2,113 mi | 87 to 112 mph |

To change them, edit the `D` array near the top of the script in `index.html`.

Sources: [Cuba range map](https://adversariesintheamericas.com/cuba-map/), [Kyiv Independent](https://kyivindependent.com/everything-we-know-about-russias-drones-including-the-ones-that-reached-poland-2), [Covert Shores](https://www.hisutton.com/FP-1-Drone.html), [Defender Media](https://thedefender.media/en/2026/07/new-fire-point-fp1-3400/).

## Limits

- Distance runs from central Havana to the center of the ZIP area.
- Times assume a straight line at cruise speed, with no wind, detours or air defenses.
- Alaska, Hawaii and Puerto Rico get results but no map pin.

## Rebuild the data

1. Run `npm install`.
2. Install NumPy: `pip install numpy`.
3. Run `npm run build`.

Third-party data licenses are in `THIRD_PARTY_LICENSES.txt`.
