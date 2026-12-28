import json,os,numpy as np
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
G=ROOT+'/node_modules/'
def rings(p,obj,keep):
    t=json.load(open(p));s=t['transform']['scale'];tr=t['transform']['translate']
    arcs=[np.cumsum(np.array(a),0)*s+tr for a in t['arcs']];out=[]
    for g in t['objects'][obj]['geometries']:
        if not keep(g) or not g.get('arcs'):continue
        for q in ([g['arcs']] if g['type']=='Polygon' else g['arcs']):
            for r in q: out.append(np.vstack([arcs[i] if i>=0 else arcs[~i][::-1] for i in r]))
    return out
def proj(lat,lon):
    la,lo=np.radians(lat),np.radians(lon);p1,p2,p0,l0=np.radians([29.5,45.5,37.5,-96])
    n=(np.sin(p1)+np.sin(p2))/2;c=np.cos(p1)**2+2*n*np.sin(p1);r=np.sqrt(c-2*n*np.sin(la))/n;r0=np.sqrt(c-2*n*np.sin(p0))/n
    th=n*(lo-l0);return 3958.8*r*np.sin(th),-3958.8*(r0-r*np.cos(th))
def dp(P,e):
    if len(P)<3:return P
    keep=np.zeros(len(P),bool);keep[[0,-1]]=1;st=[(0,len(P)-1)]
    while st:
        i,j=st.pop()
        if j-i<2:continue
        a,b=P[i],P[j];v=b-a;L=np.hypot(*v);Q=P[i+1:j]-a
        d=np.hypot(*Q.T) if L<1e-9 else abs(v[0]*Q[:,1]-v[1]*Q[:,0])/L
        k=d.argmax()
        if d[k]>e:k+=i+1;keep[k]=1;st+=[(i,k),(k,j)]
    return P[keep]
def path(R,e,mn):
    o=''
    for r in R:
        P=np.column_stack(proj(r[:,1],r[:,0]))
        if P[:,0].max()<-1600 or P[:,0].min()>1600 or P[:,1].min()>1250 or P[:,1].max()<-1000 or np.ptp(P,0).max()<mn:continue
        P=dp(P,e).round().astype(int);
        if len(P)<4:continue
        o+='M'+'L'.join(f'{x} {y}' for x,y in P[:-1])+'Z'
    return o
S=path(rings(G+'us-atlas/states-10m.json','states',lambda g:g['id'] not in('02','15','60','66','69','72','78')),2,8)
O=path(rings(G+'world-atlas/countries-50m.json','countries',lambda g:g.get('id') in('124','484','044','320','084','340','388','332')),3,10)
C=path(rings(G+'world-atlas/countries-50m.json','countries',lambda g:g.get('id')=='192'),2,8)
open(ROOT+'/map.json','w').write('[\n'+',\n'.join(json.dumps(dict(name=n,d=d)) for n,d in(('other',O),('states',S),('cuba',C)))+'\n]\n');print(len(S),len(O),len(C))
