"""Run with Python 3 from the repository root. No external dependencies."""
import csv
from collections import Counter
from math import isclose

def read(name):
    with open('data/' + name + '.csv', encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))

grid = read('monarch')
credits = read('contributors')
sources = read('publishers')
assert len(credits) == len({r['gbifID'] for r in credits}) == 27960
assert len(grid) == len({(r['season'],r['i'],r['j']) for r in grid}) == 2885
assert Counter(r['licence'] for r in credits) == {'CC0 1.0':9866, 'CC BY 4.0':18094}
assert len(sources) == 7
for source in sources:
    subset = [r for r in credits if r['datasetKey']==source['datasetKey']]
    assert len(subset)==int(source['count'])
    assert sum(r['licence']=='CC BY 4.0' for r in subset)==int(source['CC_BY'])
    assert sum(r['licence']=='CC0 1.0' for r in subset)==int(source['CC0'])
for season, n, cells in [('Winter',1269,182),('Spring',2945,489),('Summer',13782,1160),('Autumn',9964,1054)]:
    rows = [r for r in grid if r['season']==season]
    assert len(rows)==cells and sum(int(r['n']) for r in rows)==n
    assert isclose(sum(float(r['per10k']) for r in rows),10000)
    for r in rows:
        x,y=int(r['i'])*50000,int(r['j'])*50000
        assert -3580000<x<x+50000<4100000 and -3020000<y<y+50000<3500000
        assert isclose(float(r['per10k']),10000*int(r['n'])/n)
    print(season, n, 'records in', cells, 'cells')

