"""MakeHuman(CC0) 재료로 180cm 남성 모형 파일 man.npz 를 만든다. 다시 만들 때만 쓴다: MakeHuman 소스(CC0 data 폴더)를 m/ 에 풀고 bpy 로 실행. 좌표: 15 단위 = 180cm, 앞 = -y, 위 = +z, 발바닥 = 0"""
import json,numpy as np,bpy,bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from man_shape import V as V0,F,D
V=np.array(V0); body=sorted({i for q in F["body"] for i in q})
K=15/np.ptp(V[body][:,1]); V[:,1]-=V[body][:,1].min(); V=np.stack([V[:,0],-V[:,2],V[:,1]],1)*K
sk=json.load(open(D+"rigs/default.mhskel")); J={k:V[i].mean(0) for k,i in sk["joints"].items()}; B=sk["bones"]
head=lambda b:J[B[b]["head"]]
SEG=["pelvis","sp5","sp4","sp3","sp2","sp1","nk1","nk2","nk3","head"]
for s in "LR": SEG+=[x+s for x in ("cla","sho","up","lo","ha","th","sh","ft")]+[f"f{a}{b}{s}" for a in range(1,6) for b in (1,2,3)]
HEAD=dict(pelvis="root",sp5="spine05",sp4="spine04",sp3="spine03",sp2="spine02",sp1="spine01",nk1="neck01",nk2="neck02",nk3="neck03",head="head")
for s in "LR":
    HEAD|={"cla"+s:"clavicle."+s,"sho"+s:"shoulder01."+s,"up"+s:"upperarm01."+s,"lo"+s:"lowerarm01."+s,"ha"+s:"wrist."+s,"th"+s:"upperleg01."+s,"sh"+s:"lowerleg01."+s,"ft"+s:"foot."+s}
    HEAD|={f"f{a}{b}{s}":f"finger{a}-{b}.{s}" for a in range(1,6) for b in (1,2,3)}
inv={v:k for k,v in HEAD.items()}
def seg(b):
    while b not in inv:
        if b.startswith("pelvis"): return "pelvis"
        if b.startswith("breast"): return "sp1"
        b=B[b]["parent"]
    return inv[b]
W=np.zeros((len(V),len(SEG)))
for b,l in json.load(open(D+"rigs/default_weights.mhw"))["weights"].items():
    for i,w in l: W[i,SEG.index(seg(b))]+=w
W/=W.sum(1)[:,None]
C=np.array([head(HEAD[s]) for s in SEG])
def sub(faces,n=0):
    ix=sorted({i for q in faces for i in q}); m={a:b for b,a in enumerate(ix)}
    return np.array(ix),[[m[i] for i in q] for q in faces]
def normals(v,f):
    n=np.zeros_like(v)
    for q in f:
        a=np.cross(v[q[2]]-v[q[0]],v[q[-1]]-v[q[1]])
        for i in q: n[i]+=a
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
def refine(v,f,w):
    """면을 4 개로 나눈다 (선형)."""
    v,w=list(v),list(w); E={}
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: E[k]=len(v); v.append((v[a]+v[b])/2); w.append((w[a]+w[b])/2)
        return E[k]
    o=[]
    for q in f:
        c=len(v); v.append(np.mean([v[i] for i in q],0)); w.append(np.mean([w[i] for i in q],0)); m=[mid(q[i],q[(i+1)%len(q)]) for i in range(len(q))]
        o+=[[q[i],m[i],c,m[i-1]] for i in range(len(q))]
    return np.array(v),o,np.array(w)
def smooth(v,f,n,k=.5,fix=None):
    a,b=np.array([(q[i],q[(i+1)%len(q)]) for q in f for i in range(len(q))]).T; a,b=np.r_[a,b],np.r_[b,a]
    d=np.bincount(a,minlength=len(v))[:,None]
    for _ in range(n):
        s=np.stack([np.bincount(a,v[b,j],len(v)) for j in range(3)],1)/d; u=v+(s-v)*k
        if fix is not None: u[fix]=v[fix]
        v=u
    return v
def border(f):
    from collections import Counter
    c=Counter(tuple(sorted((q[i],q[(i+1)%len(q)]))) for q in f for i in range(len(q))); return sorted({i for e,n in c.items() if n==1 for i in e})
arm=lambda p,s:(lambda a,b:((p-a)@(b-a))/((b-a)@(b-a)))(head("upperarm01."+s),head("lowerarm01."+s))
zc=lambda b:head(b)[2]
kneez,hipz=zc("lowerleg01.L"),zc("upperleg01.L"); print("hip",hipz,"knee",kneez,"ankle",zc("foot.L"),"shoulder",zc("upperarm01.L"),"neck",zc("neck01"))
HEM,WAIST,LEG,SLEEVE=hipz+.02,hipz+.75,kneez+.85,.62
ARM=[i for i,x in enumerate(SEG) if x[:2] in ("up","lo","ha") or x[:3]=="sho" or (x[0]=="f" and x[1].isdigit())]
isarm=lambda w:w[ARM].sum()
out={}
ti,tf=sub(F["helper-tights"]); tv,tw=V[ti],W[ti]; tv,tf,tw=refine(tv,tf,tw); tv=smooth(tv,tf,1); N=normals(tv,tf)
neck=C[SEG.index("nk1")]
def collar(p): return (p[2]-neck[2])-.55*(p[1]-neck[1])      # 앞이 더 낮은 목선
def inshirt(p,w): 
    s="L" if p[0]>0 else "R"
    if isarm(w)>.55 and abs(p[0])>1.5: return arm(p,s)<SLEEVE
    return p[2]>HEM and collar(p)<.10
def inshort(p,w): return LEG<p[2]<WAIST and isarm(w)<.3
def cloth(test,off,name,n):
    keep=[q for q in tf if test(np.mean(tv[q],0),np.mean(tw[q],0))]
    ix,f=sub(keep); v=tv[ix]+N[ix]*np.array([off(p) for p in tv[ix]])[:,None]; w=tw[ix]; b=border(f)
    for i in b:                                          # 단을 반듯하게
        p=v[i]; s="L" if p[0]>0 else "R"
        if name=="shirt":
            if isarm(w[i])>.4 and abs(p[0])>1.5: a,c=head("upperarm01."+s),head("lowerarm01."+s); p+=(SLEEVE-arm(p,s))*(c-a)
            elif p[2]<HEM+.6: p[2]=HEM
            else: p[2]+=.10-collar(p)
        else: p[2]=WAIST if p[2]>hipz else LEG
    v=smooth(v,f,n,.5,b); out[name]=(v,f,w); print(name,len(v))
g=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
cloth(inshirt,lambda p:(.05+.09*g(p[2],neck[2]-2.4,HEM+.4)) if abs(p[0])<1.75 else .06+.09*g(arm(p,"L" if p[0]>0 else "R"),.2,.6),"shirt",3)
cloth(inshort,lambda p:.11+.22*g(p[2],hipz,LEG),"shorts",5)
# 몸: 옷과 신발에 가려지는 면은 뺀다
ank=.85
def hidden(p,w):
    s="L" if p[0]>0 else "R"
    if p[2]<ank: return True
    if isarm(w)>.55 and abs(p[0])>1.5: return arm(p,s)<SLEEVE-.18
    return p[2]>LEG+.35 and collar(p)<-.25 and isarm(w)<.5 or (LEG+.35<p[2]<WAIST and isarm(w)<.3)
bi,bf=sub([q for q in F["body"] if not hidden(np.mean(V[q],0),np.mean(W[q],0))]); out["skin"]=(V[bi],bf,W[bi]); print("skin",len(bi))
# 피부색: 입술, 볼, 수염 자리
def delta(n):
    d=np.zeros(len(V))
    for l in open(D+"targets/"+n+".target"):
        if l[0]!="#" and l.strip(): i,x,y,z=l.split(); d[int(i)]=np.linalg.norm([float(x),float(y),float(z)])
    return d/d.max()
import glob,os; print([os.path.basename(x) for x in glob.glob(D+"targets/mouth/*lip*volume*")])
lip=np.maximum(delta("mouth/mouth-upperlip-volume-incr"),delta("mouth/mouth-lowerlip-volume-incr"))[bi]; lip=np.clip((lip-.25)/.35,0,1)
mouth,eyeL=V[sorted({i for q in F["joint-mouth"] for i in q})].mean(0),V[sorted({i for q in F["helper-l-eye"] for i in q})]
p=V[bi]; hd=W[bi][:,SEG.index("head")]>.4
beard=np.clip((mouth[2]+.32-p[:,2])/.35,0,1)*np.clip((.35-p[:,1]+neck[1]-.3)/.5,0,1)*hd
cheek=np.exp(-(((np.abs(p[:,0])-.42)/.22)**2+((p[:,2]-mouth[2]-.42)/.22)**2))*hd
base,lipc,bc,cc=map(np.array,((.52,.30,.205),(.42,.17,.13),(.34,.235,.19),(.56,.27,.19)))
col=base+(bc-base)*(beard*.38)[:,None]; col+=(cc-col)*(cheek*.4)[:,None]; col+=(lipc-col)*(lip*.75)[:,None]
# 눈
ec=(eyeL.max(0)+eyeL.min(0))/2; er=float((eyeL.max(0)-eyeL.min(0))[[0,2]].mean()/2); print("eye",ec,er,(eyeL.max(0)-eyeL.min(0)))
# 머리카락
bvh=BVHTree.FromPolygons([tuple(x) for x in V[bi]],bf)
eyez=ec[2]; top=V[body][:,2].max(); hy=C[SEG.index("head")][1]; front=V[bi][hd][:,1].min(); back=V[bi][hd][:,1].max(); print("head y",front,back,"eyez",eyez,"top",top)
u=lambda y:(y-front)/(back-front)                        # 0 코끝, 1 뒤통수
line=lambda y,x:np.interp(u(y),[0,.18,.30,.40,.47,.52,.58,.72,.86,1],[eyez+.74,eyez+.74,eyez+.62,eyez+.44,eyez+.08,eyez+.05,eyez+.30,eyez-.05,eyez-.55,eyez-.62])-.05*max(0,1-abs(x)/.4)
rng=np.random.default_rng(3); hf=[q for q in bf if W[bi][q].mean(0)[SEG.index("head")]+W[bi][q].mean(0)[SEG.index("nk3")]>.5]
P=V[bi]; T=np.array([(q[0],q[i],q[i+1]) for q in hf for i in range(1,len(q)-1)]); A=np.linalg.norm(np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]),axis=1)
def roots(n):
    t=T[rng.choice(len(T),n,p=A/A.sum())]; r=rng.random((n,2)); r[r.sum(1)>1]=1-r[r.sum(1)>1]
    return P[t[:,0]]+(P[t[:,1]]-P[t[:,0]])*r[:,:1]+(P[t[:,2]]-P[t[:,0]])*r[:,1:]
ear=lambda p:abs(p[0])>.80 and p[2]<eyez+.22 and .42<u(p[1])<.68
hair=[]
for p in roots(60000):
    up=p[2]-line(p[1],p[0])
    if up<0 or ear(p) or rng.random()>.35+up*2.5: continue
    _,n,_,_=bvh.find_nearest(Vector(p)); n=np.array(n); 
    if n@(p-np.array([0,hy,eyez+.3]))<0: n=-n
    t=np.clip((p[2]-eyez-.55)/.45,0,1)                   # 1 윗머리, 0 옆과 뒤
    d=t*np.array([.55,.55-.9*(u(p[1])<.45),.25])+(1-t)*np.array([0,.45,-1.0])+rng.normal(0,.16,3)
    d-=n*(d@n); d/=np.linalg.norm(d); L=(.12+.34*t)*rng.uniform(.75,1.2)*min(1,.35+up*3)
    lift=.10+.75*t*(1.1-u(p[1]))
    pts=[p]; q=p.copy(); 
    for k in range(3): q=q+L/3*(d*(.55+.25*k)+n*lift*(1-.38*k)+np.array([0,0,-.05*k])); pts.append(q.copy())
    hair.append(pts)
hair=np.array(hair); print("hair",hair.shape)
brow=[]
for s in (-1,1):
    for _ in range(210):
        a=rng.random(); x=.105+.335*a; z=eyez+.195+.045*np.sin(min(a,.68)/.68*np.pi/2)-.055*max(0,a-.68)/.32; z+=rng.normal(0,.42)*.052*(1-.75*a)
        h=bvh.ray_cast(Vector((s*x,front-1,z)),Vector((0,1,0)))
        if h[0] is None: continue
        p,n=np.array(h[0]),np.array(h[1]); n=n if n[1]<0 else -n
        d=np.array([s*1.0,.0,.55*(1-a)-.25*a+rng.normal(0,.12)]); d-=n*(d@n); d/=np.linalg.norm(d); L=rng.uniform(.05,.085)
        brow.append([p,p+L*.35*d+n*.014,p+L*.7*d+n*.016,p+L*d+n*.006])
brow=np.array(brow)
# 운동화: 발을 부풀려 발가락을 메우고 바닥을 평평하게
def shoe():
    q=[f for f in F["body"] if np.mean(V[f],0)[2]<ank+.12 and np.mean(V[f],0)[0]>0]; ix,f=sub(q); v=V[ix]; n=normals(v,f)
    v=v+n*.07; me=bpy.data.meshes.new("s"); bm=bmesh.new(); vs=[bm.verts.new(x) for x in v]
    for a in f: bm.faces.new([vs[i] for i in a])
    bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]); bm.to_mesh(me)
    o=bpy.data.objects.new("s",me); bpy.context.scene.collection.objects.link(o)
    for t,k in (("REMESH",dict(mode="VOXEL",voxel_size=.055)),):
        m=o.modifiers.new("m",t); [setattr(m,a,b) for a,b in k.items()]
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=np.array([x.co for x in e.vertices]); f=[list(x.vertices) for x in e.polygons]
    front=v[:,1]<np.quantile(v[:,1],.45)
    v=smooth(v,f,60,.5); v+=normals(v,f)*.07
    v[:,2]=np.maximum(v[:,2],.0); lo=v[:,2]<.24; n=normals(v,f); n[:,2]=0; v[lo]+=n[lo]*.05; return v,f,lo
bpy.ops.wm.read_factory_settings(use_empty=True)
sv,sf,_=shoe(); DROP=.10                                   # 밑창 두께
sv[:,2]-=np.where(sv[:,2]<.2,DROP,DROP*np.clip((.5-sv[:,2])/.3,0,1)); print("shoe",len(sv),sv.min(0),sv.max(0))
so=[ [ [*x] for x in F["body"]] ]
# 등뼈 자리: 옷 위 등 가운데
sb=BVHTree.FromPolygons([tuple(x) for x in out["shirt"][0]],out["shirt"][1]); sp=[]
for z in np.linspace(HEM+.35,neck[2]-.15,17):
    h=sb.ray_cast(Vector((0,6,z)),Vector((0,-1,0))); sp.append(np.array(h[0]) if h[0] else sp[-1])
sp=np.array(sp)+(0,.06,0); i,_,_,_=0,0,0,0; sx=out["shirt"]; spw=np.array([sx[2][np.argmin(((sx[0]-x)**2).sum(1))] for x in sp])
def pack(w):
    i=np.argsort(-w,1)[:,:4]; x=np.take_along_axis(w,i,1); return i.astype(np.uint8),(x/x.sum(1)[:,None]).astype(np.float16)
R=dict(seg=np.array(SEG),joint=C.astype(np.float32),skin_col=col.astype(np.float16),eye=np.array([*ec,er],np.float32),hair=hair.astype(np.float16),brow=brow.astype(np.float16),shoe=sv.astype(np.float16),shoe_f=np.array(sf,np.uint16),spine=sp.astype(np.float32))
R["spine_i"],R["spine_w"]=pack(spw)
for k,(v,f,w) in out.items():
    R[k]=v.astype(np.float32); R[k+"_f"]=np.array([q if len(q)==4 else [*q,q[-1]] for q in f],np.uint16); R[k+"_i"],R[k+"_w"]=pack(w)
np.savez_compressed("man.npz",**R); print(os.path.getsize("man.npz")//1024,"KB")
