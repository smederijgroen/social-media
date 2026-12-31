from base import *
W,H=1080,1920;V=vid();O=.25
GR=ramp(W,H,[(0,.85),(260,1),(1020,1),(1330,.68),(1600,.42),(1920,.28)])
GT=ramp(W,H,[(0,.8),(300,.92),(1050,.92),(1400,.60),(1920,.3)])
GT=cv2.multiply(GT,np.repeat(np.repeat(np.interp(np.arange(W),[0,520,800],[150,235,255]).astype(np.uint8)[None,:,None],H,0),3,2),scale=1/255.)
X=84
lab=lambda s,y:T(s,F('b',30),(240,214,170),X,y,track=7,shadow=8)
def head(a,b,l=None,y=1300,s=112):
    L=[lab(l,y-74)] if l else []
    return L+[T(a,F('s',s),WHITE,X,y,shadow=16),T(b,F('i',s),WHITE,X,y+s*1.02,shadow=16)]
h1=head('Van de vloer','tot bijna het plafond.')
h2=head('Aan het eind van','een lange gang.','BREDA')
h3=head('Stalen taatsdeur','met zijlicht.','OP MAAT GEMAAKT')
h4=head('Wit.','RAL 9016.','KLEUR')
h5=head('Helder glas,','het licht loopt door.','GELAAGD GLAS')
h6=head('Ook zo’n hoge','doorgang?')
num=[None]*341
def number(v):
    if num[v] is None: num[v]=T(f'{v//100},{v%100:02d} m',F('s',150),WHITE,X+66,0,shadow=14)
    return num[v]
# wit staal voor de kleurkaart
def card(f,t):
    p=out((t-0)/.55)
    if p<=0:return
    w,h=250,330;x=int(W-84-w);y=int(330-(1-p)*60)
    r=f[y:y+h,x:x+w].astype(np.float32);c=np.full((h,w,3),(246,246,246),np.float32);c[250:]=(34,31,28)
    f[y:y+h,x:x+w]=(r*(1-p)+c*p).astype(np.uint8)
    T('RAL 9016',F('b',30),WHITE,x+22,y+262).draw(f,p);T('Verkeerswit',F('m',21),(205,198,188),x+22,y+299).draw(f,p)
C=[0,3.0,6.95,9.2,11.65,13.45,15.72,18.4]
D=21.9
def f(t):
    if t<C[1]:
        k=t/C[1];ts=.15+5.0*(k**.95);y=float(np.interp(ts,[0,3,4.4,5.2],[.27,.2,.04,0]))
        im=vcrop(V,ts,.365,y,.62,W,H);im=mul(im,GT)
        p=ease((t-.1)/2.35);y0,y1=1190,330;yy=lerp(y0,y1,p)
        cv2.line(im,(X+20,y0),(X+20,y1),(225,218,206),2,cv2.LINE_AA)
        for i in range(18):
            yy2=int(lerp(y0,y1,i/17));cv2.line(im,(X+20,yy2),(X+(44 if i%5==0 else 34),yy2),(225,218,206),2)
        cv2.line(im,(X+20,y0),(X+20,int(yy)),(214,174,108),12,cv2.LINE_AA);cv2.line(im,(X,int(yy)),(X+56,int(yy)),(214,174,108),9,cv2.LINE_AA)
        n=number(int(round(340*p)));n.draw(im,1,yy-95)
        for i,x in enumerate(h1): x.draw(im,min(1,.0+out((t+.35-i*.12)/.4)))
        return im
    if t<C[3]:
        a=t<C[2];cx,cy,dh=455,955,lerp(1545,1690,ease((t-C[1])/(C[3]-C[1])))
        im=door('1938' if a else '1940',W,H,cx,cy,dh);im=mul(im,GR)
        q=(t-6.1)/.85
        if q>0:
            for i,l in enumerate(LN if a else []): poly(im,pt('1938',l,cx,cy,dh),ease(q*1.5-i*.05),GOLD,5)
            if not a:
                g=ease((t-7.75)/.6);poly(im,pt('1938',[(534,288),(700,297),(698,2196),(540,2204),(534,288)],cx,cy,dh),g,GOLD,7)
        if t<6.35: txts(im,h2,t,C[1]+.05,6.3)
        txts(im,h3,t,6.4,C[3]);return im
    if t<C[4]:
        k=(t-C[3])/(C[4]-C[3]);im=door('1944',W,H,520,880,lerp(1500,1580,k));im=mul(im,GR);card(im,t-9.55);txts(im,h4,t,C[3]+.05,C[4]+.3);return im
    if t<C[5]:
        k=ease((t-C[4])/(C[5]-C[4]));im=door('1939',W,H,lerp(560,520,k),lerp(1010,1090,k),lerp(2150,2060,k));im=mul(im,GR);txts(im,h5,t,C[4]+.05,C[6]);return im
    if t<C[6]:
        k=(t-C[5])/(C[6]-C[5]);im=door('1942',W,H,lerp(560,540,k),930,lerp(1600,1740,ease(k)));im=mul(im,GR)
        for x in h5:x.draw(im,np.clip((C[6]-t)/.2,0,1))
        return im
    if 1:
        k=(t-C[6])/(C[7]-C[6]);im=vcrop(V,lerp(6.0,8.6,k),.03,.0,.95,W,H);im=mul(im,GR);txts(im,h6,t,C[6]+.02,C[7]+.3);return im
E0=17.45
D,A=audio(0,-3,E0,'voice.mp3')
run('instagram',W,H,round(D*30)/30,End(f,E0,W,H),A)
