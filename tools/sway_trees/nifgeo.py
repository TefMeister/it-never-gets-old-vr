import sys, struct
from pathlib import Path
sys.path.insert(0, str(Path.home()/'github-backups/_outside/fnv-mcp/bridge'))
from fnv_mcp.assets.nif import schema
from fnv_mcp.assets.nif.schema import F, A, NiGeometryData, TYPES
from fnv_mcp.assets import nif
import numpy as np
class Strips:
    name='Points'; when=None
    def read(s,r,f,ctx): f['Points']=[r.array('ushort',n) for n in f['Strip Lengths']] if f['Has Points'] else []
    def write(s,w,f,ctx):
        for p in f['Points']: w.array('ushort',p)
    def make_default(s,f): f['Points']=[]
TYPES['NiTriStripsData']=NiGeometryData+[F('Num Triangles','ushort'),F('Num Strips','ushort'),A('Strip Lengths','ushort','Num Strips'),F('Has Points','bool',1),Strips()]
TYPES['NiSpecularProperty']=schema.NiShadeFlags
def tris(F):
    if 'Triangles' in F: return np.array(F['Triangles'],np.int64).reshape(-1,3)
    out=[]
    for s in F['Points']:
        for i in range(len(s)-2):
            a,b,c=s[i:i+3]
            if a==b or b==c or a==c: continue
            out.append((a,b,c) if i%2==0 else (b,a,c))
    return np.array(out,np.int64).reshape(-1,3)
def weld(v,q=0.01):
    _,inv=np.unique(np.round(np.asarray(v,float)/q).astype(np.int64),axis=0,return_inverse=True); return inv.ravel()
def comps(v,t,q=0.01):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    inv=weld(v,q); t=inv[t]; n=inv.max()+1; e=np.concatenate([t[:,[0,1]],t[:,[1,2]]])
    k,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)),directed=False)
    return k,l[inv]
def load(p): return nif.read(open(p,'rb').read())
