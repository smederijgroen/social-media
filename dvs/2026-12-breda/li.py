from base import *
W,H=1080,1350
PX,PY,PW,PH=60,372,960,900
def L2(a,b,c=None):
    r=[T(a,F('s',76),INK,60,150),T(b,F('i',76),INK,60,232)]
    return r+([T(c,F('b',24),(146,110,54),60,96,track=6)] if c else [])
S1=L2('Een hoge gang afsluiten,','zonder het licht te verliezen?','DE VRAAG')
S2=L2('Eén stalen deur van','3,40 meter, met zijlicht.','DE OPLOSSING')
S3=L2('Een taatsscharnier,','onder en boven in de deur.','ZO DRAAIT HIJ')
S4=L2('Helder gelaagd glas','houdt de gang licht.','HET GLAS')
S5=L2('Staal in RAL 9016,','rustig tegen een witte wand.','DE KLEUR')
URL=T('deurenvanstaal.com',F('m',24),(120,112,102),1020,1296,'ra');NM=T('Stalen taatsdeur, Breda',F('m',24),(120,112,102),60,1296)
LG=logo('zwart',430)
E1=T('Ook een hoge doorgang?',F('s',76),INK,540,840,'ma');E2=T('Stuur ons een foto en de maten.',F('i',64),INK,540,930,'ma');E3=T('DEURENVANSTAAL.COM',F('b',28),INK,540,1060,'ma',track=8)
DM=T('3,40 m',F('s',50),INK,206,790,'ra');BO=T('Boven',F('i',46),INK,60,372);ON=T('Onder',F('i',46),INK,60,1180)
R1=T('RAL 9016',F('b',26),INK,60,808);R2=T('Verkeerswit',F('m',22),(120,112,102),60,844)
def base(): return np.full((H,W,3),PAPER,np.uint8)
def photo(f,k,cx,cy,dh,al=1,w=PW):
    x=PX+PW-w;im=door(k,w,PH,cx,cy,dh);r=f[PY:PY+PH,x:x+w]
    r[:]=im if al>=1 else cv2.addWeighted(r,1-al,im,al,0)
def bar(f,t):
    cv2.rectangle(f,(60,60),(1019,63),(226,220,210),-1);cv2.rectangle(f,(60,60),(60+int(959*min(t/19.8,1)),63),GOLD,-1);URL.draw(f);NM.draw(f)
C=[0,4.2,9.4,13.0,16.4,21.0]
def f(t):
    f=base()
    bar(f,t)
    if t<C[1]:
        photo(f,'1940',400,450,lerp(1060,1110,t/C[1]))
        for x in S1:x.draw(f,np.clip((C[1]-t)/.2,0,1))
    elif t<C[2]:
        u=t-C[1];w=770;x0=PX+PW-w;cx,cy,dh=360,440,lerp(824,836,ease((u-2)/3.2));a=ease((u-2.0)/.8)
        if a>0: photo(f,'1938',cx,cy,dh,a,w)
        la=1-ease((u-2.9)/.6)
        if la>0:
            o=f.copy()
            for i,l in enumerate(LN): poly(o,pt('1938',l,cx+x0,cy+PY,dh),ease((u-.1-i*.08)/.8),GOLD if a>.4 else (60,54,48),4)
            f=cv2.addWeighted(f,1-la,o,la,0)
        y0,y1=PY+cy-dh/2,PY+cy+dh/2;p=ease((u-.9)/1.0);X=228
        poly(f,[(X,y1),(X,y0)],p,GOLD,4)
        if p>0: poly(f,[(X-16,y1),(X+16,y1)],1,GOLD,4)
        if p>=1: poly(f,[(X-16,y0),(X+16,y0)],1,GOLD,4)
        DM.draw(f,out((u-1.5)/.5));bar(f,t);txts(f,S2,t,C[1],C[2])
    elif t<C[3]:
        u=t-C[2];w=770;x0=PX+PW-w;cx,cy,dh=352,446,838
        photo(f,'1942',cx,cy,dh,1,w)
        for i,p in enumerate([(966,408),(1002,2246)]):
            q=pt('1942',[p],cx,cy,dh)[0]+(x0,PY);v=u-.5-i*.5;r=out(v/.5)
            if r>0:
                cv2.circle(f,tuple(np.int32(q*16)),int((30+30*(1-r))*16),GOLD,5,cv2.LINE_AA,4)
                poly(f,[(q[0]-30,q[1]),(200,q[1])],ease((v-.2)/.5),GOLD,4)
                (BO,ON)[i].draw(f,out((v-.5)/.4))
        txts(f,S3,t,C[2],C[3])
    elif t<C[4]:
        k=(t-C[3])/(C[4]-C[3]);photo(f,'1939',365,lerp(730,520,ease(k)),1500);txts(f,S4,t,C[3],C[4])
    else:
        k=(t-C[4])/(C[5]-C[4]);photo(f,'1944',395,445,lerp(828,850,k),1,770)
        p=out((t-C[4]-.4)/.5)
        if p>0:
            g=f.copy();cv2.rectangle(g,(60,640),(210,790),(246,246,246),-1);cv2.rectangle(g,(60,640),(210,790),(205,198,188),2)
            f=cv2.addWeighted(f,1-p,g,p,0);R1.draw(f,p);R2.draw(f,p)
        txts(f,S5,t,C[4],C[5])
    return f
E0=19.8
D,A=audio(0,2,E0)
run('linkedin',W,H,round(D*30)/30,End(f,E0,W,H),A)
