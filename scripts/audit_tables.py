"""Audit source tables, GeoJSON and embedded atlas (pandas required)."""
from pathlib import Path
import json,re,pandas as pd, numpy as np
root=Path(__file__).resolve().parents[1]; t=root/'data/tables'
r,l,m,a,c=[pd.read_csv(t/f) for f in ['Registry_175.csv','Links_175.csv','Municipal_175.csv','GI_annual_175.csv','Comparison_175.csv']]
g=json.loads((root/'data/IGs_175_web.geojson').read_text()); p=pd.DataFrame([f['properties'] for f in g['features']])
h=(root/'docs/index.html').read_text(); embedded=lambda name: json.loads(re.search(r'id="'+name+r'">(.*?)</script>',h,re.S)[1])
ids=set(r.gi_id); years=set(range(1985,2026))
assert len(r)==len(ids)==175 and len(p)==175 and p.gi_id.is_unique
assert all(set(x.gi_id)==ids for x in (p,l,a))
assert len(l)==2405 and not l.duplicated(['gi_id','IBGE code']).any()
assert len(m)==5570 and m['IBGE code'].is_unique and set(l['IBGE code'])==set(m.loc[m['GI linked (integrated)'],'IBGE code'])
assert len(a)==7175 and not a.duplicated(['gi_id','Year']).any() and all(set(x.Year)==years for _,x in a.groupby('gi_id'))
assert len(c)==82 and not c.duplicated(['Year','Group']).any()
assert p.set_index('gi_id').n_municipalities.sort_index().equals(l.groupby('gi_id')['IBGE code'].nunique().sort_index())
q=r.merge(p,on='gi_id',suffixes=('_r','_g')); assert all((q[k+'_r']==q[k+'_g']).all() for k in ['label','category','especie']) and (q.produto==q.produto_servico).all()
assert embedded('igdata')==g
assert set((v['gi_id'],int(v['ibge_code'])) for v in embedded('linksdata'))==set(zip(l.gi_id,l['IBGE code']))
assert {v['cet_id'] for v in embedded('registrydata')}==ids
annual=embedded('annualdata');assert set(annual['records'])==ids and set(annual['years'])==years
cols={'forest':'Forest & savanna','herb':'Native herbaceous & shrub','pasture':'Pasture','mosaic':'Mosaic of uses','temp':'Temporary crops','perennial':'Perennial crops','plantation':'Forest plantations','water':'Water & aquaculture','urban':'Urban area','other':'Other non-vegetated'}
for i, rows in a.groupby('gi_id'):
 record=annual['records'][i]; rows=rows.sort_values('Year')
 assert np.allclose(record['obs'],rows['Observed area ha'],rtol=0,atol=1e-5)
 for key,col in cols.items(): assert np.allclose(record['a'][key],rows[col],rtol=0,atol=1e-5), (i,key)
assert a[['Native vegetation (%)','Farming (%)']].apply(lambda v:v.between(0,100).all()).all()
maxdiff={}
for y,x,z in [(1985,'nat1985','Native vegetation (%)'),(2025,'nat2025','Native vegetation (%)'),(2025,'farm2025','Farming (%)'),(2025,'obs_ha','Observed area ha')]:
 j=p.merge(a[a.Year==y],on='gi_id'); diff=float((j[x]-j[z]).abs().max()); assert diff<1e-4;maxdiff[x]=diff
sets=l.groupby('gi_id')['IBGE code'].apply(lambda x:tuple(sorted(x)))
result={'registrations':len(r),'modalities':r.especie.value_counts().to_dict(),'categories':r.category.nunique(),'territorial_sources':p.fonte_territorial.value_counts().to_dict(),'geometry_types':pd.Series([f['geometry']['type'] for f in g['features']]).value_counts().to_dict(),'unique_gi_municipality_pairs':len(l),'distinct_linked_municipalities':l['IBGE code'].nunique(),'municipalities_multiple_GIs':int((l.groupby('IBGE code').size()>1).sum()),'distinct_municipal_sets':sets.nunique(),'municipalities_total':len(m),'unlinked_municipalities':int((~m['GI linked (integrated)']).sum()),'annual_gi_rows':len(a),'annual_years':[1985,2025],'comparison_rows':len(c),'missing_geospatial_fields':p.isna().sum().loc[lambda x:x>0].to_dict(),'missing_municipal_fields':m.isna().sum().loc[lambda x:x>0].to_dict(),'missing_municipality_gdp':m.loc[m['GDP 2023 (BRL thousand)'].isna(),['IBGE code','Municipality']].to_dict('records'),'atlas_geojson_exact_match':True,'atlas_links_exact_pairs':True,'atlas_annual_area_series_match':True,'cross_table_max_absolute_difference':maxdiff,'notes_exceeding_254_utf8_bytes':p.loc[p.observacoes.apply(lambda s:len(s.encode('utf8'))>254),'gi_id'].tolist()}
(root/'validation/table_checks.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
