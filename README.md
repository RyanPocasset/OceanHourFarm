# Ocean Hour Farm Map (public version)

Interactive map of Ocean Hour Farm at 152 Harrison Avenue on Newport Neck, Newport, Rhode Island: the main farm south of Harrison Avenue (pastures, pond and the Swiss Village) and the north field across the road. It covers the farm's PPLT-AGIKS land cover from leaf-off lidar and April infrared photos, how its water moves from the fields to the sea (Brenton Cove and Newport Harbor for the main farm, Rhode Island Sound for the north field) at the watershed and flow-path scale, the closed bowl around the pond, flooding at Harrison Avenue's low point, the Aquidneck Land Trust easement, the farm's own land units, wetlands, geology and soils. Thirteen stories tie the layers to people and places: Aquidneck before 1638, Brenton's Neck and Hammersmith, Surprise Valley Farm, the years after the Jameses, the SVF Foundation's frozen ark of rare breeds, the 2021 easement and Ocean Hour Farm, the bowl, the farm's watersheds, a storm on the farm, rain on the farm sped up, the land cover, the ledge, and the low road.

The water layers run from USGS watersheds (HUC 8, 10 and 12) through shore catchments and the farm's own drainage units to a lidar flow-path network with stream order, flow direction, entry and exit points and road crossings. Each flow path, exit and shore point carries its upstream area, slope, water speed, travel time to the shore, time of concentration, 10- and 100-year peak flows and storm runoff. Rasters show travel time to the shore, a wetness index and erosion potential, and a storm table compares runoff from 1-, 10- and 100-year storms with what the pond's bowl can hold. A trace tool follows the water downhill from any point to the shore and shades all the ground that drains to it.

The water also moves on the map. **Show the water moving** sets streaks running over the ground in view, each following the lidar flow paths at TR-55 speeds, sped up (slow sheet flow on the slopes, fast in swales, ditches and gutters). Tracing a point sets all the ground above it flowing into the spot and on to the shore. **Rain on the farm** drops rain on every few square metres of both fields and runs a storm clock, with a chart of the drops reaching the sea: half the main farm's water reaches Brenton Cove within about 22 minutes, and the north field's takes about 2 hours to reach Rhode Island Sound.

The base map is leaf-off RIGIS imagery (March 2026) with July 2022 leaf-on. The 1939, 1951–52, 1962, 1972, 1981 and 1997 aerials, April 2020 and April 2011 infrared and lidar relief cover the farm and its surroundings.

**In 3D:** the map's **3D** button, beside **Hide panel**, opens a PPLT AGIKS-psi lidar model of the farm looking at the spot in view: every 2022 lidar return around both fields, the 440 trees 5 m and taller as their own crowns, buildings as smoothed solids, canopy change since 2011, a street-level walk, and this map's flow paths laid on the ground. The model's **2D map** button comes back to the same spot. `3d/README.md` and `3d/METHODS.md` describe it.

Produced by **PPLT AGIKS**, Pocasset Pokanoket Land Trust.

**Live map:** https://ryanpocasset.github.io/OceanHourFarm/

**3D model:** https://ryanpocasset.github.io/OceanHourFarm/3d/

**This public build leaves out** owner names, cultural-resource and burial locations, field records and partnership details. Parcel lines come from the RIDEM tax-parcel layer and carry no owner data.

**Farm boundary and land units** are traced from Ocean Hour Farm's public interactive farm map (oceanhourfarm.org/the-farm) and fitted to RIGIS imagery. Check with the farm before posting the land-unit layer publicly.

## Contents

| Path | What it holds | Files |
|---|---|---|
| `index.html` | The map page | 1 |
| `data.js` | All map layers and summary numbers | 1 |
| `lib/` | Leaflet stylesheet and license | 2 |
| `base/` | Leaf-off / leaf-on base map, overview and tiles | 20 |
| `detail/` | Sharper leaf-off imagery over the farm | 6 |
| `hist/` | 1939, 1951–52, 1962, 1972, 1981 and 1997 aerials | 6 |
| `lidar/` | Lidar relief, land cover, tree height, April 2020 and 2011 infrared, height above the nearest flow path, travel time to the shore, wetness index, the trace tool's 2 m flow-direction and 4 m time/height grids, and the 2 m water-speed grid for the moving water (PNG) | 11 |
| `3d/` | The 3D lidar model (PPLT AGIKS-psi): its viewer and point-cloud tiles, the tree inventory and forest tables, GIS zips, methods and the working notebook; see `3d/README.md` | 234 |
| `.nojekyll` | Tells GitHub Pages to serve files as-is | 1 |

About 15 MB for the map and 41 MB for the 3D model. The flow grids (about 2.2 MB) load only when someone traces or sets the water moving, and the 3D model loads its full-density tiles only where someone zooms in. Everything loads by relative path except Leaflet 1.9.4, which loads from cdnjs, the 3D model's three.js r128 (cdnjs) and its OrbitControls (jsDelivr), and Google Fonts (the pages fall back to system fonts without them). To bundle Leaflet instead, put `leaflet.js` in `lib/` and point the script tag at `lib/leaflet.js`.

## Put it on GitHub Pages

**With git or GitHub Desktop (simplest):**

1. Copy this folder's contents into the root of a new repo (for example `OceanHourFarm`), or copy the folder itself into an existing Pages repo as a subfolder.
2. Commit and push.
3. If Pages isn't on yet: Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`.
4. Open `https://<user>.github.io/<repo>/` (root) or `https://<user>.github.io/<repo>/<folder>/` (subfolder). The first deploy can take a few minutes.

**In the browser:** GitHub's uploader takes up to 100 files per commit, and this map is about 50 files, so one commit is enough. On the new repo's page choose **Add file → Upload files**, then drag in `index.html`, `data.js`, `README.md`, `LICENSE` and the five folders (`lib`, `base`, `detail`, `hist`, `lidar`) so their folder names are kept. The `3d/` folder holds 234 files, so it takes three or more upload commits (its `data/ohf_tiles/` and `data/ohf_foliage/` folders alone hold 106 and 99); git is simpler for it.

`.nojekyll` only matters if this folder is the root of the Pages site. It's a hidden file, so show hidden files to drag it in, or create an empty file with that name on GitHub.

## Embed in ArcGIS StoryMaps

1. Add a block → **Embed** → paste the page URL → choose the interactive **Embed** display, not Card.
2. 650–800 px tall works well. In narrow frames the side panel starts closed, and readers open it with **Layers & info**.
3. In sidecars and guided slides, embed the same page several times with different URL parameters so each slide opens on its own view.

## URL parameters

| Parameter | Values | Effect |
|---|---|---|
| `place` | `farm`, `main`, `north`, `village`, `cove`, `low`, `neck`, `shed` | Zooms there and shows its numbers |
| `base` | `leafoff`, `leafon`, `none` | Base map |
| `hist` | `1939`, `1951`, `1962`, `1972`, `1981`, `1997`, `cir2020`, `cir2011`, `lidar`, `none` | Imagery shown over the farm |
| `layers` | Comma list of layer keys | Only these layers start on |
| `story` | Story key | Opens the story, turns on its layers and zooms to it |
| `tab` | `map`, `stories` | Which panel tab is open |
| `panel` | `0` closed, `1` open | Side panel state |
| `trace` | `lat,lon` (for example `41.4693,-71.3415`) | Traces the water from that point, zooms to its path and sets the ground above it flowing in |
| `animate` | `rain`, `flow` | `rain` runs rain on the farm with its storm clock; `flow` sets the water moving over the view |
| `at` | `lat,lon,zoom` (for example `41.4688,-71.3342,18`) | Opens the map centred there at that zoom (13–20.5). The 3D model's **2D map** button uses it, and the 3D model takes the same parameter |

Where a host passes only the part of a link after `#` (the claude.ai artifact viewer, for one), `#story-<key>`, `#place-<key>`, `#trace-<lat>,<lon>`, `#animate-rain` / `#animate-flow` and `#at-<lat>,<lon>,<zoom>` do the same jobs.

Visitors whose system asks for reduced motion get no moving water unless they press one of its buttons.

Layer keys:

- The farm: `farm` (boundary from the farm's own map), `ease` (Aquidneck Land Trust easement, 2021), `units` (the farm's land units), `parcels` (tax-parcel lines), `cons` (other conservation land)
- Land cover: `lc` (PPLT-AGIKS land cover, 1 m), `chm` (tree and shrub height)
- Water, flow paths: `route` (routes to the sea), `reaches` (lidar flow paths by stream order, with direction arrows from zoom 16.5), `inout` (where water enters and leaves the farm), `xings` (where flow paths cross roads), `mstreams` (mapped streams, RIDEM 1:24,000 and RIGIS 1:5,000), `ponds`, `hollows` (closed hollows), `wet` (RIDEM and NWI wetlands)
- Water, watersheds: `huc` (USGS HUC 8, 10 and 12), `rw` (where the water goes), `ocatch` (shore catchments), `fdu` (the farm's drainage units by exit), `upslope` (land draining onto the farm and into the pond's bowl), `outfalls` (where runoff reaches the shore), `shell` (RIDEM shellfish growing areas, 2024)
- Water, flow mechanics: `ttime` (travel time to the shore), `erosion` (erosion potential along flow paths), `twi` (wetness index), `hand` (height above the nearest flow path)
- Flooding and the coast: `flood` (FEMA zones, 2022), `slr` (roads exposed to sea-level rise by 2100)
- Designations: `hdist` (historic districts), `nha` (RIDEM Natural Heritage Area)
- Geology and soils: `bedrock`, `soils`
- History: `hist` (story places), `walls` (stone walls), `roads`

Story keys: `homeland`, `brenton`, `surprise`, `after`, `svf`, `easement`, `bowl`, `watersheds`, `storm`, `motion`, `cover`, `geology`, `lowroad`.

Examples, appended to your page URL:

- `?story=bowl&panel=0` shows the pond's bowl, flow paths and both routes to the sea on lidar relief.
- `?story=after&panel=0` opens on the 1981 aerial with the farm outline over it.
- `?story=storm&panel=0` shows travel time to the shore, the flow paths, the farm's exits and entries and the road crossings.
- `?place=shed&layers=huc,ocatch,outfalls,route,farm&panel=0` shows the farm's watersheds and where its water reaches the shore.
- `?trace=41.4693,-71.3415&panel=0` traces the north field's water to Rhode Island Sound.
- `?animate=rain&panel=0` (or `?story=motion&panel=0`) rains on the farm and times its water to the sea.
- `?trace=41.46957,-71.33339&panel=0` sets the 62 acres above the main farm's Harrison Avenue crossing flowing in.
- `?place=farm&layers=farm,units,roads&panel=0` shows the farm's own land units.
- `?place=low&layers=farm,flood,slr,route,roads&panel=0` shows flooding at Harrison Avenue's low point.
- `?place=farm&hist=cir2020&layers=farm,ease&panel=0` shows the farm on the April 2020 infrared photo.

## How the numbers were made

- **Farm boundary and land units:** each layer of the farm's public SVG map was rendered, then fitted to RIGIS July 2022 imagery with 256 matched image features (median error under 1 m; 90% within about 2 m). The drawn boundary encloses 44.8 acres (the farm gives 43), and 98% of the Aquidneck Land Trust easement in the state layer falls inside it.
- **Lidar:** USGS 3DEP point cloud RI_Statewide_1_D22 (leaf-off, 2022), gridded at 1 m against the 3DEP 1 m elevation model.
- **Land cover:** trees 4 m and up, shrubs 0.5–4 m from the lidar; low ground counts as vegetated where the April 2020 or April 2011 infrared photo shows it green (NDVI ≥ 0.15); evergreen trees are crowns green in both Aprils; building footprints (RIGIS 2022) and flat roofs removed; ground is wet on RIDEM or NWI wetlands, hydric soils, or more than 0.5 m down in a lidar hollow.
- **Water routing:** priority-flood routing over the 1 m lidar ground from the coast inland, across a domain that takes in all of Fort Adams. Mapped streams (RIGIS 1:5,000, and RIDEM 1:24,000 where no 1:5,000 line is within 15 m) are burned 0.5 m into the surface first. Flats left by the fill (filled hollows, the marsh valley) drain down a combined gradient toward their outlets and away from higher ground (Barnes, Lehman and Mulla 2014), so flow runs down the middle of a flat instead of in parallel lines. Hollows lie at least 15 cm below their spill level. The pond's catchment is all ground draining into the closed bowl around it. Lidar does not see pipes, culverts or storm drains, and the farm's own map shows a historic drainage pipe to Newport Harbor.
- **Flow paths and stream order:** cells draining at least a quarter hectare form the flow-path network, numbered by Strahler order and split into reaches at junctions. Lengths and slopes are measured on lines smoothed to about 3 m.
- **Travel time:** NRCS TR-55. Sheet flow over the first 100 ft below a divide (Manning's n 0.011 paved, 0.24 grass and pasture, 0.40 brush and woods, 0.17 cropland; 2-year, 24-hour rain 3.40 in), then shallow concentrated flow (paved 20.3282·s^0.5, unpaved 16.1345·s^0.5 ft/s) on the water-surface slope over about 8 m, at least 0.5%. Open water adds no time. Times are summed down each path to the shore; the time of concentration at a point is the longest travel time to it (at least 6 minutes).
- **Storm runoff:** NRCS curve numbers (TR-55 table 2-2) from cover (PPLT-AGIKS land cover near the farm; RIGIS 2020 land use elsewhere, with E-911 roads and building footprints as impervious) and SSURGO hydrologic soil groups (dual groups and rock outcrop as D, unrated land as C), for NOAA Atlas 14 24-hour storms at the farm: 1-year 2.85 in, 10-year 5.03 in, 100-year 7.62 in. Runoff is summed down the flow paths. The bowl's share assumes nothing leaves through the farm's pipe.
- **Peak flows:** Rational method, Q = C·i·A. C by cover and soil group (0.90 paved or roofed; 0.08–0.25 for vegetated ground by soil group; 0.25–0.30 wetlands), i from the Atlas 14 partial-duration intensity at the time of concentration, C × 1.25 for the 100-year storm. Not shown above 200 acres, where the method no longer applies.
- **Wetness and erosion:** wetness index ln(a / tan β) with the local slope of the lightly smoothed 1 m surface; stream power index a × water-surface slope. Reaches are ranked by their highest stream power: high is the top 15% on the map, moderate the next 35%.
- **Catchments and points:** shore points draining 2 ha or more, and the catchment of each; farm exits draining at least 0.25 ac of the farm, and the farm ground leaving by each; entries where flow paths of a quarter hectare or more cross onto the farm; road crossings where flow paths of 1 ha or more meet an E-911 road (buffered 3.5 m). Shellfish status and CRMC water type at each shore point come from the nearest classified water.
- **Trace tool:** the same routing on a 2 m grid (`lidar/trace_dir.png`: flow direction and receiving water), with time to the shore and ground height on a 4 m grid (`lidar/trace_tz.png`). The browser follows the directions to the shore and walks back up them to shade the catchment. A click snaps to the strongest flow path within about 8 screen pixels (at least 6 m), the way stream-gauge tools snap a pour point, so a click aimed at a flow line traces that line.
- **Moving water:** TR-55 water speed for every 2 m cell (`lidar/trace_v.png`, 20 steps per tenfold), from the same sheet-flow and shallow-flow rules on the 2 m routing, with cover classes from the 1 m model; open water is shown moving at 1 m/s. Each streak steps from cell to cell along the flow directions at that speed, so its timing adds up to the TR-55 travel time (on the farm the 2 m grid gives a median of 22 minutes to the shore for the main farm and 116 for the north field, against 22 and 122 at 1 m). The time lapse sets how many seconds of storm time pass each second. Rain on the farm places 3,000 drops (1,500 on phones) at random across both fields and treats every drop as runoff, so its chart shows timing, not volume; in a real storm much of the rain soaks in. Pipes, culverts and storm drains are not in the model.
- **Harrison Avenue's low point:** lowest lidar ground on the E-911 centerline near the farm, compared with the FEMA base flood elevation (12 ft NAVD88) of the zone that contains it.
- **Imagery clean-up:** the thin dashed tile seams the 2026 image service draws at overview scale are filled in from the rows either side; nothing else in the photos is altered. On the historic aerials, blank film borders between frames are filled flat grey, and where a year has no coverage (1972, from the south end of the main field down) the modern base map shows through.

Land cover, wet ground, hollows, drainage and the flow figures are remote-sensing and model results, not field measurements. Treat peak flows and runoff volumes as planning-level estimates.

The 3D model's trees, heights, buildings, 0.5 m land cover and canopy change have their own methods and checks in `3d/METHODS.md`. Its 0.5 m land cover uses summer NAIP greenness and counts trees from 5 m, so its areas differ a little from this map's (83% of the farm agrees on six common classes).

## Sources and credits

- Base imagery: RIGIS orthophotography, March 2026 (leaf-off) and July 2022 (leaf-on); April 2020 and April 2011 four-band.
- Historic aerials: 1939, 1951–52, 1962, 1972 and 1981 statewide photography (RI Statewide Planning) and RIDOT 1997, served by RIGIS (URI EDC).
- Lidar: USGS 3DEP point cloud and 1 m elevation model.
- Farm boundary and land units: Ocean Hour Farm interactive farm map (2024).
- Water flow: NOAA Atlas 14, Volume 10, Version 3 precipitation frequency estimates (PFDS, partial-duration series at 41.468 N, 71.336 W); NRCS TR-55, Urban Hydrology for Small Watersheds (1986); USGS Watershed Boundary Dataset (HUC 8, 10, 12); RIDEM shellfish growing-area classification (2024) and CRMC water use categories, via RIGIS; RIDEM rivers and streams 1:24,000 with water quality assessment fields and RIGIS streams 1:5,000; RIGIS land use and land cover (2020); Barnes, Lehman and Mulla (2014), Computers & Geosciences 62: 128–135.
- Water and land: RIGIS ponds; RIDEM wetlands; USFWS National Wetlands Inventory (2014); NRCS SSURGO soils; RIGIS bedrock and glacial geology; USGS Watershed Boundary Dataset; FEMA flood hazard areas (2022); RI Statewide Planning roads exposed to sea-level rise (2100); RIDEM Natural Heritage Areas (January 2026); RIGIS conservation lands (2026); RIDEM tax parcels; RIGIS historic districts, stone walls, E-911 roads (2026) and building footprints (2022).
- History: RI Secretary of State, deed for Aquidneck (State Archives); Pokanoket Tribe, "Aquidneck Island, Ousamequin, and the Problem of Indigenous Borderlands"; Britannica, History of Rhode Island; SAH Archipedia (Hammersmith Farm); Ocean Drive Historic District National Register nomination (City of Newport); The Cultural Landscape Foundation (SVF Foundation; Beacon Hill House); Swissinfo, "The remarkable tale of a Swiss village in Rhode Island"; Jamestown Historical Society; Tufts Now (2012) and Tufts Cummings School; SVF Foundation and Aquidneck Land Trust announcement (2 December 2021); Aquidneck Land Trust property map (2023); Ocean Hour Farm; What'sUpNewp (June 2025); USGS Geolex; Wikipedia (Aquidneck Island, Arthur Curtiss James, SVF Foundation, Ocean Drive Historic District, Brenton Point State Park).
- 3D model: USGS 3DEP lidar (Rhode Island statewide, March 2022, and the 2011 USGS Rhode Island survey); USDA NAIP 2012–2025 via Microsoft Planetary Computer; RIGIS spring 2022 3-inch leaf-off photo (URI EDC image service); three.js r128, MIT license.
- Leaflet 1.9.4, BSD-2-Clause (`lib/LEAFLET-LICENSE.txt`).

Data layers keep their providers' terms.

## License

© 2026 Pocasset Pokanoket Land Trust. All rights reserved. Prepared for Ocean Hour Farm, Newport, Rhode Island. Embedding is limited to PPLT and Ocean Hour Farm, and nothing here is licensed for reuse without permission. Third-party data and libraries keep their own terms. See [`LICENSE`](LICENSE).
