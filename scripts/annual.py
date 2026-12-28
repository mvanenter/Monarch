exec(open('fetch.py').read().split('def page')[0])
def annual(y):
 def get(i):fetch(f'y{y}_{i:05}.json',url,dict(p,year=y,offset=i))
 get(0)
 n=json.load(open(f'y{y}_00000.json',encoding='utf8'))['count']
 for i in range(300,n,300):get(i)
with cf.ThreadPoolExecutor(3) as pool:list(pool.map(annual,range(2016,2026)))
