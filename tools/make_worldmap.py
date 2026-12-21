"""One-off: builds static/worldmap.json (hand-drawn world outline + projection) from Natural Earth.
Needs: pip install geopandas==0.14.4  (not needed to build the site)."""
import json, math, random, warnings
warnings.filterwarnings("ignore")
import geopandas as gpd
from shapely.ops import unary_union
random.seed(7)
w = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
w = w[w.name != "Antarctica"]
land = unary_union(list(w.geometry)).simplify(0.45, preserve_topology=False)
W = 1000.0
def miller(lat): return 1.25*math.log(math.tan(math.pi/4+0.4*math.radians(lat)))
LAT0, LAT1 = 83.5, -56.0
Y0, Y1 = miller(LAT0), miller(LAT1)
H = round(W*(Y0-Y1)/(2*math.pi), 1)
def proj(lon, lat): return ((lon+180)/360*W, (Y0-miller(lat))/(Y0-Y1)*H)
def wob(pts):
    out = []; ph = random.random()*6; ph2 = random.random()*6
    for i,(x,y) in enumerate(pts):
        out.append((x+math.sin(i*.9+ph)*.9+random.uniform(-.5,.5), y+math.cos(i*.7+ph2)*.9+random.uniform(-.5,.5)))
    return out
def dens(ring):
    pts=[]; 
    for (a,b) in zip(ring[:-1],ring[1:]):
        n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for k in range(n): pts.append((a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n))
    return pts
polys = land.geoms if hasattr(land,"geoms") else [land]
d = []
for p in polys:
    if p.area < 1.2: continue
    for ring in [p.exterior]:
        pr = [proj(lon, max(min(lat, LAT0), LAT1)) for lon,lat in ring.coords]
        pts = wob(dens(pr))
        d.append("M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+"Z")
json.dump({"W":W,"H":H,"LAT0":LAT0,"LAT1":LAT1,"Y0":Y0,"Y1":Y1,"d":"".join(d)}, open("/home/claude/repo/static/worldmap.json","w"))
print(len(d), H, len("".join(d))//1024, "KB")
