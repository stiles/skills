# Pyfr24 recipes

Longer patterns that don't fit a single CLI call. All of them assume
`FLIGHTRADAR_API_KEY` is set.

## Look up a flight without exporting

`smart_export_flight` writes a directory of files as a side effect, so it's the
wrong tool when you only want the flight ID or the metadata. Go to the summary
endpoint instead.

```python
from pyfr24 import FR24API

api = FR24API()

def find_flights(flight_number, date):
    """Every flight matching a number on one UTC day, newest first."""
    summary = api.get_flight_summary_full(
        flights=flight_number,
        flight_datetime_from=f"{date}T00:00:00Z",
        flight_datetime_to=f"{date}T23:59:59Z",
    )
    return sorted(summary.get('data', []),
                  key=lambda f: f.get('datetime_takeoff') or '',
                  reverse=True)

for flight in find_flights('NZ6', '2026-08-27'):
    print(flight['fr24_id'], flight['orig_icao'], flight['dest_icao'],
          flight['datetime_takeoff'], flight['reg'], flight['type'])
```

Useful fields on each record: `fr24_id`, `flight`, `callsign`, `reg`, `type`,
`orig_icao`, `dest_icao`, `dest_icao_actual`, `datetime_takeoff`,
`datetime_landed`, `first_seen`, `last_seen`, `hex`, `flight_ended`.

## Fetch a track

```python
def get_tracks(flight_id):
    """Track points for a flight, whichever shape the API returns."""
    data = api.get_flight_tracks(flight_id)
    if isinstance(data, list):
        if len(data) == 1 and isinstance(data[0], dict) and 'tracks' in data[0]:
            return data[0]['tracks']
        return data
    return data.get('tracks', []) if isinstance(data, dict) else []
```

Each point carries `timestamp` (UTC ISO), `lat`, `lon`, `alt` (feet),
`gspeed` (knots), `vspeed`, `track` (heading), `squawk`, `callsign` and `source`.

## Which flights passed over a place

The overflight question behind most aircraft noise stories. The API has no
historical airport board, so the list of candidate flights has to come from
somewhere else — the Flightradar24 website's arrivals or departures board for the
date, a schedule, or a live capture you ran earlier.

```python
import math
from datetime import datetime

def distance_nm(lat1, lon1, lat2, lon2):
    """Great-circle distance in nautical miles."""
    radius = 3440.065
    lat1, lon1, lat2, lon2 = map(math.radians, (lat1, lon1, lat2, lon2))
    a = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * radius * math.asin(min(1.0, math.sqrt(a)))

def parse(timestamp):
    return datetime.fromisoformat(timestamp.replace('Z', '+00:00'))

def closest_approach(tracks, lat, lon, window=None):
    """The track point that came nearest a location, with its distance.

    `window` is an optional (start, end) pair of UTC ISO strings, for asking
    about a specific hour rather than the whole flight.
    """
    if window:
        start, end = parse(window[0]), parse(window[1])
        tracks = [t for t in tracks
                  if t.get('timestamp') and start <= parse(t['timestamp']) <= end]

    candidates = [(distance_nm(lat, lon, t['lat'], t['lon']), t)
                  for t in tracks if t.get('lat') is not None and t.get('lon') is not None]
    return min(candidates, default=(None, None))

# One school, one morning, a list of arrivals gathered from the FR24 board
SCHOOL = (33.935972, -118.366503)
WINDOW = ('2025-11-02T16:20:00Z', '2025-11-02T18:15:00Z')
RADIUS_NM = 4.0

overflights = []
for number in ['AA1660', 'DL1216', 'UA2113']:
    matches = find_flights(number, '2025-11-02')
    if not matches:
        continue

    distance, point = closest_approach(get_tracks(matches[0]['fr24_id']),
                                       *SCHOOL, window=WINDOW)
    if distance is not None and distance <= RADIUS_NM:
        overflights.append({
            'flight': number,
            'flight_id': matches[0]['fr24_id'],
            'distance_nm': round(distance, 2),
            'altitude_ft': point.get('alt'),
            'time': point.get('timestamp'),
        })

for row in sorted(overflights, key=lambda r: r['time']):
    print(f"{row['flight']:8} {row['distance_nm']:5.2f} nm  {row['altitude_ft']:6} ft  {row['time']}")
```

Two calls per flight, so a hundred candidates is two hundred calls. Save the
results to JSON and iterate on the analysis from the file.

A worked version of this, for arrivals over a school near LAX, is in the repo at
`examples/check_lax_arrivals.py`.

## Batch exports

```python
flights = [('AA1660', '2025-11-02'), ('DL1216', '2025-11-02'), ('UA2113', '2025-11-02')]

for number, date in flights:
    result = api.smart_export_flight(
        flight_number=number,
        date=date,
        auto_select='latest',
        background='esri-light',
        aspect='16:9',
        formats=('png', 'svg'),
        timezone='America/Los_Angeles',
    )
    if result.get('error'):
        print(f"{number}: {result['error']}")
    else:
        print(f"{number}: {result['output_dir']}")
```

`smart_export_flight` returns a dict with `output_dir`, `selected`, `options` and
sometimes `error`. With several matches and no `auto_select`, it exports nothing
and hands back `options` for the caller to choose from.

## Every flight an aircraft flew, across a long span

The summary endpoint rejects a range wider than 14 days, so walk it in windows.

```python
from datetime import date, timedelta

def flights_by_registration(registration, start, end, window_days=14):
    """Complete flight records across any span, in 14-day requests."""
    start, end = date.fromisoformat(start), date.fromisoformat(end)
    records = []

    while start <= end:
        stop = min(start + timedelta(days=window_days - 1), end)
        response = api.get_flight_ids_by_registration(
            registration, start.isoformat(), stop.isoformat(),
        )
        records.extend(response.get('data', []))
        start = stop + timedelta(days=1)

    return records

records = flights_by_registration('N216MH', '2025-01-01', '2025-03-31')
print(f"{len(records)} flights")
```

Despite the name, `get_flight_ids_by_registration` returns full records, so no
follow-up call is needed. Pair the `reg` field with the **hangarbay** skill to
pull the registered owner, make and model.

## Read an export back into pandas

```python
import pandas as pd

df = pd.read_csv('data/NZ6_2026-08-27_NZAA-KLAX_41601381/data.csv',
                 parse_dates=['timestamp'])

df['minutes'] = (df.timestamp - df.timestamp.iloc[0]).dt.total_seconds() / 60
print(df.alt.max(), 'ft peak')
print(df.gspeed.max(), 'knots peak')

# Where coverage dropped out
gaps = df.timestamp.diff().dt.total_seconds()
print(df.loc[gaps > 300, 'timestamp'])
```

If the export used `--timezone`, these timestamps are already local, not UTC.

## Re-render graphics without spending a call

The plotting functions take plain track dicts, so a saved `points.geojson` is
enough to restyle a graphic, try another background or fix a headline.

```python
import json

from pyfr24.viz import plot_flight_map, plot_altitude_chart

source = 'data/NZ6_2026-08-27_NZAA-KLAX_41601381'
tracks = [f['properties'] for f in json.load(open(f'{source}/points.geojson'))['features']]

plot_flight_map(
    tracks, '41601381',
    fig_filename='out/map.png',
    flight_number='NZ6', origin='NZAA', destination='KLAX',
    background='esri-satellite',
    aspect='3:2',
    formats=('png', 'svg'),
    headline='The flight lost coverage for hours over the South Pacific',
    dek='Aug. 27, 2026',
    source='Source: Flightradar24; basemap by Esri',
)

plot_altitude_chart(tracks, '41601381', 'out/altitude.png',
                    flight_number='NZ6', origin='NZAA', destination='KLAX')
```

`headline`, `dek` and `source` each fall back to something built from the data
when omitted. Other arguments worth knowing:

- `zoom`: force a basemap zoom level instead of letting it be chosen
- `pad_factor`: padding around the route before the aspect ratio is fitted
- `gap_seconds`: what counts as lost coverage, in seconds, instead of scaling to the track
- `endpoints=False`: drop the origin and destination markers
- `in_progress=True`: the flight hadn't landed, so the end of the line is drawn as an arrowhead labeled "In flight" and the dek says "still in the air". `smart-export` sets this from the summary record; re-rendering from disk, you have to pass it, since a saved track carries no flight status.
- `dpi`: 200 by default

## Inspect the gap and projection logic

The helpers behind the map are importable, which is handy for checking what a
graphic is claiming before it goes out.

```python
import pandas as pd

from pyfr24.viz import gap_indices, gap_threshold_seconds, unwrap_longitudes

timestamps = [pd.to_datetime(t['timestamp']) for t in tracks]
positions = [(t['lat'], t['lon']) for t in tracks]

print(f"gap threshold: {gap_threshold_seconds(timestamps):.0f}s")
for i in sorted(gap_indices(timestamps, positions)):
    print('break after', timestamps[i], '->', timestamps[i + 1])

# Longitudes past 180 mean the route crosses the antimeridian
print(max(unwrap_longitudes([t['lon'] for t in tracks])))
```

## Audit a track's data quality

Worth a look before quoting a number off a chart, or when a chart looks wrong.

```python
from pyfr24.viz import SPIKE_LIMITS, implausible_indices, mlat_share

for field in ('gspeed', 'alt'):
    readings = [t.get(field) for t in tracks]
    for i in sorted(implausible_indices(readings, SPIKE_LIMITS[field])):
        print(f"{field} at {tracks[i]['timestamp']}: "
              f"{readings[i-1]} -> {readings[i]} -> {readings[i+1]} (dropped)")

# Above 0.1 the speed chart carries a note that its readings are estimated
print(f"multilaterated: {mlat_share(tracks):.0%}")

# How much of the track ended up in the air rather than at an airport
last = tracks[-1]
print(f"last fix: {last['alt']} ft, heading {last['track']}")
```
