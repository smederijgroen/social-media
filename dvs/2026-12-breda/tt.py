from base import *
W,H=1080,1920;V=vid();B=60/125.7;D=32*B
GR=ramp(W,H,[(0,.62),(420,.8),(700,1),(1300,1),(1550,.8),(1920,.5)])
def L(s,y,sz=104,col=WHITE,f='x'): return T(s,F(f,sz),col,72,y,shadow=14)
q=[L('Hoe hoog is',300),L('deze deur?',418)]
g=[L('2,30 m?',300,150),L('2,60 m?',300,150),L('3,00 m?',300,150),L('Hoger.',300,150)]
w1=[L('Dicht.',300,150)];w2=[L('Open.',300,150)]
k1=[L('Taatsdeur',300),L('met zijlicht',418)]
c1=[L('Wit staal',300),L('RAL 9016',418)];c2=[L('Helder',300),L('gelaagd glas',418)]
z=[L('Open of dicht?',300),L('Zeg het hieronder',428,58,WHITE,'b')]
br=L('Geplaatst in Breda',1370,46,WHITE,'b')
LG=logo('wit',150)
num={}
def number(v):
    if v not in num: num[v]=T(f'{v//100},{v%100:02d} m',F('x',200),WHITE,72,250,shadow=16)
    return num[v]
def pop(im,X,t,a):
    for i,x in enumerate(X): x.draw(im,min(1,.25+out((t-a-i*.05)/.18)),(1-out((t-a-i*.05)/.25))*22)
def f(t):
    b=t/B;p=b%1;kick=(1-out(p*1.6))*.035
    if b<4:
        im=mul(door('1944',W,H,540,1010,lerp(1415,1470,b/4)),GR);[x.draw(im) for x in q];return im
    if b<8:
        i=int(b-4);dh=[1490,1570,1660,1760][i]*(1+kick);im=mul(door('1944',W,H,540,1010,dh),GR);pop(im,[g[i]],t,(4+i)*B);return im
    if b<16:
        k=(b-8)/8;m=ease(min(k/.82,1));ts=lerp(.1,5.25,m);y=float(np.interp(ts,[0,3,4.4,5.2],[.27,.2,.04,0]))
        z_=1+.05*(1-out((k-.82)/.12)) if k>.82 else 1
        im=mul(vcrop(V,ts,.365,y,.62/z_,W,H),GR);n=number(int(round(340*m)));n.draw(im)
        cv2.rectangle(im,(72,508),(72+int(760*m),524),WHITE,-1);return im
    if b<20:
        i=int(b-16);dh=1600*(1+kick);im=mul(door(['1938','1940'][i%2],W,H,450,950,dh),GR);pop(im,[w1,w2][i%2],t,(16+i)*B);return im
    if b<24:
        i=int(b-20);im=mul(door(['1944','1942'][i%2],W,H,555,930,1580*(1+kick)),GR);pop(im,k1,t,20*B);return im
    if b<26: im=mul(door('1944',W,H,430,1080,lerp(1900,1960,(b-24)/2)),GR);pop(im,c1,t,24*B);return im
    if b<28: im=mul(door('1939',W,H,540,1000,lerp(2150,2060,(b-26)/2)),GR);pop(im,c2,t,26*B);return im
    im=mul(door('1940' if b<30 else '1938',W,H,450,950,lerp(1560,1620,min((b-28)/4,1.6))),GR);pop(im,z,t,28*B);br.draw(im);paste(im,LG,72,1190);return im
E0=32*B-.05
D,A=audio(18.37,1,E0)
run('tiktok',W,H,round(D*30)/30,End(f,E0,W,H),A)
