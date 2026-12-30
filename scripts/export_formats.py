#!/usr/bin/env python3
"""Export only the supplied web geometries. Requires GDAL Python bindings."""
import json,csv, math, zipfile, pathlib, sys
from osgeo import ogr, osr
ogr.UseExceptions()
root=pathlib.Path(__file__).resolve().parents[1]
data=root/'data'
source=data/'IGs_175_web.geojson'
features=json.loads(source.read_text())['features']
props=list(dict.fromkeys(k for f in features for k in f['properties']))
aliases=dict(zip(props, """gi_id gi_nome produto especie uf categoria source n_mun a_ibge_km2 a_geom_km2 nat1985 nat2025 nat_delta farm2025 obs_ha coffee_pct past_pct pop2025 gdp2023 legal_km2 label category bound_meth uf_codes n_landuse n_shared a_mun_km2 a_mb_km2 nat25_pct nat85_pct nat_chg_pp agro25_pct geom_rep rotulo fonte_terr fonte_geom conf_doc status_rev OMITTED data_rev data_conc""".split()))
assert len(aliases)==len(props) and len(set(aliases.values()))==len(props) and max(map(len,aliases.values()))<=10
crs=osr.SpatialReference(); crs.ImportFromEPSG(4326); crs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
types={}
for k in props:
 vs=[f['properties'].get(k) for f in features if f['properties'].get(k) is not None]
 types[k]=ogr.OFTInteger if all(type(v)==int for v in vs) else ogr.OFTReal if all(type(v) in (int,float) for v in vs) else ogr.OFTString
with (data/'IGs_175_attributes.csv').open('w',encoding='utf-8',newline='') as out:
 w=csv.DictWriter(out,fieldnames=props); w.writeheader(); w.writerows(f['properties'] for f in features)
with (root/'metadata'/'shapefile_field_map.csv').open('w',encoding='utf-8',newline='') as out:
 w=csv.writer(out);w.writerow(['original_field','dbf_field','notes'])
 for k,v in aliases.items(): w.writerow([k,'' if v=='OMITTED' else v,'Full text in GeoPackage, GeoJSON and attributes CSV / texto integral nos formatos completos' if v=='OMITTED' else ''])
def write(driver,path,shp=False):
 drv=ogr.GetDriverByName(driver)
 if path.exists(): drv.DeleteDataSource(str(path))
 ds=drv.CreateDataSource(str(path))
 layer=ds.CreateLayer('IGs_175' if shp else 'gi_footprints',crs,ogr.wkbMultiPolygon,options=['ENCODING=UTF-8'] if shp else ['GEOMETRY_NAME=geom'])
 keys=[k for k in props if not (shp and aliases[k]=='OMITTED')]
 for k in keys:
  field=ogr.FieldDefn(aliases[k] if shp else k,types[k])
  if shp:
   if types[k]==ogr.OFTString: field.SetWidth(max(1,max(len(str(f['properties'].get(k) or '').encode('utf-8')) for f in features)))
   elif types[k]==ogr.OFTReal: field.SetWidth(28);field.SetPrecision(12)
  layer.CreateField(field)
 for f in features:
  out=ogr.Feature(layer.GetLayerDefn())
  for k in keys:
   v=f['properties'].get(k)
   if v is not None: out.SetField(aliases[k] if shp else k,v)
  geom=ogr.CreateGeometryFromJson(json.dumps(f['geometry']))
  assert geom.IsValid() and not geom.IsEmpty()
  out.SetGeometry(ogr.ForceToMultiPolygon(geom))
  layer.CreateFeature(out)
 ds=None
 return keys
gp=data/'IGs_175.gpkg'; sh=data/'shapefile'/'IGs_175.shp'
write('GPKG',gp); keys=write('ESRI Shapefile',sh,True)
report=[]
for name,path,shp in [('GeoPackage',gp,False),('Shapefile',sh,True)]:
 ds=ogr.Open(str(path)); lyr=ds.GetLayer(); orig={f['properties']['gi_id']:f for f in features}; ids=set(); diffs=[]; err=0
 assert lyr.GetSpatialRef().IsSame(crs), name
 for f in lyr:
  i=f['gi_id']; assert i not in ids;ids.add(i)
  g=f.GetGeometryRef(); old=ogr.ForceToMultiPolygon(ogr.CreateGeometryFromJson(json.dumps(orig[i]['geometry'])))
  assert g and g.IsValid() and not g.IsEmpty() and old.Equals(g) or (g and g.IsValid() and old.SymDifference(g).IsEmpty()), i
  for k in (keys if shp else props):
   got=f.GetField(aliases[k] if shp else k); expected=orig[i]['properties'].get(k)
   if shp and expected=='' and got is None: continue
   if isinstance(expected,float):
    if got is None or not math.isclose(got,expected,rel_tol=1e-12,abs_tol=1e-10): diffs.append((i,k,expected,got))
    elif got is not None: err=max(err,abs(got-expected))
   elif got!=expected: diffs.append((i,k,expected,got))
 assert ids==set(orig) and not diffs, (name,diffs[:10])
 report.append(dict(format=name,features=len(ids),valid=len(ids),nonempty=len(ids),topologically_equivalent=len(ids),attributes_checked=len(keys if shp else props),max_absolute_numeric_difference=err))
 ds=None
with zipfile.ZipFile(data/'IGs_175_shapefile.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted((data/'shapefile').glob('IGs_175.*')): z.write(p,p.name)
 z.write(root/'metadata'/'shapefile_field_map.csv','shapefile_field_map.csv')
 z.write(data/'IGs_175_attributes.csv','IGs_175_attributes.csv')
(root/'validation'/'format_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
