# PPLT AGIKS-psi: Ocean Hour Farm in 3D

A lidar model of Ocean Hour Farm on Newport Neck, Newport, Rhode Island: the main farm south of Harrison Avenue and the north field across it, with about 40 m around them. It covers land cover at 0.5 m, every tree 5 m and taller as its own crown, buildings as smoothed solids, canopy change since 2011, and the farm's lidar flow paths from its 2D map.

Produced by **PPLT AGIKS**, Pocasset Pokanoket Land Trust, December 2026.

**Live model:** https://ryanpocasset.github.io/OceanHourFarm/3d/

The 2D map's **3D** button (beside **Hide panel**) opens the model looking at the spot in view, and the model's **2D map** button goes back to the same spot.

## Viewing the model

The page loads its data with `fetch`, so serve the repository rather than opening the file directly:

```
python3 -m http.server 8000
```

Then go to http://localhost:8000/3d/. On GitHub Pages it runs as it stands.

Colour the points by aerial photo (2023 summer on the crowns, 2022 leaf-off below them), land cover, ground relief, height above ground, leaf type, condition or 2011–22 growth. Zooming in loads the full 2022 point cloud around the view in 64 m tiles (4.6 million returns over the model area). To see the ground surface (stone walls, banks, the pond's bowl, farm tracks), colour by ground relief and set Show to ground only. Click a tree for its measurements, or isolate it at full density.

The mouse works like ArcGIS Scene Viewer. Drag grabs the ground and pans; right-drag (or Ctrl-drag, for a one-button mouse or trackpad) rotates and tilts around the point under the pointer; the wheel zooms toward the pointer; double-click flies in. Arrow keys or W A S D pan, Q and E rotate, R and F tilt, + and − zoom. On a touch screen, one finger pans, two fingers pinch to zoom, twist to rotate and move together up or down to tilt; on a phone the tool bar scrolls sideways. A box at the top left reads out what is under the pointer: ground elevation, canopy or roof height, land cover, and where that spot's surface water runs and how long it takes to reach the shore. Street view puts you on the ground at eye height (1.65 m): drag to look around, scroll to zoom, click the ground or use W A S D or the arrow keys to walk, and click a tree for its card; a minimap shows where you stand and which way you face.

**Flow paths** are the 2D map's lidar flow paths laid on the ground as blue ribbons, wider and darker downstream by stream order, with chevrons pointing downhill (76 pieces in the model area). Click one for the ground it drains, where its water goes, its 10-year peak flow and its time on to the shore. Its card's **Trace this water on the 2D map** opens the 2D map tracing that point to the shore, and **See it from the ground** stands you on it looking downstream. The side panel's "Where the farm's water goes" gives the farm-wide numbers. The water in motion (moving water, rain on the farm) is on the 2D map.

"Leaf-on foliage (inferred)" fills deciduous crowns and shrub thickets with synthetic points, since the March 2022 lidar caught bare branches. It adds 0.65 million points, loads with full detail, and is not measurement: it feeds none of the tables, GIS files or figures here. Untick it to see only measured returns.

Under trees, the ground and everything below the crowns take their colour from the RIGIS April 2022 leaf-off photo, flown the spring of the lidar, so street view shows the ground under the trees rather than the summer canopy seen from above. Under evergreens the colour is filled in from the nearest ground in view, so there it is an estimate. This colouring is for the viewer only.

"Buildings" draws each building as a smoothed solid made from the 2022 lidar: the roof snapped to fitted planes, walls down to the ground model. The raw returns a building replaces are hidden while it shows; untick it to see the measured points. Click a building for its roof heights and size. The model holds 38 buildings, 16 of them mostly on the farm.

## URL parameters

| Parameter | Values | Effect |
|---|---|---|
| `at` | `lat,lon,zoom` (for example `41.468844,-71.334190,18`) | Opens looking down on that spot from about the distance that shows the same ground as the 2D map at that web-map zoom (13–21) |

Where a host passes only the part of a link after `#`, `#at-<lat>,<lon>,<zoom>` does the same. The 2D map takes the same `at` parameter.

## Contents

| Path | What it holds |
|---|---|
| `index.html`, `data/` | The 3D viewer (three.js r128 from cdnjs, its OrbitControls from jsDelivr) and its data: the thinned point cloud, the full 2022 point cloud (noise removed) in 64 m tiles under `data/ohf_tiles/`, tree records, the images that colour the points (NAIP 2023 on crowns; the ground photo; ground relief), the 1 m ground model, a readout grid with the 2D map's water codes, the smoothed buildings, the inferred foliage under `data/ohf_foliage/` and the flow paths (`data/ohf_flow.json`) |
| `tables/OHF_forest_tables.xlsx` | Forest tables: summary, farm units, land cover, condition, change 2011–2022, the 25 tallest trees, the tree inventory, methods |
| `tables/Tree_inventory_2022.csv` | One row per tree ≥ 5 m (440 trees): heights above ground and NAVD88, crown size, leaf type, condition, field-check flag, growth, coordinates |
| `tables/QA_*.csv` | The checks in `METHODS.md`: the 25 tallest trees re-measured on the USGS DEM, and land cover against the 2D map's |
| `gis/` | One zip per dataset, each with a README: farm outline and units, land cover, tree crowns, treetops, canopy change 2011–2022, canopy height and ground 2022, buildings and small structures, 3D models (OBJ) of the 25 tallest trees |
| `METHODS.md` | Sources, processing steps, checks, accuracy and limits |
| `analysis/` | The working notebook as run (outputs stripped). It runs the Woonasquatucket model's notebook cells by number (RyanPocasset/WoonasquatucketGreenway3D, `analysis/`), with the farm's own changes in its own cells. `wrwclib_ohf.py` is the helper module it loads (as `.cache/wrwclib.py`), set to the farm; `port_086_ohf.py` and `port_088_ohf.py` are the two Woonasquatucket cells it runs in edited form (forest tables, tree models) |

The classified point cloud (LAZ) is kept out of the repository.

## Headline numbers

| | Main farm | North field | Farm |
|---|---|---|---|
| Area | 13.62 ha | 4.51 ha | 18.13 ha (44.8 acres) |
| Trees ≥ 5 m (2022) | 366 | 74 | 440 |
| Tree canopy, crowns ≥ 5 m (% of land) | 13.6 | 8.9 | 12.4 |
| Woody cover ≥ 2 m, 2011 → 2022 | 18.7% → 20.8% | 13.7% → 13.9% | 17.4% → 19.0% |
| Water goes to | Brenton Cove and Newport Harbor | Rhode Island Sound at the Ocean Drive shore | |
| Half the water at the shore within | 22 min | 2.0 h | |

The tallest tree is 26.72 m (treetop 43.55 m NAVD88) in the main farm; 14 trees are 20 m or taller. Since 2011 the farm lost 0.97 ha of canopy and gained 1.39 ha, and 49 crowns 5 m and taller are gone. Median tree height growth 2011–2022 was 0.73 m.

## Data

- USGS 3DEP Rhode Island statewide lidar, QL1, March 2022 (leaf-off), and its 1 m elevation model (check of the ground model)
- USGS Rhode Island lidar, spring 2011 (leaf-off)
- USDA NAIP 4-band imagery, 2012–2025, via Microsoft Planetary Computer
- RIGIS spring 2022 3-inch natural-colour aerial photo (leaf-off), via the URI Environmental Data Center image service (viewer ground colour only)
- RIGIS 2022 building footprints, ponds, rivers and E-911 road centrelines
- The farm outline and units, and the flow paths and water routing, from the PPLT-AGIKS 2D map of the farm (see the README one level up)

Coordinates are EPSG:6348 (NAD83(2011) / UTM zone 19N, metres). Elevations are NAVD88 (GEOID18) metres.

## License

© 2026 Pocasset Pokanoket Land Trust. All rights reserved; see `LICENSE` one level up. The source lidar and imagery are public-domain US government data and remain available from their providers.
