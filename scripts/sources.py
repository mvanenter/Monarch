exec(open('fetch.py').read().split("fetch('counts.json'")[0])
for c in q['country']:
 fetch(c+'.json',url,dict(q,country=c,limit=0,facet=['license','month']))
fetch('sources.json',url,dict(q,license=['CC0_1_0','CC_BY_4_0'],facet='dataset_key',facet_limit=1000,limit=0))
for d in json.load(open('sources.json'))['facets'][0]['counts']:
 k=d['name']
 fetch(k+'.json',base+'dataset/'+k)

