# Auditoria técnica | Technical validation — 2026-12-30

| Teste / Check | Resultado / Result |
|---|---|
| Cadastro and GeoJSON | 175 unique IDs; 140 IP, 35 DO; 13 categories |
| Input geometry | 157 Polygon + 18 MultiPolygon; 175 valid, nonempty |
| GeoPackage | 175 valid/nonempty and topologically equivalent; 41 attributes, numeric difference 0 |
| Shapefile | 175 valid/nonempty and topologically equivalent; 40 mapped fields; maximum numerical difference 9.10 × 10⁻¹³; empty text may become null |
| Links | 2,405 unique pairs; 1,946 linked municipalities; 370 with multiple GIs; 166 distinct municipal sets |
| Municipal | 5,570 unique codes; 3,624 without link; agreement with Links |
| Annual | 7,175 unique GI-year pairs; 175 GIs × 41 years (1985–2025) |
| Registry/geometry | label, product, category, modality and municipal counts agree |
| Atlas | embedded GeoJSON identical; registry IDs and link pairs match; observed area and ten grouped areas by year agree with CSV |
| Endpoint agreement | native 1985/2025 and farming 2025 maximum difference < 0.000001 pp; observed area < 0.000001 ha |
| Comparison | 82 unique group-year rows |

Ressalvas / Caveats:
- 174 missing legal area values and 170 missing geospatial concession date fields; all dates are in Registry_175.csv.
- Boa Esperança do Norte (5101837) lacks 15 socioeconomic fields. The 3,624 blank GI names correspond to unlinked municipalities.
- Eleven observations exceed 254 UTF-8 bytes. DBF omits full observacoes column, preserved in GeoPackage, GeoJSON and attributes CSV. See table_checks.json.
- Municipal approximations; geometry validity does not establish legal precision or independently validate source unions. MapBiomas Collection 11 is identified in source documentation. Original workbook and full source unions were not independently verified; reuse conditions are documented in LICENSING.md.

Machine-readable results: [formats](format_checks.json), [tables](table_checks.json). Reproduce with scripts/export_formats.py (GDAL bindings) and scripts/audit_tables.py (pandas/numpy).

### Atlas HTML
Static checks passed: inline JavaScript syntax, embedded JSON parsing, all seven relative download targets and identical download copies. Browser interaction and visual rendering were not tested: the local Chromium executable was unavailable. Static tests do not establish live GitHub Pages behavior. See html_checks.json.

### Metadados / Metadata
Author data and FAPESP grants added. Collection 11 identified in current Atlas and earlier manuscripts; original raw workbook was not independently verified. See metadata/SOURCES.md. No spatial or tabular data altered.

### DOI and citation metadata
Citation metadata identify DOI 10.5281/zenodo.25810482. GeoPackage metadata added; all 175 feature records and geometry blobs compared exactly with the prior GeoPackage. Shapefile components, original source/GeoJSON/CSV files, embedded data and JavaScript are unchanged. New shapefile citation sidecar added. CC BY 4.0 is documented in the license notice, citation, HTML and GeoPackage metadata for original author-owned dataset contributions, documentation and visualizations. The source terms and software exclusions remain applicable.
