---
name: flightradar24
description: Fetch, map and analyze flight tracks with pyfr24, a client for the Flightradar24 API. Use when working with flight numbers, callsigns, ADS-B tracks, aircraft registrations or tail numbers, flight paths, overflight and aircraft noise analysis, airport traffic, or when the user mentions pyfr24, Flightradar24, FR24, or asks about a specific flight in the news.
compatibility: Requires Python 3.9+, the pyfr24 package and a Flightradar24 API subscription
license: MIT
metadata:
  author: Matt Stiles
  version: "1.0.0"
---

# Flightradar24 flight tracks with pyfr24

Pyfr24 turns a flight number and a date into publication-ready graphics and GIS
files. One command does the lookup, fetches the ADS-B track and writes a map, two
charts, a CSV, two GeoJSONs, a KML and a summary JSON.

## Setup

```bash
pip install pyfr24
export FLIGHTRADAR_API_KEY="your_token"     # or pass --token
export MAPBOX_TOKEN="pk.your_token"         # only for Mapbox backgrounds
```

The Python client also accepts `FR24_API_TOKEN`. Without a token the CLI prompts
for one interactively, which will hang an automated run, so set the variable.

## Pick the right entry point

Start from what you have, not from the command list.

| You have | Use | Notes |
|---|---|---|
| Flight number and date | `smart-export` | The main path. Looks up the flight, disambiguates, exports everything |
| An FR24 flight ID | `export-flight` | Skips the lookup |
| A registration or tail number | `flight-ids` | Returns full flight records, then export the one you want |
| A place and a time window | See [RECIPES.md](RECIPES.md) | Overflight analysis, built on the Python API |
| A live tail number | `live-flights` | Current position only |
| A live bounding box | `flight-positions` | Everything airborne in the box, right now |
| An airport or airline code | `airport-info`, `airline-info` | Static reference data |

## Quick start

```bash
# A flight from the news: number plus date
pyfr24 smart-export --flight NZ6 --date 2026-08-27 \
                    --timezone "America/Los_Angeles" \
                    --background esri-satellite \
                    --format png,svg

# Several matches that day, no prompt (for scripts)
pyfr24 smart-export --flight UA2151 --date 2025-04-22 --auto-select latest

# Every flight one aircraft flew, then export one of them
pyfr24 flight-ids -R N216MH -f 2025-01-01 -t 2025-01-14 -o n216mh.json
pyfr24 export-flight -i 39a84c3c -o data/n216mh_39a84c3c
```

Without `--auto-select`, `smart-export` prints the day's matching flights and
prompts for a choice. `--auto-select` takes `latest`, `earliest` or an index.

## What an export contains

Output lands in `data/<FLIGHT>_<DATE>_<ORIG>-<DEST>_<ID>/` unless `--output-dir`
says otherwise.

| File | What it is |
|---|---|
| `map.png` | Flight path over a basemap, 2166 x 1218 at 16:9 |
| `speed.png`, `altitude.png` | Ground speed and altitude over time, same frame |
| `data.csv` | One row per ping: `timestamp, lat, lon, alt, gspeed, vspeed, track, squawk, callsign, source` |
| `points.geojson`, `line.geojson` | The track as points and as a LineString, for QGIS or Mapbox |
| `track.kml` | The path for Google Earth |
| `toplines.json` | Flight ID, route, registration, aircraft type, departure and arrival times |

`--format png,svg` writes each graphic twice. SVG keeps the route and the type as
vectors with live text, so labels stay editable in Illustrator; the basemap is an
embedded raster, because tiles are raster.

## Graphics options

Same flags on `export-flight` and `smart-export`.

- `--background`: `osm` (default, labels cities at national zooms), `esri-light` (quiet canvas, lets the route carry the map), `esri-dark`, `esri-street`, `esri-topo`, `esri-satellite`, `esri-natgeo`, `opentopo`. With a token, `mapbox-light`, `mapbox-dark`, `mapbox-satellite` and the rest, or `mapbox-owner/styleid` for a style of your own.
- `--aspect`: `16:9` (default), `3:2`, `4:3`, `1:1`, `9:16`. The saved file matches exactly; the map extent grows to fill the frame rather than the frame shrinking to the data.
- `--format`: `png` (default), `svg`, `pdf`, comma separated.
- `--timezone`: any IANA zone. This rewrites the timestamps in `data.csv`, the GeoJSONs and `toplines.json`, not just the axis labels, so downstream code can't assume UTC afterward.

## Read the graphics honestly

These behaviors are deliberate, and worth explaining to an editor who asks:

- **A broken line means missing coverage**, not a missing aircraft. Receivers lose aircraft over open ocean, and pyfr24 lifts the pen rather than ruling a straight line through hours of nothing. An Auckland-to-Los Angeles flight legitimately renders as fragments.
- **A gap in a chart means the same thing.** A missing altitude reading is plotted as missing, not as zero.
- **A dot is an end that reached the ground**, at the first or last fix, which is near the runway rather than the terminal, so it can sit a mile or two from the airport on a tight zoom.
- **An arrowhead is an aircraft that was still flying**, turned the way it was last heading. Labeled "In flight" when the flight hadn't landed, "Last contact" when the track ran out before it did, and "First contact" at a start picked up mid-air. Either way the airport code is withheld, because the aircraft wasn't there. Check `in_progress` in `toplines.json`, where `arrival_time` is null for a flight still up.
- **A reading that couldn't be true is dropped, not drawn.** A lone 30-knot ping at 35,000 feet goes; a sustained emergency descent stays, because its neighbors disagree with each other. Each drop is logged, so `-v` will show you what went.
- **"Some speeds are estimated" in a source line** means much of the track was multilaterated, where speed is inferred from signal timing rather than read off the transponder. Expect swings of a couple hundred knots that the aircraft didn't make. Don't quote a peak speed off that chart.
- **The chart is ground speed, so wind is in it.** A turn at cruise can drop it 100 knots or more with no braking at all, because the aircraft trades a tailwind for a headwind. To separate the two, compare the fastest and slowest readings through the turn: on reciprocal headings, their mean is roughly the airspeed and half their difference is roughly the wind. DL691 on Aug. 28, 2026 fell from 517 to 372 knots in a hold south of Buffalo, which works out to about 444 knots through the air and a 72-knot tailwind given up. "The jet slowed sharply" would have been wrong.

## Watch out for

- **The summary endpoint caps a query at 14 days.** A longer span has to be requested in windows. The API returns a 400 with "cannot exceed 14 days" rather than truncating.
- **`get_flight_ids_by_registration` returns complete flight records, not IDs**, despite the name. There's no need for a follow-up summary call.
- **Historical airport boards aren't in the API.** `flight-positions` and `live-flights` are live only, so "which flights landed at LAX last Tuesday" has to start from a list gathered elsewhere.
- **Calls are metered.** Each export is two calls, a summary lookup and a track fetch. Re-run against the files on disk, not the API.
- **Timestamps arrive in UTC**, and a flight that departs late in the day locally may sit on the next UTC date. Try the neighboring date when a lookup comes back empty.
- **`smart_export_flight` writes files as a side effect.** To look a flight up without exporting, call `get_flight_summary_full` directly; see [RECIPES.md](RECIPES.md).

## Analysis in Python

```python
from pyfr24 import FR24API

api = FR24API()  # reads FLIGHTRADAR_API_KEY

# Look up a flight without exporting anything
summary = api.get_flight_summary_full(
    flights='NZ6',
    flight_datetime_from='2026-08-27T00:00:00Z',
    flight_datetime_to='2026-08-27T23:59:59Z',
)
flight = summary['data'][0]

# Then pull the track
tracks = api.get_flight_tracks(flight['fr24_id'])
```

`get_flight_tracks` returns either a list whose first element holds `tracks` or a
dict with a `tracks` key, so unwrap defensively.

For overflight and noise analysis, batch exports, fleet work and reading an
export back into pandas, see [RECIPES.md](RECIPES.md).

## Related skills

- **hangarbay**: FAA registry lookups. Take the `registration` from `toplines.json` to find the owner, make and model.
- **graphics-style**: house color, type and chart conventions, if a pyfr24 graphic is being rebuilt in D3 or restyled.
- **gis-datasets**: boundaries and basemap layers for putting a track in QGIS with the GeoJSON exports.

## Repository

Source at `~/github/pyfr24`, docs at [pyfr24.readthedocs.io](https://pyfr24.readthedocs.io/).

- `pyfr24/client.py`: API calls and `export_flight_data`
- `pyfr24/viz.py`: all map and chart rendering, plus reusable helpers (`gap_indices`, `unwrap_longitudes`, `to_web_mercator`)
- `pyfr24/cli.py`: the subcommands
- `planning.md`: roadmap and known limitations
