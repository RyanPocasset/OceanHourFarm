# Ocean Hour Farm Map (public version)

Interactive map of Ocean Hour Farm at 152 Harrison Avenue on Newport Neck, Newport, Rhode Island: the main farm south of Harrison Avenue (pastures, pond and the Swiss Village) and the north field across the road. It covers the farm's PPLT-AGIKS land cover from leaf-off lidar and April infrared photos, where its water goes (Brenton Cove and Newport Harbor for the main farm, Rhode Island Sound for the north field), the closed bowl around the pond, flooding at Harrison Avenue's low point, the Aquidneck Land Trust easement, the farm's own land units, wetlands, geology and soils. Ten stories tie the layers to people and places: Aquidneck before 1638, Brenton's Neck and Hammersmith, Surprise Valley Farm, the years after the Jameses, the SVF Foundation's frozen ark of rare breeds, the 2021 easement and Ocean Hour Farm, the bowl, the land cover, the ledge, and the low road.

The base map is leaf-off RIGIS imagery (March 2026) with July 2022 leaf-on. The 1939, 1951–52, 1962, 1972, 1981 and 1997 aerials, April 2020 and April 2011 infrared and lidar relief cover the farm and its surroundings.

Produced by **PPLT AGIKS**, Pocasset Pokanoket Land Trust.

**Live map:** https://ryanpocasset.github.io/OceanHourFarm/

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
| `lidar/` | Lidar relief, land cover, tree height, April 2020 and 2011 infrared, height above the nearest flow path | 6 |
| `.nojekyll` | Tells GitHub Pages to serve files as-is | 1 |

About 12 MB in total. Everything loads by relative path except Leaflet 1.9.4, which loads from cdnjs, and Google Fonts (the page falls back to system fonts without them). To bundle Leaflet instead, put `leaflet.js` in `lib/` and point the script tag at `lib/leaflet.js`.

## Put it on GitHub Pages

**With git or GitHub Desktop (simplest):**

1. Copy this folder's contents into the root of a new repo (for example `OceanHourFarm`), or copy the folder itself into an existing Pages repo as a subfolder.
2. Commit and push.
3. If Pages isn't on yet: Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`.
4. Open `https://<user>.github.io/<repo>/` (root) or `https://<user>.github.io/<repo>/<folder>/` (subfolder). The first deploy can take a few minutes.

**In the browser:** GitHub's uploader takes up to 100 files per commit, and this map is about 45 files, so one commit is enough. On the new repo's page choose **Add file → Upload files**, then drag in `index.html`, `data.js`, `README.md`, `LICENSE` and the five folders (`lib`, `base`, `detail`, `hist`, `lidar`) so their folder names are kept.

`.nojekyll` only matters if this folder is the root of the Pages site. It's a hidden file, so show hidden files to drag it in, or create an empty file with that name on GitHub.

## Embed in ArcGIS StoryMaps

1. Add a block → **Embed** → paste the page URL → choose the interactive **Embed** display, not Card.
2. 650–800 px tall works well. In narrow frames the side panel starts closed, and readers open it with **Layers & info**.
3. In sidecars and guided slides, embed the same page several times with different URL parameters so each slide opens on its own view.

## URL parameters

| Parameter | Values | Effect |
|---|---|---|
| `place` | `farm`, `main`, `north`, `village`, `cove`, `low`, `neck` | Zooms there and shows its numbers |
| `base` | `leafoff`, `leafon`, `none` | Base map |
| `hist` | `1939`, `1951`, `1962`, `1972`, `1981`, `1997`, `cir2020`, `cir2011`, `lidar`, `none` | Imagery shown over the farm |
| `layers` | Comma list of layer keys | Only these layers start on |
| `story` | Story key | Opens the story, turns on its layers and zooms to it |
| `tab` | `map`, `stories` | Which panel tab is open |
| `panel` | `0` closed, `1` open | Side panel state |

Where a host passes only the part of a link after `#` (the claude.ai artifact viewer, for one), `#story-<key>` and `#place-<key>` do the same jobs.

Layer keys:

- The farm: `farm` (boundary from the farm's own map), `ease` (Aquidneck Land Trust easement, 2021), `units` (the farm's land units), `parcels` (tax-parcel lines), `cons` (other conservation land)
- Land cover: `lc` (PPLT-AGIKS land cover, 1 m), `chm` (tree and shrub height)
- Water: `route` (routes to the sea), `flow` (lidar flow paths), `hollows` (closed hollows), `ponds`, `rw` (where the water goes), `upslope` (land draining onto the farm and the pond's catchment), `wet` (RIDEM and NWI wetlands), `hand` (height above the nearest flow path)
- Flooding and the coast: `flood` (FEMA zones, 2022), `slr` (roads exposed to sea-level rise by 2100)
- Designations: `hdist` (historic districts), `nha` (RIDEM Natural Heritage Area)
- Geology and soils: `bedrock`, `soils`
- History: `hist` (story places), `walls` (stone walls), `roads`

Story keys: `homeland`, `brenton`, `surprise`, `after`, `svf`, `easement`, `bowl`, `cover`, `geology`, `lowroad`.

Examples, appended to your page URL:

- `?story=bowl&panel=0` shows the pond's bowl, flow paths and both routes to the sea on lidar relief.
- `?story=after&panel=0` opens on the 1981 aerial with the farm outline over it.
- `?place=farm&layers=farm,units,roads&panel=0` shows the farm's own land units.
- `?place=low&layers=farm,flood,slr,route,roads&panel=0` shows flooding at Harrison Avenue's low point.
- `?place=farm&hist=cir2020&layers=farm,ease&panel=0` shows the farm on the April 2020 infrared photo.

## How the numbers were made

- **Farm boundary and land units:** each layer of the farm's public SVG map was rendered, then fitted to RIGIS July 2022 imagery with 256 matched image features (median error under 1 m; 90% within about 2 m). The drawn boundary encloses 44.8 acres (the farm gives 43), and 98% of the Aquidneck Land Trust easement in the state layer falls inside it.
- **Lidar:** USGS 3DEP point cloud RI_Statewide_1_D22 (leaf-off, 2022), gridded at 1 m against the 3DEP 1 m elevation model.
- **Land cover:** trees 4 m and up, shrubs 0.5–4 m from the lidar; low ground counts as vegetated where the April 2020 or April 2011 infrared photo shows it green (NDVI ≥ 0.15); evergreen trees are crowns green in both Aprils; building footprints (RIGIS 2022) and flat roofs removed; ground is wet on RIDEM or NWI wetlands, hydric soils, or more than 0.5 m down in a lidar hollow.
- **Water:** priority-flood routing over the 1 m lidar ground from the coast inland, across a domain that takes in all of Fort Adams. Hollows lie at least 15 cm below their spill level; flow paths start where a quarter hectare drains to one spot. Lidar does not see pipes, culverts or storm drains, and the farm's own map shows a historic drainage pipe to Newport Harbor.
- **Harrison Avenue's low point:** lowest lidar ground on the E-911 centerline near the farm, compared with the FEMA base flood elevation (12 ft NAVD88) of the zone that contains it.
- **Imagery clean-up:** the thin dashed tile seams the 2026 image service draws at overview scale are filled in from the rows either side; nothing else in the photos is altered. On the historic aerials, blank film borders between frames are filled flat grey, and where a year has no coverage (1972, from the south end of the main field down) the modern base map shows through.

Land cover, wet ground, hollows and drainage are remote-sensing interpretations, not field results.

## Sources and credits

- Base imagery: RIGIS orthophotography, March 2026 (leaf-off) and July 2022 (leaf-on); April 2020 and April 2011 four-band.
- Historic aerials: 1939, 1951–52, 1962, 1972 and 1981 statewide photography (RI Statewide Planning) and RIDOT 1997, served by RIGIS (URI EDC).
- Lidar: USGS 3DEP point cloud and 1 m elevation model.
- Farm boundary and land units: Ocean Hour Farm interactive farm map (2024).
- Water and land: RIGIS ponds; RIDEM wetlands; USFWS National Wetlands Inventory (2014); NRCS SSURGO soils; RIGIS bedrock and glacial geology; USGS Watershed Boundary Dataset; FEMA flood hazard areas (2022); RI Statewide Planning roads exposed to sea-level rise (2100); RIDEM Natural Heritage Areas (January 2026); RIGIS conservation lands (2026); RIDEM tax parcels; RIGIS historic districts, stone walls, E-911 roads (2026) and building footprints (2022).
- History: RI Secretary of State, deed for Aquidneck (State Archives); Pokanoket Tribe, "Aquidneck Island, Ousamequin, and the Problem of Indigenous Borderlands"; Britannica, History of Rhode Island; SAH Archipedia (Hammersmith Farm); Ocean Drive Historic District National Register nomination (City of Newport); The Cultural Landscape Foundation (SVF Foundation; Beacon Hill House); Swissinfo, "The remarkable tale of a Swiss village in Rhode Island"; Jamestown Historical Society; Tufts Now (2012) and Tufts Cummings School; SVF Foundation and Aquidneck Land Trust announcement (2 December 2021); Aquidneck Land Trust property map (2023); Ocean Hour Farm; What'sUpNewp (June 2025); USGS Geolex; Wikipedia (Aquidneck Island, Arthur Curtiss James, SVF Foundation, Ocean Drive Historic District, Brenton Point State Park).
- Leaflet 1.9.4, BSD-2-Clause (`lib/LEAFLET-LICENSE.txt`).

Data layers keep their providers' terms.

## License

© 2026 Pocasset Pokanoket Land Trust. All rights reserved. Prepared for Ocean Hour Farm, Newport, Rhode Island. Embedding is limited to PPLT and Ocean Hour Farm, and nothing here is licensed for reuse without permission. Third-party data and libraries keep their own terms. See [`LICENSE`](LICENSE).
