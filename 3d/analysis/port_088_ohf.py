# Write the GIS layers: site outlines, land cover, crowns, treetops, change and canopy height
import rasterio, shapefile, zipfile, warnings
from rasterio.features import shapes, sieve
from rasterio.transform import from_origin
from pyproj import CRS as PCRS
WKT_ESRI = PCRS.from_epsg(6348).to_wkt(version="WKT1_ESRI")
hex2rgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
STG = os.path.join(C, "gis_stage"); shutil.rmtree(STG, ignore_errors=True)
for d_ in ["sites", "landcover", "crowns", "treetops", "change", "chm", "models"]: os.makedirs(os.path.join(STG, d_))
def tif(path, arr, s, res, nodata=None, cmap=None, desc=None):
    G = grid_of(s); prof = dict(driver="GTiff", height=arr.shape[0], width=arr.shape[1], count=1, dtype=arr.dtype, crs="EPSG:6348", transform=from_origin(G["X0"], G["Y1"], res, res),
                                compress="deflate", tiled=True, blockxsize=256, blockysize=256, nodata=nodata)
    if arr.dtype.kind == "f": prof["predictor"] = 3
    with rasterio.open(path, "w", **prof) as d_:
        d_.write(arr, 1)
        if cmap: d_.write_colormap(1, cmap)
        if desc: d_.set_band_description(1, desc)
def sa(r): a = np.asarray(r, float); return 0.5*np.sum(a[:-1, 0]*a[1:, 1] - a[1:, 0]*a[:-1, 1])
def orient(poly):
    out = []
    for k, r in enumerate(poly):
        r = [tuple(p) for p in r]; s_ = sa(r)
        if (k == 0 and s_ > 0) or (k > 0 and s_ < 0): r = r[::-1]
        out.append(r)
    return out
def poly_area(poly): return abs(sa(poly[0])) - sum(abs(sa(h)) for h in poly[1:])
def shp_writer(base, stype, fields):
    w = shapefile.Writer(base, shapeType=stype)
    for f in fields: w.field(*f)
    return w
def shp_close(w, base): w.close(); open(base + ".prj", "w").write(WKT_ESRI); open(base + ".cpg", "w").write("UTF-8")
def nz(v, d=None):
    if v is None: return None
    try:
        if isinstance(v, (float, np.floating)) and not np.isfinite(v): return None
    except Exception: pass
    return round(float(v), d) if d is not None else v
SITECODE = {"ohf": "OHF"}
log = {}
# ---- 1. site and unit outlines (shapefile + GeoJSON in EPSG:6348 and WGS84)
src_note = {"Manton Gateway": "SCORP 2024 point + 35 m, spur path", "Merino Park and Adventure Park": "RIGIS cons. lands (Merino Park) + 2020 LU recreation",
            "Riverside Park": "RIGIS cons. lands (TPL, City) + 2020 LU recreation", "Donigian Park": "RIGIS cons. lands + 2020 LU recreation", "Westcott Park": "RIGIS cons. lands (Octeau)",
            "Cricket Field": "RIGIS 2020 LU recreation + 6 m", "Leo Bouchard Center grounds": "Drawn: 135 m of 5 Waterview Dr, reservoir side of Waterview Dr, no parcel"}
ws_ = shp_writer(os.path.join(STG, "sites", "OHF_site"), shapefile.POLYGON, [("SITE", "C", 12), ("SITE_NAME", "C", 40), ("TOWN", "C", 32), ("AREA_HA", "N", 8, 3), ("SOURCE", "C", 120)])
wu_ = shp_writer(os.path.join(STG, "sites", "OHF_units"), shapefile.POLYGON, [("SITE", "C", 12), ("UNIT", "C", 40), ("AREA_HA", "N", 8, 3), ("SOURCE", "C", 80)])
gj_s, gj_u = [], []
for s in SITE_KEYS:
    g = SITES[s]; polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    rings = [r_ for p_ in polys for r_ in orient([list(p_.exterior.coords)] + [list(i_.coords) for i_ in p_.interiors])]
    ws_.poly(rings); ws_.record(SITECODE[s], SITE_NAMES[s], SITE_TOWN[s], round(g.area/1e4, 3), "Union of the two farm units (Ocean Hour Farm's map)")
    gj_s.append({"type": "Feature", "properties": {"site": SITECODE[s], "site_name": SITE_NAMES[s], "town": SITE_TOWN[s], "area_ha": round(g.area/1e4, 3)}, "geometry": mapping(g)})
    G = grid_of(s); unit_geoms = dict(UNITS[s])
    if REST[s]: unit_geoms[REST[s]] = g.difference(unary_union(list(UNITS[s].values())))
    for nm, ug in unit_geoms.items():
        if ug.is_empty: continue
        ug = ug.buffer(0); pl = [ug] if ug.geom_type == "Polygon" else [p_ for p_ in getattr(ug, "geoms", []) if p_.geom_type == "Polygon"]
        rings = [r_ for p_ in pl for r_ in orient([list(p_.exterior.coords)] + [list(i_.coords) for i_ in p_.interiors])]
        if not rings: continue
        wu_.poly(rings); wu_.record(SITECODE[s], nm, round(ug.area/1e4, 3), src_note.get(nm, "Ocean Hour Farm's map (property boundary)"))
        gj_u.append({"type": "Feature", "properties": {"site": SITECODE[s], "unit": nm, "area_ha": round(ug.area/1e4, 3)}, "geometry": mapping(ug)})
shp_close(ws_, os.path.join(STG, "sites", "OHF_site")); shp_close(wu_, os.path.join(STG, "sites", "OHF_units"))
json.dump({"type": "FeatureCollection", "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::6348"}}, "features": gj_s}, open(os.path.join(STG, "sites", "OHF_site_EPSG6348.geojson"), "w"))
json.dump({"type": "FeatureCollection", "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::6348"}}, "features": gj_u}, open(os.path.join(STG, "sites", "OHF_units_EPSG6348.geojson"), "w"))
# ---- 2. land cover rasters and polygons
cmap = {k: hex2rgb(h) + (255,) for k, h in LC_COLORS.items()}; cmap[0] = (0, 0, 0, 0)
wl = shp_writer(os.path.join(STG, "landcover", "Landcover_2022_polygons"), shapefile.POLYGON, [("SITE", "C", 12), ("CODE", "N", 2, 0), ("CLASS", "C", 24), ("COLOR", "C", 7), ("AREA_M2", "N", 12, 2)])
leg = []
for s in SITE_KEYS:
    G = grid_of(s); LC = np.where(G["site05"], np.load(os.path.join(C, f"landcover_{s}.npy")), 0).astype(np.uint8)
    tif(os.path.join(STG, "landcover", f"{SITECODE[s]}_landcover_2022_50cm.tif"), LC, s, 0.5, nodata=0, cmap=cmap, desc="Land cover 2022 (codes 1-9), site only")
    LCs = sieve(LC, size=16, connectivity=8); n_ = 0
    for geom, v in shapes(LCs, mask=LCs > 0, transform=from_origin(G["X0"], G["Y1"], 0.5, 0.5), connectivity=8):
        p_ = geom["coordinates"]; wl.poly(orient(p_)); wl.record(SITECODE[s], int(v), LC_NAMES[int(v)], LC_COLORS[int(v)], round(poly_area(p_), 2)); n_ += 1
    for k in range(1, 10): leg.append([SITECODE[s], k, LC_NAMES[k], LC_COLORS[k], round(float((LC == k).sum()*0.25/1e4), 3), round(float((LCs == k).sum()*0.25/1e4), 3)])
    log[f"lc_polys_{s}"] = n_
shp_close(wl, os.path.join(STG, "landcover", "Landcover_2022_polygons"))
pd.DataFrame(leg, columns=["site", "code", "class", "color", "area_ha_raster", "area_ha_polygons"]).to_csv(os.path.join(STG, "landcover", "Landcover_legend_and_areas.csv"), index=False)
# ---- 3. crowns and treetops
FIELDS = [("TREE_ID", "N", 8, 0), ("SITE", "C", 12), ("UNIT", "C", 40), ("RANK", "N", 6, 0), ("TOP25", "N", 1, 0), ("HT_M", "N", 7, 2), ("HT_FT", "N", 7, 1), ("HT_MIN_M", "N", 7, 2),
          ("STEEP", "C", 3), ("TOPELEV_M", "N", 7, 2), ("GROUND_M", "N", 7, 2), ("CRWN_D_M", "N", 6, 1), ("CRWN_A_M2", "N", 8, 1), ("CBH_M", "N", 6, 1), ("CRWN_V_M3", "N", 9, 0),
          ("LEAF_TYPE", "C", 16), ("CONDITION", "C", 20), ("COND_NOTE", "C", 70), ("FIELD_CHK", "C", 90), ("NDVI_2325", "N", 6, 3), ("GROW1122_M", "N", 6, 2), ("IN_2011", "C", 42), ("N_RET_2022", "N", 7, 0),
          ("TOP_X", "N", 11, 2), ("TOP_Y", "N", 12, 2), ("LAT", "N", 10, 6), ("LON", "N", 11, 6)]
def rec(s, t, r):
    return [int(t), SITECODE[s], r.unit_name, int(r["rank"]), int(bool(r.highlight)), nz(r.height_m, 2), nz(r.height_m*FT, 1), nz(r.height_min_m, 2), "Yes" if r.steep_flag else "No",
            nz(r.top_z, 2), nz(r.ground_top, 2), nz(r.crown_diam_m, 1), nz(r.crown_area_m2, 1), nz(r.cbh_m, 1), nz(r.crown_vol_m3, 0), r.leaf_type, r.condition, r.condition_note, r.check_note,
            nz(r.ndvi_recent, 3), nz(r.growth_2011_2022_adj_m, 2), r.status_2011, int(r.n_pts_tree), nz(r.top_x, 2), nz(r.top_y, 2), nz(r.lat, 6), nz(r.lon, 6)]
wc = shp_writer(os.path.join(STG, "crowns", "Tree_crowns_2022"), shapefile.POLYGON, FIELDS); wt = shp_writer(os.path.join(STG, "treetops", "Treetops_2022"), shapefile.POINTZ, FIELDS)
with warnings.catch_warnings(record=True) as wlist:
    warnings.simplefilter("always")
    for s in SITE_KEYS:
        G = grid_of(s); F = FINAL[s]; lab = np.load(os.path.join(C, f"crowns_{s}.npy")); ok = np.zeros(int(lab.max())+1, bool); ok[F.index.values] = True
        lab = np.where(ok[lab], lab, 0).astype(np.int32); parts = {}
        for geom, v in shapes(lab, mask=lab > 0, transform=from_origin(G["X0"], G["Y1"], 0.5, 0.5), connectivity=4): parts.setdefault(int(v), []).append(geom["coordinates"])
        for t, r in F.iterrows():
            ps = parts.get(int(t))
            if ps: wc.poly([ring for p_ in ps for ring in orient(p_)]); wc.record(*rec(s, t, r))
            wt.pointz(float(r.top_x), float(r.top_y), float(r.top_z)); wt.record(*rec(s, t, r))
shp_close(wc, os.path.join(STG, "crowns", "Tree_crowns_2022")); shp_close(wt, os.path.join(STG, "treetops", "Treetops_2022"))
log["field_truncation_warnings"] = len([w_ for w_ in wlist if "truncat" in str(w_.message).lower()])
shutil.copyfile(os.path.join(TB, "Tree_inventory_2022.csv"), os.path.join(STG, "treetops", "Tree_inventory_2022.csv"))
# ---- 4. change: class rasters (2 m), gain/loss patches, lost crowns
cmc = {0: (0, 0, 0, 0), 1: (232, 232, 232, 255), 2: (127, 191, 127, 255), 3: (26, 152, 80, 255), 4: (215, 48, 39, 255)}
wp = shp_writer(os.path.join(STG, "change", "Canopy_change_2011_2022_patches"), shapefile.POLYGON, [("SITE", "C", 12), ("CHANGE", "C", 6), ("AREA_M2", "N", 10, 1), ("MEAN_DH_M", "N", 6, 2)])
wlst = shp_writer(os.path.join(STG, "change", "Crowns_lost_since_2011"), shapefile.POINT, [("SITE", "C", 12), ("H2011_M", "N", 6, 2), ("H2022MX_M", "N", 6, 2), ("LC_2022", "C", 24), ("UNIT", "C", 40)])
for s in SITE_KEYS:
    G = grid_of(s); z = np.load(os.path.join(C, f"change_{s}.npz")); cls = z["cls"].astype(np.uint8); dC = z["dC"]
    tif(os.path.join(STG, "change", f"{SITECODE[s]}_canopy_change_2011_2022_2m.tif"), cls, s, 2.0, nodata=0, cmap=cmc, desc="1 stable open, 2 stable canopy, 3 gain, 4 loss")
    tif(os.path.join(STG, "change", f"{SITECODE[s]}_canopy_height_change_2011_2022_2m.tif"), np.where(cls > 0, dC, np.nan).astype(np.float32), s, 2.0, nodata=np.nan, desc="2022 minus 2011 canopy height, m (density-matched)")
    for k_, nm in ((3, "gain"), (4, "loss")):
        m = (cls == k_).astype(np.uint8)
        for geom, v in shapes(m, mask=m > 0, transform=from_origin(G["X0"], G["Y1"], 2.0, 2.0), connectivity=8):
            p_ = geom["coordinates"]; from rasterio.features import geometry_mask
            inside = ~geometry_mask([geom], out_shape=m.shape, transform=from_origin(G["X0"], G["Y1"], 2.0, 2.0))
            wp.poly(orient(p_)); wp.record(SITECODE[s], nm, round(poly_area(p_), 1), nz(float(np.nanmean(dC[inside])), 2))
    Lt = pd.read_pickle(os.path.join(C, f"lost_trees_{s}.pkl"))
    for _, r in Lt.iterrows(): wlst.point(float(r.x), float(r.y)); wlst.record(SITECODE[s], nz(r.h2011_m, 2), nz(r.h2022_max_within2m, 2), r.lc2022, G["units"][int(r.unit)-1] if r.unit > 0 else "")
shp_close(wp, os.path.join(STG, "change", "Canopy_change_2011_2022_patches")); shp_close(wlst, os.path.join(STG, "change", "Crowns_lost_since_2011"))
# ---- 5. canopy height 2022 (0.5 m) and ground model (1 m)
for s in SITE_KEYS:
    G = grid_of(s); Lz = np.load(os.path.join(C, f"layers_{s}.npz"))
    tif(os.path.join(STG, "chm", f"{SITECODE[s]}_canopy_height_2022_50cm.tif"), np.where(G["proc05"], Lz["CHM05"], np.nan).astype(np.float32), s, 0.5, nodata=np.nan, desc="Vegetation height above ground 2022, m (buildings removed)")
    tif(os.path.join(STG, "chm", f"{SITECODE[s]}_ground_2022_1m.tif"), np.where(G["proc1"], Lz["DTM1"], np.nan).astype(np.float32), s, 1.0, nodata=np.nan, desc="Ground elevation 2022, NAVD88 (GEOID18) m")
    tif(os.path.join(STG, "chm", f"{SITECODE[s]}_buildings_2022_50cm.tif"), np.where(G["proc05"], Lz["BLD05"], 0).astype(np.uint8), s, 0.5, nodata=0, desc="1 = building (RIGIS 2022 footprints checked against lidar)")
print(log)