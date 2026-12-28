from analyse import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import PathPatch,Rectangle
from matplotlib.path import Path as MP
ink='#211F1B';paper='#F2E9D5'
colors=['#E8AF58','#DE812E','#C9551C','#983615','#5D2111']
plt.rcParams.update({'font.family':'Georgia','text.color':ink})
shapes=[]
for country in land.values():
 for p in sh.get_parts(country):
  if p.geom_type!='Polygon' or p.area<0.002:continue
  shapes.append(MP.make_compound_path(*[MP(np.array(tr.transform(*r.xy)).T/1000) for r in [p.exterior,*p.interiors]]))
for size,metric in [(50,'per10k'),(50,'n'),(25,'per10k'),(100,'per10k')]:
 g=pd.read_csv(f'grid{size}.csv')
 fig=plt.figure(figsize=(12,14),facecolor=paper)
 def label(x,y,s,font=12,**kw):fig.text(x,y,s,fontsize=font,**kw)
 label(.055,.957,'MONARCH',34)
 label(.945,.962,'Danaus plexippus',18,ha='right',style='italic')
 unit='Records per 10,000 in each season' if metric!='n' else 'Records per cell'
 label(.055,.928,f'A continent in four seasons    /    2016–2025    /    {size} km grid',15)
 label(.945,.928,'STAGE 1   ·   OBSERVATIONS',10,ha='right')
 for k,s in enumerate(seasons):
  left=.045+.47*(k%2);bottom=.514-.39*(k//2)
  z=g[g.season==s]
  ax=fig.add_axes([left,bottom,.44,.35]);ax.set(xlim=(-3650,3550),ylim=(-2850,4700),aspect='equal');ax.axis('off')
  for path in shapes:ax.add_patch(PathPatch(path,facecolor='#FCF7E9',edgecolor='#807965',lw=.32))
  xy=z[['i','j']].values[:,None,:]+np.array([[0,0],[1,0],[1,1],[0,1]])
  ax.add_collection(PolyCollection(xy*size,facecolors=np.array(colors)[np.digitize(z[metric],[2,5,10,25])],edgecolors='none'))
  label(left+.01,bottom+.353,s,21)
  label(left+.433,bottom+.355,['Dec – Feb','Mar – May','Jun – Aug','Sep – Nov'][k]+f'    /    {z.n.sum():,} records',11,ha='right')
 label(.055,.091,unit,13)
 for j,t in enumerate(['<2','2 – <5','5 – <10','10 – <25','25+']):
  x=.43+j*.108;fig.add_artist(Rectangle((x,.09),.015,.013,transform=fig.transFigure,color=colors[j]));label(x+.021,.091,t,10)
 label(.055,.059,'Blank areas have no retained records. Reporting varies by place and season. All recorded stages and unknown stages included.',10)
 label(.055,.032,'GBIF occurrence search  /  Natural Earth  /  North America Albers Equal Area',9)
 label(.945,.032,'MELANIE VAN ENTER · CARTOGRAPHY & DESIGN',9,ha='right')
 fig.savefig(f'{metric}{size}.png',dpi=220);plt.close(fig)

