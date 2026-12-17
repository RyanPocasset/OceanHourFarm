# Write the forest tables workbook and the tree inventory CSV
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
OUT = os.path.join(os.getcwd(), "AGIKS-Psi_OHF"); TB = os.path.join(OUT, "tables"); os.makedirs(TB, exist_ok=True)
FT = 3.28084; SN = {s: SITE_NAMES[s] for s in SITE_KEYS}
chg = json.load(open(os.path.join(C, "change_summary.json"))); reg = json.load(open(os.path.join(C, "registration.json"))); fetch = json.load(open(os.path.join(C, "fetch_summary.json")))
def r2(v, d=2):
    try: return None if v is None or not np.isfinite(v) else round(float(v), d)
    except Exception: return v
# ---------------- inventory
inv = []
for s in SITE_KEYS:
    F = FINAL[s]
    for t, r in F.iterrows():
        inv.append({"Site": SN[s], "Unit": r.unit_name, "Tree ID": int(t), "Rank by height (site)": int(r["rank"]), "Height above ground (m)": r2(r.height_m), "Height above ground (ft)": r2(r.height_m*FT, 1),
                    "Height from highest ground within 3 m (m)": r2(r.height_min_m), "Steep or walled ground": "Yes" if r.steep_flag else "No",
                    "Treetop elevation, NAVD88 (m)": r2(r.top_z), "Treetop elevation (ft)": r2(r.top_z*FT, 1), "Ground at base, NAVD88 (m)": r2(r.ground_top),
                    "Crown diameter (m)": r2(r.crown_diam_m, 1), "Crown area (m²)": r2(r.crown_area_m2, 1), "Crown base height, est. (m)": r2(r.cbh_m, 1), "Crown hull volume (m³)": r2(r.crown_vol_m3, 0),
                    "Leaf type": r.leaf_type, "Leaf type evidence": r.leaf_evidence, "Condition": r.condition, "Condition note": r.condition_note, "Field check": r.check_note,
                    "Summer NDVI 2012": r2(r.ndvi_2012, 3), "Summer NDVI 2018": r2(r.ndvi_2018, 3), "Summer NDVI 2023": r2(r.ndvi_2023, 3), "Summer NDVI 2025": r2(r.ndvi_2025, 3),
                    "Height growth 2011–2022, bias-adjusted (m)": r2(r.growth_2011_2022_adj_m), "In 2011": r.status_2011, "Lidar returns in crown (2022)": int(r.n_pts_tree),
                    "Latitude": r2(r.lat, 6), "Longitude": r2(r.lon, 6), "Easting, EPSG:6348 (m)": r2(r.top_x), "Northing, EPSG:6348 (m)": r2(r.top_y)})
INV = pd.DataFrame(inv); INV.to_csv(os.path.join(TB, "Tree_inventory_2022.csv"), index=False)
# ---------------- summary rows (one column per site)
def col(fn): return [fn(s) for s in SITE_KEYS]
def gmed(s, q=0.5): g = FINAL[s].growth_2011_2022_adj_m.dropna(); return r2(g.quantile(q)) if len(g) else None
summary = [
 ["Town", *col(lambda s: SITE_TOWN[s]), ""],
 ["Site area", *col(lambda s: SUMM[s]["site_ha"]), "ha"], ["Site area", *col(lambda s: round(SUMM[s]["site_ha"]*2.47105, 1)), "acres"],
 ["Land (water excluded)", *col(lambda s: SUMM[s]["land_ha"]), "ha"],
 ["Trees ≥ 5 m tall (2022)", *col(lambda s: SUMM[s]["n_trees"]), "count"], ["Trees per hectare of land", *col(lambda s: round(SUMM[s]["n_trees"]/SUMM[s]["land_ha"])), "trees/ha"],
 ["Tallest tree, height above ground", *col(lambda s: r2(FINAL[s].height_m.iloc[0])), "m"], ["Tallest tree, height above ground", *col(lambda s: r2(FINAL[s].height_m.iloc[0]*FT, 1)), "ft"],
 ["Tallest tree, treetop elevation (NAVD88)", *col(lambda s: r2(FINAL[s].top_z.iloc[0])), "m"], ["Tallest tree, unit", *col(lambda s: FINAL[s].unit_name.iloc[0]), ""],
 ["Tree canopy (crowns ≥ 5 m), 2022", *col(lambda s: SUMM[s]["canopy5_pct"]), "% of land"],
 ["Buildings and paved or hard surface, 2022", *col(lambda s: round(100*(SUMM[s]["lc_ha"]["Building"] + SUMM[s]["lc_ha"]["Paved / hard surface"])/SUMM[s]["land_ha"], 1)), "% of land"],
 ["Woody cover ≥ 2 m, 2011 → 2022", *col(lambda s: f"{chg[s]['cover_ge2m_2011_pct']:.1f} → {chg[s]['cover_ge2m_2022_pct']:.1f}"), "% of land assessed"],
 ["Canopy lost / gained since 2011 (height change ≥ 2 m)", *col(lambda s: f"{chg[s]['loss_ha']:.2f} / {chg[s]['gain_ha']:.2f}"), "ha"],
 ["Crowns ≥ 5 m in 2011 now gone", *col(lambda s: chg[s]["lost_crowns_since_2011"]), "count"],
 ["Median tree height growth 2011–2022 (bias-adjusted)", *col(gmed), "m"],
 ["Lidar returns, 2022 (view area)", *col(lambda s: exp[s]["points"]), "count"],
]
# ---------------- workbook
wb = Workbook(); HDR = PatternFill("solid", fgColor="0A2540"); HF = Font(bold=True, color="FFFFFF"); TF = Font(bold=True, size=13); thin = Side(style="thin", color="DBE3E8")
def sheet(ws, title, header, rows, widths=None, note=None):
    ws.append([title]); ws["A1"].font = TF
    ws.append(header)
    for c in ws[2]: c.fill = HDR; c.font = HF; c.alignment = Alignment(wrap_text=True, vertical="center")
    for r in rows: ws.append(list(r))
    if note: ws.append([]); ws.append([note]); ws.cell(ws.max_row, 1).font = Font(italic=True, color="566673")
    ws.freeze_panes = "B3"
    for i, w in enumerate(widths or [], start=1): ws.column_dimensions[get_column_letter(i)].width = w
ws = wb.active; ws.title = "Summary"
sheet(ws, "PPLT AGIKS-psi: Ocean Hour Farm at a glance", ["Measure", *[SN[s] for s in SITE_KEYS], "Unit"], summary, [46, 26, 12],
      "PPLT-AGIKS, Pocasset Pokanoket Land Trust, December 2026. The farm outline comes from Ocean Hour Farm's own map. Trees are crowns ≥ 5 m whose crown-top centre lies inside it.")
# units
urows = []
for s in SITE_KEYS:
    cu = chg[s]["by_unit"]
    for u in SUMM[s]["units"]:
        c_ = cu.get(u["name"], {}); lc = u["lc_ha"]
        urows.append([SN[s], u["name"], u["ha"], u["land_ha"], u["trees"], round(u["trees"]/u["land_ha"]) if u["land_ha"] else None, u["canopy5_pct"], u["built_pct"],
                      *[lc[LC_NAMES[k]] for k in range(1, 10)], r2(c_.get("cover_ge2m_2011_pct"), 1), r2(c_.get("cover_ge2m_2022_pct"), 1), r2(c_.get("loss_ha")), r2(c_.get("gain_ha"))])
sheet(wb.create_sheet("Farm units"), "Farm units: area, trees, land cover and change",
      ["Site", "Unit", "Area (ha)", "Land (ha)", "Trees ≥ 5 m", "Trees per ha", "Tree canopy (% of land)", "Built: buildings + paved (% of land)", *[f"{LC_NAMES[k]} (ha)" for k in range(1, 10)],
       "Woody cover ≥ 2 m 2011 (%)", "Woody cover ≥ 2 m 2022 (%)", "Canopy lost (ha)", "Canopy gained (ha)"], urows, [30, 30] + [11]*21,
      "The units are the farm's two fields on Ocean Hour Farm's map: the main farm south of Harrison Avenue and the north field across it.")
# land cover
lrows = [[LC_NAMES[k], *[v for s in SITE_KEYS for v in (SUMM[s]["lc_ha"][LC_NAMES[k]], round(100*SUMM[s]["lc_ha"][LC_NAMES[k]]/SUMM[s]["site_ha"], 1))]] for k in range(1, 10)]
sheet(wb.create_sheet("Land cover"), "Land cover, 2022 (0.5 m), share of the whole site", ["Class", *[f"{SN[s]} ({u})" for s in SITE_KEYS for u in ("ha", "% of site")]], lrows, [26] + [14]*8)
# structure and condition
crow = []
def q_(s, c, q): return r2(FINAL[s][c].quantile(q), 1)
for lab_, fn, unit in [("Canopy height, median of tree canopy", lambda s: r2(float(np.median(np.load(os.path.join(C, f"layers_{s}.npz"))["CHM05"][np.isin(np.load(os.path.join(C, f"landcover_{s}.npy")), [7, 8, 9]) & grid_of(s)["land05"]])), 1), "m"),
                       ("Canopy height, 95th percentile", lambda s: r2(float(np.percentile(np.load(os.path.join(C, f"layers_{s}.npz"))["CHM05"][np.isin(np.load(os.path.join(C, f"landcover_{s}.npy")), [7, 8, 9]) & grid_of(s)["land05"]], 95)), 1), "m"),
                       ("Trees ≥ 20 m", lambda s: int((FINAL[s].height_m >= 20).sum()), "count"), ("Trees 10–20 m", lambda s: int(((FINAL[s].height_m >= 10) & (FINAL[s].height_m < 20)).sum()), "count"),
                       ("Trees 5–10 m", lambda s: int((FINAL[s].height_m < 10).sum()), "count"), ("Median tree height", lambda s: q_(s, "height_m", .5), "m"),
                       ("Median crown diameter", lambda s: q_(s, "crown_diam_m", .5), "m"), ("Median crown base height (est.)", lambda s: q_(s, "cbh_m", .5), "m")]:
    crow.append([lab_, *col(fn), unit])
for lt_ in ["Deciduous", "Evergreen", "Mixed/uncertain", "Unknown"]: crow.append([f"Leaf type: {lt_}", *col(lambda s: int((FINAL[s].leaf_type == lt_).sum())), "trees"])
for cd_ in ["Healthy", "Stressed/declining", "Dead/dying", "Not assessed"]: crow.append([f"Condition: {cd_}", *col(lambda s: int((FINAL[s].condition == cd_).sum())), "trees"])
crow.append(["Not assessed: crown < 10 m²", *col(lambda s: int((FINAL[s].condition_note == "crown < 10 m²").sum())), "trees"])
crow.append(["Not assessed: low greenness every year", *col(lambda s: int(FINAL[s].condition_note.str.startswith("low greenness").sum())), "trees"])
crow.append(["Objects removed as not trees (poles, wires, lights, roofs)", *col(lambda s: int(sum(SUMM[s]["not_tree_removed"].values()))), "count"])
crow.append(["Kept but flagged for a field check (possible pole, snag or light)", *col(lambda s: int((FINAL[s].check_note != "").sum())), "trees"])
sheet(wb.create_sheet("Condition"), "Structure and condition, 2022", ["Measure", *[SN[s] for s in SITE_KEYS], "Unit"], crow, [46, 26, 12],
      "Condition compares each crown's summer NDVI (NAIP 2023 and 2025) with tall crowns of the same leaf type at the same site and year: dead/dying ≥ 0.20 below and down ≥ 0.10 since 2014–18; stressed/declining ≥ 0.10 below and down ≥ 0.08. Crowns that read low every year (paving, water or shade under them) are not assessed.")
# change
ch_rows = [["Points per m², 2011 / 2022 (2022 thinned to 2011)", *col(lambda s: f"{chg[s]['density_2011_pts_m2']} / {chg[s]['density_2022_pts_m2']}"), "pts/m²"],
           ["Land assessed", *col(lambda s: r2(chg[s]["assessed_ha"])), "ha"]]
for k_, lab_ in [("cover_ge2m_2011_pct", "Woody cover ≥ 2 m, 2011"), ("cover_ge2m_2022_pct", "Woody cover ≥ 2 m, 2022"), ("cover_ge5m_2011_pct", "Canopy ≥ 5 m, 2011"), ("cover_ge5m_2022_pct", "Canopy ≥ 5 m, 2022")]:
    ch_rows.append([lab_, *col(lambda s: r2(chg[s][k_], 1)), "% of assessed"])
for k_, lab_ in [("loss_ha", "Canopy lost (height down ≥ 2 m)"), ("gain_ha", "Canopy gained (height up ≥ 2 m)"), ("stable_canopy_ha", "Stable canopy"), ("stable_open_ha", "Stable open")]:
    ch_rows.append([lab_, *col(lambda s: r2(chg[s][k_])), "ha"])
ch_rows += [["Crowns ≥ 5 m in 2011 now gone", *col(lambda s: chg[s]["lost_crowns_since_2011"]), "count"],
            ["Trees with a 2011 treetop measurement", *col(lambda s: int(FINAL[s].growth_2011_2022_adj_m.notna().sum())), "count"],
            ["Median height growth 2011–2022 (bias-adjusted)", *col(gmed), "m"], ["Growth, 25th–75th percentile", *col(lambda s: f"{gmed(s, .25)} – {gmed(s, .75)}"), "m"],
            ["Sparse-2011 treetop undershoot removed", *col(lambda s: chg[s]["thin_bias_median_m"]), "m"]]
for st_ in STAT_ORDER: ch_rows.append([f"In 2011: {st_}", *col(lambda s: int((FINAL[s].status_2011 == st_).sum())), "trees"])
sheet(wb.create_sheet("Change 2011-2022"), "Woody cover 2011 vs 2022 (2 m cells, 2022 thinned to 2011 density)", ["Measure", *[SN[s] for s in SITE_KEYS], "Unit"], ch_rows, [50, 26, 14],
      "Gain and loss are 2 m cells whose canopy height rose or fell by 2 m or more (new canopy and growth both count as gain). Cells that were not green in NAIP 2012 (for 2011) or NAIP 2021/2023 (for 2022) count as open, so demolished buildings and poles do not read as canopy.")
# tallest
trow = []
for s in SITE_KEYS:
    for t, r in FINAL[s].head(25).iterrows():
        trow.append([SN[s], int(r["rank"]), r.unit_name, r2(r.height_m), r2(r.height_m*FT, 1), r2(r.height_min_m) if r.steep_flag else None, r2(r.top_z), r2(r.ground_top), r.leaf_type, r.condition,
                     r2(r.growth_2011_2022_adj_m), r2(r.crown_diam_m, 1), "Yes" if r.steep_flag else "No", r2(r.lat, 6), r2(r.lon, 6), int(t)])
sheet(wb.create_sheet("Tallest trees"), "Tallest 25 trees on the farm", ["Site", "Rank", "Unit", "Height above ground (m)", "Height above ground (ft)", "Height from the high side (steep ground, m)",
      "Treetop elevation, NAVD88 (m)", "Ground at base, NAVD88 (m)", "Leaf type", "Condition", "Height growth 2011–2022, bias-adjusted (m)", "Crown diameter (m)", "Steep or walled ground", "Latitude", "Longitude", "Tree ID"],
      trow, [30, 7, 28] + [12]*13, "Trees on steep or walled ground (a bank, wall or embankment) are ranked by their height above the higher ground within 3 m.")
wsI = wb.create_sheet("Tree inventory"); sheet(wsI, "Every tree ≥ 5 m (2022 lidar)", list(INV.columns), INV.itertuples(index=False), [30, 28] + [12]*29)
METHODS_ROWS = METHODS_OHF
sheet(wb.create_sheet("Methods"), "Methods, sources and limits", ["Topic", "Notes"], METHODS_ROWS, [22, 150])
for row in wb["Methods"].iter_rows(min_row=3):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
xl = os.path.join(TB, "OHF_forest_tables.xlsx"); wb.save(xl)
print("inventory rows", len(INV), "| sheets", wb.sheetnames, "| xlsx KB", round(os.path.getsize(xl)/1e3))