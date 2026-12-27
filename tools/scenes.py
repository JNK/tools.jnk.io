# Draws the wide scenes: python3 tools/scenes.py img <tools folder of the Dibby repository>
import sys, math, random
sys.dont_write_bytecode=True
sys.path.insert(0,sys.argv[2])
import worlds as w
def draw(name, theme, W=1200, H=560, up=740):
    d=w.WORLDS[name]; c=d[theme]; seed=d["seed"]; a=w.Art(W,H+up); a.path(f"M0 0H{W}V{H+up}H0Z", c["sky"]); a.out.append(f'<g transform="translate(0 {up})">')
    a.path(w.blob(W*.80,H*.02,330,230,.1,seed),c["splash"][0]); a.path(w.blob(W*.10,H*.42,280,130,.1,seed+3),c["splash"][1])
    if theme=="dark":
        r=random.Random(seed)
        for _ in range(110):
            x,y,k=r.uniform(8,W-8),r.uniform(8-up,H*.5),r.uniform(.8,1.7)
            if 190<x<1010 and y<-90: continue # behind the text
            a.path(w.blob(x,y,k,k,.05,1,8),"#FFF4DC",' fill-opacity="0.75"')
    P={"moon":[(850,118,66)],"mars":[(870,100,30),(330,120,14),(385,176,9)]}[name]
    for i,((k,_,_,_,col),(x,y,r)) in enumerate(zip(d["bodies"],P)): w.body(a,k,x,y,r,col,seed+20+i)
    for i in range(2):
        y=H*(.52,.62)[i]; r=random.Random(seed+40+i)
        q=[(-60,H+20)]+[(W*(k/9-.06+r.uniform(-.02,.02)),y+(32 if (k+i)%2 else -30)+r.uniform(-9,9)) for k in range(11)]+[(W+90,H+20)]
        a.path(w.rounded(q,26),c["far"][i])
    w.landmark(a,d,600,H*.78,205,330,seed+50,False)
    g=c["ground"]
    for i,y in enumerate((.72,.79,.865,.94)):
        Y=H*y; a.path(w.below([(x,Y+9*math.sin(x/84+i*1.7+seed)) for x in range(-40,W+81,40)],H+20),g[i])
        if i<3:
            if name=="moon":
                for x,k in (((.10,19),(.36,15),(.68,22),(.9,13)),((.22,25),(.47,14),(.80,24)),((.06,18),(.38,29),(.62,16),(.94,26)))[i]: w.crater(a,W*x,Y+19,k,g[i+1],g[i-1] if i else "#FFFFFF")
            else:
                for k in range(4):
                    x=W*(.04+.26*k+.07*i); a.line(w.smooth([(x,Y+20),(x+34,Y+16),(x+70,Y+20),(x+104,Y+18)],False),g[i+1],4)
    a.out.append("</g>"); return a.svg()
for n in ("moon","mars"):
    for t in ("light","dark"): open(f"{sys.argv[1]}/{n}-{t}.svg","w").write(draw(n,t).replace('<svg ','<svg preserveAspectRatio="xMidYMax slice" ',1))
