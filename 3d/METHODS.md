# PPLT AGIKS-psi: Ocean Hour Farm in 3D — methods and limits

PPLT-AGIKS lidar analysis, December 2026, for Ocean Hour Farm, Newport, Rhode Island. Coordinates EPSG:6348 (NAD83(2011) / UTM zone 19N, metres); elevations NAVD88 (GEOID18) metres.

The pipeline is the one built for the Woonasquatucket River Greenway 3D model (RyanPocasset/WoonasquatucketGreenway3D, `analysis/`), run here for the farm: its final steps, with the farm's own outline, without the planting-space and canopy-goals tool, and with the water model of the farm's 2D map added.

## What the package holds

- **3D model** (`index.html`, `data/`): the 2022 lidar thinned for display (567,936 points); zooming in loads every 2022 return not flagged as noise or withheld, in 64 m tiles (4,553,643 returns in 106 tiles). Also the records of the 440 trees; the images that colour the points (NAIP 2023 on the crowns; a ground photo, April 2022 leaf-off under trees and 2023 in the open; ground relief); a 1 m ground model for zooming and street view; a readout grid (0.5 m land cover, 1 m canopy and roof height, and the 2D map's receiving water and time to the shore at 1 m); 38 buildings as smoothed solids; inferred leaf-on foliage (648,044 points in 99 tiles); and 76 flow-path pieces from the 2D map.
- **Forest tables** (`tables/OHF_forest_tables.xlsx`): summary, farm units, land cover, condition, change 2011–2022, the 25 tallest trees, the tree inventory and methods. `tables/Tree_inventory_2022.csv` has one row per tree ≥ 5 m (440 trees).
- **Checks** (`tables/QA_tallest_trees_2022.csv`, `tables/QA_landcover_vs_2D_map.csv`): the 25 tallest trees re-measured on the USGS DEM, and the land cover set against the 2D map's.
- **GIS zips** (`gis/`), one per dataset, each with a README: the farm outline and units; land cover; tree crowns; treetops; canopy change 2011–2022; canopy height and ground 2022; buildings and small structures; 3D models (OBJ) of the 25 tallest trees.
- **`analysis/`**: the notebook as run, outputs stripped.

The classified point cloud (LAZ) is kept out of the repository.

## The farm

The outline and its two units come from Ocean Hour Farm's own farm map, as traced and fitted to RIGIS imagery for the 2D map (44.8 acres as drawn; the farm gives 43): the main farm south of Harrison Avenue and the north field across it. The model holds the 2022 returns within about 40 m of the outline; heights and change were worked over about 55 m. Trees, land cover and change are counted inside the outline only. A tree belongs to the farm when its crown-top centre lies inside the outline.

| Unit | Area | Land (water excluded) | Trees ≥ 5 m | Tree canopy (% of land) | Buildings and paving (% of land) |
|---|---|---|---|---|---|
| Main farm | 13.62 ha | 13.41 ha | 366 | 13.6 | 9.0 |
| North field | 4.51 ha | 4.51 ha | 74 | 8.9 | 5.4 |
| Farm | 18.13 ha (44.8 acres) | 17.92 ha | 440 | 12.4 | |

## Data

| Epoch | Source | Season | Returns per m² | Use |
|---|---|---|---|---|
| 2022 (March) | USGS 3DEP RI_Statewide_D22, QL1 | leaf-off | 14.6 | ground, heights, trees, buildings, land cover |
| 2011 (spring) | USGS ARRA-LFTNE Rhode Island | leaf-off | 1.81 | change 2011–2022 |
| 2022 | USGS 1 m DEM from the same survey | — | — | check of the ground model |
| 2012–2025 | NAIP 4-band (13 Aug 2012, 18 Jul 2014, 4 Jul 2016, 27 Aug 2018, 26 Aug 2021, 22 Aug 2023, 2 Aug 2025) | summer | — | greenness, condition, bare vs paved, true colour |
| 2022 (April) | RIGIS 3-inch natural-colour aerial photo (RI_202204_RGB_3in_spf, URI EDC image service) | leaf-off | — | viewer only: ground colour under trees |
| 2022–2026 | RIGIS 2022 building footprints, 1:5,000 ponds, 1:24,000 rivers and E-911 roads; the farm outline and units from Ocean Hour Farm's farm map; the PPLT-AGIKS 2D map's flow paths and water routing | — | — | outline, buildings, water |

The 2022 survey has no building class (non-ground returns are all class 1), and its water class holds 2 returns here, so water comes from lidar gaps with a NAIP water signal and RIGIS ponds. There is no leaf-on lidar for the farm.

## Processing

1. **Alignment.** The 2022 ground model matches the USGS 1 m DEM from the same survey within 2 mm on median over 353,618 cells (median absolute difference 5 mm). The 2011 lidar was fit to the 2022 ground on sloped terrain: 0.17 m horizontally and 0.02 m vertically, leaving a 5 cm median absolute difference. Each NAIP year was shifted 0.4–2.3 m onto the lidar canopy.
2. **Buildings and other structures.** Returns inside RIGIS 2022 footprints, at or within 1.5 m of the roof (the lowest last return in each 1 m cell), are building; flat, single-return clusters of 20 m² or more with no green in NAIP, which the footprints miss, were added. One-cell spikes over open ground (wires, poles; 36,471 cells) were removed from the canopy model.
3. **Heights.** Ground model at 1 m from 2022 ground returns; canopy height model at 0.5 m. A tree's height is its tallest 2022 return above the ground directly beneath that return; that return is the treetop. Where ground relief within 3 m of the treetop exceeds 2 m (23 trees), the height above the highest ground within 3 m is also given, and ranking uses it.
4. **Trees.** Marker-controlled watershed on the smoothed 0.5 m canopy model from local maxima ≥ 5 m; neighbouring tops were kept apart only where the canopy dips ≥ 2 m between them; crowns trimmed below 35% of tree height; segments under 2 m² that touched another crown were merged into it (1,366 crowns over the work area). 451 crown tops fell inside the outline. Objects that are not trees were set aside: 8 flat or single-return structures with no green, 2 clusters with too few returns, and 1 wire or high-based structure, leaving 440 trees. Narrow crowns (under 2.5 m) over 8 m tall with little summer green are kept but flagged for a field check (5).
5. **Leaf type.** From leaf-off crown closure (first returns ≥ 2 m ÷ all first returns) and single-return share: evergreen where single-return share ≥ 0.08 and closure ≥ 0.75; deciduous where single-return share < 0.04 or closure < 0.70; mixed/uncertain between; unknown under 20 first returns. The thresholds come from Dutch Island crowns whose leaf type was clear from leaf-on vs leaf-off lidar, as in the Woonasquatucket model. Deciduous 344, evergreen 57, mixed/uncertain 38, unknown 1.
6. **Condition.** Each crown's median summer NDVI against the median of tall crowns (≥ 8 m) of the same leaf type on the farm in the same year. Dead/dying: 2023–25 NDVI ≥ 0.20 below that and down ≥ 0.10 since 2014–18; stressed/declining: ≥ 0.10 below and down ≥ 0.08. Crowns that read low in every year (paving, water or shade under them) and crowns under 10 m² are not assessed. Healthy 350, stressed/declining 11, dead/dying 3, not assessed 76.
7. **Land cover (0.5 m).** Trees ≥ 5 m take their crown's class (deciduous, evergreen or dead/dying); buildings from step 2; water from lidar gaps with a NAIP water signal and RIGIS ponds; shrub/vine thicket 0.5–5 m and green; grass/herbaceous under 0.5 m and green, which on the farm takes in pasture, hay and crop fields green in at least one summer; bare ground where not green and brownish in NAIP 2023 (bare soil, tilled ground, farm tracks); paved/hard surface where not green otherwise (asphalt, concrete, gravel). "Green" uses the greenest of NAIP 2018, 2021, 2023 and 2025, so dry late-summer grass is not called bare.
8. **Change 2011–2022.** 2022 returns thinned at random to the 2011 density (keeping 0.13 of them: 13.75 to 1.77 returns/m²); canopy maxima on 2 m cells for both years; gain or loss where height changed ≥ 2 m, single-cell patches dropped. Cells not green in NAIP 2012 (for 2011) or NAIP 2021/2023 (for 2022) count as open, so structures built or pulled down in between do not read as canopy change. Lost crowns: 2011 local maxima ≥ 5 m (≥ 3 supporting returns, green in 2012) with no 2022 canopy ≥ 2 m within about 2 m. Tree growth = 2022 treetop minus the 2011 maximum within 1.5 m, less the undershoot that thinning 2022 to the 2011 density produces (0.53 m here).
9. **3D tree models.** Crown envelopes of the 25 tallest trees: 1 m height slices × 12 compass sectors, radius = 90th percentile of the tree's 2022 returns in each bin, gaps interpolated and lightly smoothed, closed at the crown base and the treetop. Stems are schematic (0.15 m radius, straight to the ground): stem diameter was not estimated.

## Buildings and small structures

The buildings GIS zip holds the buildings in the model area as measured from the 2022 returns and land cover, and the objects the tree search set aside as poles, wires or lights. The viewer's "Buildings" switch draws the buildings as smoothed solids.

- **Buildings.** Building returns, as in Processing, with each building's land-cover cells as its outline, straightened to about 0.5 m. The roof is the highest return in each 0.5 m cell, outlier cells dropped, median-filtered over 2.5 m and snapped to planes fitted by RANSAC; walls drop from the roof edge to the 1 m ground model, except where a building runs past the model's edge. 38 buildings, 16 of them mostly on the farm; 1 outline comes from the lidar alone, the rest from RIGIS 2022 footprints.
- **In the viewer.** While "Buildings" is ticked, the 84,514 returns the smoothed buildings replace are hidden (1.9% of 4,553,643).
- **Poles, wires and lights.** 2 objects 5 m and taller, 1 of them on the farm.

Limits: outlines carry the land cover's errors, so a footprint that is out of date or offset carries through, and a building cut at the model's edge is measured only in part. Chimneys, rooftop units and antennas are smoothed away.

## Inferred leaf-on foliage (viewer only)

The 2022 lidar was flown leaf-off in March, so deciduous crowns appear as bare branches. For the 3D viewer only, synthetic foliage points fill them: 0.5 m cells of deciduous, mixed/uncertain and unknown-type crowns with canopy at least 2 m tall and summer NDVI of at least 0.15 in the greenest of NAIP 2021, 2023 and 2025, at about 12 points per m² of crown (edge cells twice as many), and shrub/vine thicket cells at 6 per m² where NDVI is at least 0.12. Points sit between the crown base and the measured 2022 canopy top, most of them near the top, and none above it. Counts: 539,799 in crowns and 108,245 in thickets.

These points are a picture of a plausible summer crown, not data. They sit in their own files (`data/ohf_foliage/`) and enter no height, cover, inventory or change figure, and no GIS product.

## Ground under the trees (viewer only)

In "Aerial photo" colouring the ground model, and every return no higher than 2 m above ground or below its tree's estimated crown base, take their colour from a ground photo (`data/ohf_ground_rgb.jpg`, on the NAIP image's 0.5 m grid). Crowns and the inferred foliage keep NAIP 2023.

- **Under trees and shrubs:** the RIGIS spring 2022 3-inch photo, flown leaf-off the spring of the lidar, fetched at 0.1 m; each 0.5 m cell takes the mean of its brightest 10 of 25 pixels, the sunlit floor between the April tree shadows and bare branches.
- **Under evergreens**, which hide the floor in April too: the colour of the nearest visible floor (Gaussian-weighted, σ 5 m). This is an estimate, not a photo.
- **In the open:** NAIP 2023 moved back onto the ground, 0.5 m west and 2.0 m north. The leaf-off photo matched the lidar's ground-return intensity with no shift, and NAIP's own offset from that intensity was the same shift reversed.

## Flow paths and water (from the 2D map)

- **Flow paths.** The 2D map's lidar flow paths (cells draining at least a quarter hectare, split into reaches at junctions and numbered by Strahler order) clipped to the model area, densified to 1 m and laid on the 2022 ground: 76 pieces, orders 1–4, draining up to 63.6 acres. The viewer draws them as ribbons 0.8, 1.2, 1.8 and 2.6 m wide by order, about 0.25 m above the ground model and above the viewer's coarser photo ground, with chevrons pointing downhill.
- **What each carries:** ground draining to it, receiving water, 10-year peak flow (Rational method, NOAA Atlas 14 rain) and NRCS TR-55 time on to the shore, as on the 2D map.
- **Readout.** Receiving water from the 2D map's 2 m routing grid and TR-55 time to the shore from its 4 m grid, sampled at each 1 m ground cell and stored as 10^(v/40) − 1 minutes (steps of about 6%).
- **The farm's water** (2D map summary): the main farm drains to Brenton Cove and Newport Harbor, half its water at the shore within 22.2 minutes; the north field drains to Rhode Island Sound at the Ocean Drive shore, half within 122.2 minutes. Runoff in the 10-year, 24-hour storm (NRCS curve numbers): 6,681 m³ off the main farm and 2,020 m³ off the north field. The pond's closed bowl covers 7.0 acres and holds about 29,455 m³; 55.8 acres drain into it.

The routing sees the ground surface only: no pipes, culverts or storm drains, and the farm's own map shows a historic drainage pipe to Newport Harbor. The 2D map's README gives the full water methods.

## Main results

- Tallest tree: 26.72 m, treetop 43.55 m NAVD88 (41.466569, -71.334535), in the main farm; #2 is 26.67 m. 14 trees are 20 m or taller.
- Trees ≥ 5 m: 440 (24 per ha): main farm 366, north field 74. Evergreens hold 15% of crown area.
- Tree canopy (crowns ≥ 5 m) covers 12.4% of land (main farm 13.6%, north field 8.9%). Grass and herbaceous cover, pasture and fields included, is 12.25 ha; bare ground 1.22 ha; paved or hard surface 1.21 ha; buildings 0.25 ha; water 0.21 ha.
- Woody cover ≥ 2 m (density-matched): 17.4% → 19.0% (loss 0.97 ha, gain 1.39 ha); main farm 18.7% → 20.8%, north field 13.7% → 13.9%. 49 crowns ≥ 5 m are gone since 2011.
- Median height growth 2011–2022: 0.73 m.
- Condition: dead/dying 3, stressed/declining 11.

## Accuracy and limits

- **Checks run for this build.** (1) The 25 tallest trees re-measured from the raw 2022 returns (the highest return within 1 m of each treetop) on the USGS 3DEP 1 m DEM as served for the 2D map (resampled to 1.33 m Web Mercator cells): the treetops match the inventory within 3 cm, and the inventory heights sit a median 0.06 m above the check, 0.37 m at most, all of it from the ground reference: the check's DEM sits a little higher than this model's ground under those trees. (2) The land cover against the 2D map's AGIKS land cover (1 m, April 2020 and 2011 infrared greenness, trees from 4 m), on six common classes: 82.9% of the farm's 44.84 acres agree. The largest difference is 2.75 acres this model calls bare or paved and the 2D map calls grass and meadow: ground with no green in any of the four summer photos used here (2018–2025) that was green in April 2020 or 2011, the photos the 2D map uses. Tilled beds, tracks and worn ground are the likeliest; it is on the field list below. Trees cover 5.49 acres here and 6.60 on the 2D map, which counts trees from 4 m.
- **No field validation.** Leaf type, condition and land cover are remote-sensing classes, not species or ground-checked condition.
- **Heights** are more likely slightly low than high: lidar can miss the very tip, more so in leaf-off deciduous crowns. On walls and banks the ground reference is the main height error, which is why steep-ground trees carry a second height. #1 and #2 differ by 0.05 m, so they are effectively tied.
- **Crowns** are automatic. Neighbours with touching crowns can be merged, and one large crown with several leaders can be split; trees in hedgerows along the stone walls are the likeliest to be merged. Understory trees under taller canopy are not counted.
- **Leaf type** has no independent check here: there is no leaf-on lidar for the farm, and the thresholds are borrowed from Dutch Island.
- **Land cover.** Leaf-off lidar sees deciduous shrubs poorly, so thicket is likely under-counted and grass over-counted. Bare ground means no green in any of the four summer photos and brown in NAIP 2023, so it follows recent tilling and wear.
- **Condition** rests on summer NAIP, whose calibration differs by year; that is why each crown is compared with similar crowns in the same year.
- **Change** uses 2011 lidar at 1.81 returns/m², so it works on 2 m cells and 2 m height steps; small or slow changes are not resolved. Canopy gain counts growth as well as new canopy.
- **Negative growth.** Of trees with a 2011 measurement, 8.1% read more than 1 m lower in 2022. Read a negative value as canopy lost at that spot (a broken top, or a taller neighbour since gone), not a shrinking tree.
- **The outline** is the farm's own map fitted to imagery (median error under 1 m on the 2D map), so areas carry about that much edge error.

## Worth checking in the field

- The 5 flagged narrow objects: pole, snag, light or tree.
- Trees flagged STEEP (23): which ground reference is right.
- Dead/dying (3) and stressed/declining (11) crowns.
- Canopy loss 2011–2022 (0.97 ha; 49 crowns gone), in the change zip.
- The bare ground mapped in the fields (1.22 ha): tilled beds, tracks, or something else.
