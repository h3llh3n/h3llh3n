import re,json,numpy as np
D="m/makehuman-master/makehuman/data/"
def load():
    v,g,f,cur=[],{},{},None
    for l in open(D+"3dobjs/base.obj"):
        if l.startswith("v "): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith("g "): cur=l.split()[1]; f.setdefault(cur,[])
        elif l.startswith("f "): f[cur].append([int(x.split("/")[0])-1 for x in l.split()[1:]])
    return np.array(v),f
V,F=load()
def tgt(name,w):
    for l in open(D+"targets/"+name+".target"):
        if l[0]!="#" and l.strip():
            i,x,y,z=l.split(); V[int(i)]+=w*np.array([float(x),float(y),float(z)])
def both(name,w):
    for s in "lr": tgt(name.replace("*",s),w)
# 남성, 젊은 성인, 근육 0.8, 체지방 적음
tgt("macrodetails/caucasian-male-young",.6); tgt("macrodetails/asian-male-young",.4)
MU={"averagemuscle":.3,"maxmuscle":.7}; WE={"averageweight":.8,"minweight":.2}
for m,a in MU.items():
    for w,b in WE.items():
        tgt(f"macrodetails/universal-male-young-{m}-{w}",a*b)
        tgt(f"macrodetails/proportions/male-young-{m}-{w}-idealproportions",.75*a*b)
        tgt(f"macrodetails/height/male-young-{m}-{w}-maxheight",.12*a*b)
for n,w in {"torso/torso-vshape-incr":.45,"torso/torso-muscle-pectoral-incr":.25,"torso/torso-muscle-dorsi-incr":.3,"stomach/stomach-tone-incr":.5,
  "head/head-fat-decr":.55,"head/head-square":.22,"head/head-rectangular":.05,"head/head-age-incr":.12,
  "chin/chin-prominent-incr":.35,"chin/chin-width-incr":.3,"chin/chin-bones-incr":.45,"chin/chin-height-incr":.12,
  "nose/nose-greek-incr":.25,"nose/nose-width2-decr":.25,"nose/nose-scale-vert-incr":.1}.items(): tgt(n,w)
both("cheek/*-cheek-bones-incr",.5); both("cheek/*-cheek-volume-decr",.32)
both("eyes/*-eye-scale-incr",.35); both("eyes/*-eye-height2-incr",.45); both("eyes/*-eye-bag-decr",.6)
body=sorted({i for q in F["body"] for i in q})
h=np.ptp(V[body][:,1]); print("height dm",h)
if __name__=="__main__":
    np.savez("shape.npz",V=V)
    json.dump({k:v for k,v in F.items() if not k.startswith("joint")},open("faces.json","w"))
    w=json.load(open(D+"rigs/default_weights.mhw")); print(w.keys())
    seen=set(i for b in w["weights"].values() for i,_ in b); print("weighted",len(seen),"of",len(V))
    for k in ("body","helper-tights","helper-skirt","helper-hair","helper-l-eye","helper-l-eyelashes-1","helper-genital"):
        ix=sorted({i for q in F[k] for i in q}); print(k,len(F[k]),"faces verts",ix[0],ix[-1],"in w",sum(i in seen for i in ix),"/",len(ix),"box",V[ix].min(0).round(2),V[ix].max(0).round(2))
    s=json.load(open(D+"rigs/default.mhskel")); J={k:V[i].mean(0) for k,i in s["joints"].items()}
    for b in "root spine05 spine03 spine01 neck01 head clavicle.L shoulder01.L upperarm01.L lowerarm01.L wrist.L upperleg01.L lowerleg01.L foot.L finger2-1.L eye.L".split():
        x=s["bones"][b]; print(b,x["parent"],J[x["head"]].round(2),J[x["tail"]].round(2))
