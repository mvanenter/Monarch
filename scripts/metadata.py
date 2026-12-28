exec(open('fetch.py').read().split("fetch('counts.json'")[0])
import csv
for k in sorted(set(r['source'] for r in csv.DictReader(open('audit.csv',encoding='utf8')))):
 fetch(k+'.json',base+'dataset/'+k)
