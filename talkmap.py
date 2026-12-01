# NOTE B: There is frontmatter and python-frontmatter that are different packages. You need the second one. Run through argo-venv
# Edits _talks/talkmap; run from base

# MapLibre cluster map of talk locations
#
# The _talks/ directory contains .md files of all your talks. This reads the
# location YAML field from each .md file and writes the coordinates to
# _talks/talkmap/org-locations.js, which _talks/talkmap/map.html displays.
#
# Talks already in org-locations.js are not geocoded again. Only new talks are
# looked up with geopy/Nominatim. If a location cannot be found, the script
# stops with an error and writes nothing.
#
# Usage:
#   python talkmap.py          geocode new talks and rewrite the map
#   python talkmap.py --check  only check that every talk is on the map
import argparse
import glob
import json
import sys
import time
from pathlib import Path

import frontmatter
from geopy import Nominatim

# Set the default timeout, in seconds
TIMEOUT = 15

TALKMAP_DIR = Path("_talks/talkmap")
LOCATIONS_PATH = TALKMAP_DIR / "org-locations.js"
MAP_PATH = TALKMAP_DIR / "map.html"
JS_PREFIX = "var addressPoints = "

# B: overpass.ch vector tiles (MapLibre style)
OVERPASS_KEY = "ovp_OeUOgK1oOvpvA2ANf2oRDAzbPGtUlFi6"
STYLE_URL = f"https://api.overpass.ch/v1/{OVERPASS_KEY}/maps/styles/marine.json?lang=en&hillshade=1"


def read_talks():
    """Return [(description, location)] for every talk with a location, in file order."""
    talks = []
    for file in sorted(glob.glob("_talks/*.md")):
        data = frontmatter.load(file).to_dict()

        # Press on if the location is not present
        if 'location' not in data:
            continue

        # B: I'm not filling in the venue part of the json. If ever included, edit here.
        # venue = data['venue'].strip()
        venue = ""
        title = data['title'].strip()
        location = data['location'].strip()
        talks.append((f"{title}<br />{venue}; {location}", location))
    return talks


def read_locations():
    """Return {description: [lat, lon]} from the current org-locations.js."""
    if not LOCATIONS_PATH.exists():
        return {}
    text = LOCATIONS_PATH.read_text(encoding="utf-8").strip()
    points = json.loads(text.removeprefix(JS_PREFIX).rstrip(";"))
    return {p[0]: p[1:] for p in points}


def write_locations(talks, known):
    points = [[description, *known[description]] for description, _ in talks]
    LOCATIONS_PATH.write_text(JS_PREFIX + json.dumps(points, indent=2, ensure_ascii=False) + ";\n", encoding="utf-8")


def geocode(missing):
    """Geocode {description: location}. Exit with an error if any location is not found."""
    geocoder = Nominatim(user_agent="academicpages.github.io")
    found = {}
    failed = []
    for i, (description, location) in enumerate(missing.items()):
        if i > 0:
            time.sleep(10)  # sleep 10 seconds to not get 429 too many requests
        try:
            result = geocoder.geocode(location, timeout=TIMEOUT)
        except Exception as ex:
            failed.append(f"{location}: {ex}")
            continue
        if result is None:
            failed.append(f"{location}: not found")
            continue
        found[description] = [result.latitude, result.longitude]
        print(f"Found {location}: {result.address} ({result.latitude}, {result.longitude})")

    if failed:
        sys.exit("Error: geocoding failed, nothing was written:\n  " + "\n  ".join(failed))
    return found


def write_map():
    html = f"""<!DOCTYPE html>
<html>
<head>
	<title>Talk map</title>
	<meta name="viewport" content="width=device-width, initial-scale=1.0">

	<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.css" />
	<style>
		html, body, #map {{ margin: 0; width: 100%; height: 100%; }}
		.maplibregl-popup-content {{ font-family: sans-serif; font-size: 13px; }}
	</style>

	<script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>
	<script src="org-locations.js"></script>
</head>
<body>
	<div id="map"></div>
	<script type="text/javascript">
		var features = addressPoints.map(function (a) {{
			return {{
				type: 'Feature',
				properties: {{ description: a[0] }},
				geometry: {{ type: 'Point', coordinates: [a[2], a[1]] }}
			}};
		}});

		// Fit all talks (Hawaii to China) in the view
		var bounds = new maplibregl.LngLatBounds();
		features.forEach(function (f) {{ bounds.extend(f.geometry.coordinates); }});

		var map = new maplibregl.Map({{
			container: 'map',
			style: '{STYLE_URL}',
			bounds: bounds,
			fitBoundsOptions: {{ padding: 30 }},
			maxZoom: 18
		}});
		map.addControl(new maplibregl.NavigationControl({{ showCompass: false }}));

		map.on('load', function () {{
			map.addSource('talks', {{
				type: 'geojson',
				data: {{ type: 'FeatureCollection', features: features }},
				cluster: true,
				clusterRadius: 15,
				clusterMaxZoom: 14
			}});

			map.addLayer({{
				id: 'clusters',
				type: 'circle',
				source: 'talks',
				filter: ['has', 'point_count'],
				paint: {{
					'circle-color': '#2f7f93',
					'circle-radius': 13,
					'circle-stroke-width': 2,
					'circle-stroke-color': '#fff'
				}}
			}});

			map.addLayer({{
				id: 'cluster-count',
				type: 'symbol',
				source: 'talks',
				filter: ['has', 'point_count'],
				layout: {{
					'text-field': ['get', 'point_count_abbreviated'],
					'text-font': ['Noto Sans Medium'],
					'text-size': 12
				}},
				paint: {{ 'text-color': '#fff' }}
			}});

			map.addLayer({{
				id: 'talk',
				type: 'circle',
				source: 'talks',
				filter: ['!', ['has', 'point_count']],
				paint: {{
					'circle-color': '#2f7f93',
					'circle-radius': 7,
					'circle-stroke-width': 2,
					'circle-stroke-color': '#fff'
				}}
			}});

			// Zoom into a cluster on click
			map.on('click', 'clusters', async function (e) {{
				var feature = e.features[0];
				var zoom = await map.getSource('talks').getClusterExpansionZoom(feature.properties.cluster_id);
				map.easeTo({{ center: feature.geometry.coordinates, zoom: zoom }});
			}});

			// Show the talk on click
			map.on('click', 'talk', function (e) {{
				var feature = e.features[0];
				new maplibregl.Popup()
					.setLngLat(feature.geometry.coordinates)
					.setHTML(feature.properties.description)
					.addTo(map);
			}});

			['clusters', 'talk'].forEach(function (layer) {{
				map.on('mouseenter', layer, function () {{ map.getCanvas().style.cursor = 'pointer'; }});
				map.on('mouseleave', layer, function () {{ map.getCanvas().style.cursor = ''; }});
			}});
		}});
	</script>
</body>
</html>
"""
    MAP_PATH.write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="only check that every talk is on the map")
    args = parser.parse_args()

    talks = read_talks()
    known = read_locations()
    missing = {d: loc for d, loc in talks if d not in known}
    stale = [d for d in known if d not in dict(talks)]

    if args.check:
        for d in missing:
            print(f"Missing from map: {d}")
        for d in stale:
            print(f"On map but no talk: {d}")
        if missing or stale:
            sys.exit(f"Error: {len(missing)} talk(s) missing from map, {len(stale)} stale map entry(s)")
        print(f"All {len(talks)} talks are on the map")
        return

    known.update(geocode(missing))
    for d in stale:
        print(f"Removed from map (no talk): {d}")
    write_locations(talks, known)
    write_map()
    print(f"Wrote {len(talks)} talks ({len(missing)} new) to {LOCATIONS_PATH}")


if __name__ == "__main__":
    main()
