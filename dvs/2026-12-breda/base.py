import cv2,numpy as np,subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(2)
S='/home/claude/social-media/'
GOLD=(184,146,84);INK=(22,20,18);PAPER=(247,245,241);WHITE=(255,255,255)
F=lambda n,s:ImageFont.truetype({'s':'cormorant-garamond-500-normal.ttf','i':'cormorant-garamond-500-italic.ttf','m':'inter-500-normal.ttf','b':'inter-600-normal.ttf','x':'inter-700-normal.ttf'}[n],s)
# hoekpunten van kozijn (buitenkant) per foto: lb, rb, ro, lo
Q={'1938':[(534,288),(1284,326),(1276,2180),(540,2204)],
   '1939':[(352,132),(1284,168),(1298,2506),(350,2524)],
   '1940':[(563,592),(1182,612),(1176,2216),(548,2206)],
   '1944':[(808,466),(1404,408),(1386,1936),(798,1880)],
   '1942':[(484,434),(1184,366),(1236,2266),(468,2232)]}
AS=.397
def lut(g,lo,hi,k):
    x=np.arange(256)/255.;x=np.clip((x-lo)/(hi-lo),0,1)**g;return x*k
def grade(im,g,wb):
    L=np.stack([np.clip(255*lut(g,.01,.97,k),0,255) for k in wb],1).astype(np.uint8)[None]
    return cv2.LUT(im,L)
G={'1938':(.80,(.98,1.0,1.09)),'1939':(.84,(.98,1.0,1.07)),'1940':(.80,(.98,1.0,1.09)),'1944':(.70,(1.0,1.0,1.02)),'1942':(.70,(1.0,1.0,1.02))}
P={}
for k in Q:
    im=np.asarray(Image.open(f'IMG_{k}.png').convert('RGB'));P[k]=grade(im,*G[k])
def door(k,W,H,cx,cy,dh):
    """foto k, kozijn rechtgezet op hoogte dh met midden (cx,cy)"""
    w=dh*AS;d=np.float32([(cx-w/2,cy-dh/2),(cx+w/2,cy-dh/2),(cx+w/2,cy+dh/2),(cx-w/2,cy+dh/2)])
    M=cv2.getPerspectiveTransform(np.float32(Q[k]),d);src=P[k]
    if dh<1000:
        src=cv2.resize(src,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);M=M@np.diag([2.,2.,1.])
    r=cv2.warpPerspective(src,M,(W,H),flags=cv2.INTER_LINEAR if dh<2000 else cv2.INTER_CUBIC,borderValue=(255,0,255))
    for e in (r[0],r[-1],r[:,0],r[:,-1]):
        if ((e[:,0]>240)&(e[:,1]<20)&(e[:,2]>240)).any(): print('RAND',k,W,cx,cy,round(dh),flush=True);break
    return r
def pt(k,p,cx,cy,dh):
    w=dh*AS;d=np.float32([(cx-w/2,cy-dh/2),(cx+w/2,cy-dh/2),(cx+w/2,cy+dh/2),(cx-w/2,cy+dh/2)])
    M=cv2.getPerspectiveTransform(np.float32(Q[k]),d);return cv2.perspectiveTransform(np.float32([p]),M)[0]
# lijnen van de deur, gemeten in 1938
LN=[[(534,288),(1284,326),(1276,2180),(540,2204),(534,288)],
 [(560,338),(678,342),(676,2146),(556,2150),(560,338)],
 [(706,312),(704,2190)],
 [(732,344),(1242,368),(1240,2126),(726,2140),(732,344)],
 [(1158,362),(1152,2130)],
 [(560,480),(678,482)],[(732,484),(1242,502)],
 [(560,1636),(676,1636)],[(732,1629),(1240,1625)],
 [(558,1796),(676,1796)],[(730,1795),(1240,1786)]]
FT=['lnum']
class T:
    def __init__(s,txt,font,col,x,y,anchor='la',track=0,shadow=0):
        tmp=ImageDraw.Draw(Image.new('L',(8,8)));p=40
        if track:
            w=sum(tmp.textlength(c,font=font,features=FT)+track for c in txt)-track
        else: w=tmp.textlength(txt,font=font,features=FT)
        a,d=font.getmetrics();im=Image.new('L',(int(w)+2*p,a+d+2*p));dr=ImageDraw.Draw(im)
        if track:
            X=p
            for c in txt: dr.text((X,p),c,font=font,fill=255,features=FT);X+=tmp.textlength(c,font=font,features=FT)+track
        else: dr.text((p,p),txt,font=font,fill=255,features=FT)
        s.a=np.asarray(im);s.c=col;s.w=w
        s.x=int(x-p-(w/2 if anchor[0]=='m' else w if anchor[0]=='r' else 0));s.y=int(y-p)
        s.sh=cv2.GaussianBlur(s.a,(0,0),shadow) if shadow else None
    def draw(s,f,al=1,dy=0):
        if al<=0: return
        if s.sh is not None: blend(f,s.sh,(10,9,8),s.x,s.y+int(dy),al*.55)
        blend(f,s.a,s.c,s.x,s.y+dy,al)
def blend(f,m,col,x,y,al=1):
    y=int(round(y));H,W=f.shape[:2];h,w=m.shape
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0:return
    r=f[y0:y1,x0:x1];a=(m[y0-y:y1-y,x0-x:x1-x].astype(np.float32)*(al/255))[...,None]
    r[:]=(r*(1-a)+np.float32(col)*a+.5).astype(np.uint8)
def ramp(W,H,stops):
    ys=np.arange(H);v=np.interp(ys,[s[0] for s in stops],[s[1] for s in stops])
    return np.repeat(np.repeat((v*255).astype(np.uint8)[:,None,None],W,1),3,2)
def mul(f,r): return cv2.multiply(f,r,scale=1/255.)
def ease(x): x=np.clip(x,0,1);return float(x*x*(3-2*x))
def out(x): x=np.clip(x,0,1);return float(1-(1-x)**4)
def lerp(a,b,t): return a+(b-a)*t
def vis(t,a,b,i=.45,o=.25): return min(out((t-a)/i),np.clip((b-t)/o,0,1))
def poly(f,pts,p,col,th=3):
    """deel p (0..1) van een lijn tekenen"""
    if p<=0:return
    pts=np.float32(pts);L=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];e=L[-1]*min(p,1)
    n=np.searchsorted(L,e,'left');n=max(n,1);k=(e-L[n-1])/max(L[n]-L[n-1],1e-6)
    q=np.r_[pts[:n],[pts[n-1]+(pts[n]-pts[n-1])*k]]
    cv2.polylines(f,[np.round(q*16).astype(np.int32)],False,col,th,cv2.LINE_AA,4)
def txts(f,L,t,a,b,st=.09):
    for i,x in enumerate(L):
        v=vis(t,a+i*st,b); x.draw(f,v,(1-out((t-a-i*st)/.5))*34)
VW,VH,VN=1620,2880,221
def vid():
    if not os.path.exists('v.rgb'):
        subprocess.run("ffmpeg -v error -y -i v.mp4 -f rawvideo -pix_fmt rgb24 v.rgb",shell=True,check=True)
    return np.memmap('v.rgb',np.uint8,'r',shape=(VN,VH,VW,3))
VG=(.98,(.93,.985,1.09))
def vcrop(V,ts,x0,y0,w,W,H):
    """uitsnede uit video op tijd ts; x0,w deel van breedte, y0 deel van hoogte"""
    i=min(max(ts*25,0),VN-1.001);a=int(i);k=i-a
    pw=w*VW;ph=pw*H/W;X=x0*VW;Y=y0*VH
    M=np.float32([[W/pw,0,-X*W/pw],[0,H/ph,-Y*H/ph]])
    g=lambda n:cv2.warpAffine(V[n],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    f=g(a)
    if .15<k<.85: f=cv2.addWeighted(f,1-k,g(a+1),k,0)
    elif k>=.85: f=g(a+1)
    q=float(np.interp(ts,[3.2,4.8,5.8,6.8],[0,1,1,.2]));return grade(f,VG[0],(VG[1][0]-.03*q,VG[1][1],VG[1][2]+.20*q))
def logo(col,h):
    im=Image.open(S+f'logos/dvs-logo-transparant-{col}.png').convert('RGBA');bb=im.getchannel('A').getbbox();im=im.crop(bb)
    im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);a=np.asarray(im);return a[...,:3].copy(),a[...,3].copy()
def paste(f,L,x,y,al=1):
    c,a=L;h,w=a.shape;r=f[y:y+h,x:x+w];A=(a.astype(np.float32)*al/255)[...,None];r[:]=(r*(1-A)+c*A+.5).astype(np.uint8)
def run(name,W,H,dur,fn,audio):
    if len(sys.argv)>1 and sys.argv[1]=='s':
        fs=[]
        for t in map(float,sys.argv[2:]): fs.append(cv2.resize(fn(t),None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA))
        n=7;R=[np.hstack(fs[i:i+n]+[np.zeros_like(fs[0])]*(n-len(fs[i:i+n]))) for i in range(0,len(fs),n)]
        Image.fromarray(np.vstack(R)).save(f'st_{name}.jpg',quality=88);return
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - {audio} -map 0:v -map [a] -t {dur} -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart {name}.mp4",shell=True,stdin=subprocess.PIPE)
    for i in range(round(dur*30)): p.stdin.write(fn(i/30).tobytes())
    p.stdin.close();sys.exit(p.wait())
class End:
    """slot voor alle films: beeld lost op in het bewegende logo, webadres, slogan, daarna uitfaden"""
    L=8.5
    def __init__(s,fn,E0,W,H):
        s.f,s.E,s.o=fn,E0,150 if H==1920 else 395
        r=subprocess.run(f"ffmpeg -v error -i {S}logos/dvs-logo-animatie.mp4 -vf crop={W}:{H}:0:{0 if H==1920 else 395} -f rawvideo -pix_fmt rgb24 -",shell=True,capture_output=True).stdout
        s.a=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
        if H==1920:s.a=np.roll(s.a,-150,1)
        s.u=T('DEURENVANSTAAL.COM',F('b',34),INK,W/2,1400-s.o,'ma',track=8)
        s.s=[T('Echte stalen deuren',F('s',84),INK,W/2,1476-s.o,'ma'),T('met karakter.',F('i',84),INK,W/2,1562-s.o,'ma')]
    def __call__(s,t):
        u=t-s.E
        if u<=0:return s.f(t)
        g=s.a[min(max(int((u-.25)*30*1.1),0),len(s.a)-1)].copy()
        if u<.9: return cv2.addWeighted(s.f(t),1-ease(u/.9),g,ease(u/.9),0)
        v=out((u-1.25)/.6);s.u.draw(g,v,(1-v)*20)
        for i,x in enumerate(s.s): v=out((u-[4.5,5.95][i])/.6);x.draw(g,v,(1-v)*26)
        q=ease((u-7.45)/.95)
        if q>0:g=cv2.addWeighted(g,1-q,np.full_like(g,s.a[0][0,0]),q,0)
        return g
def audio(ss,vol,E0,extra=None):
    D=E0+End.L;d=int((E0+.7)*1000)
    n="-i slot.mp3"+(f" -i {extra}" if extra else "")
    v=f"[2:a]aresample=48000,volume=8dB,adelay={d}:all=1[s];"
    v+=("[3:a]atrim=0:17.3,afade=t=out:st=17.2:d=0.1,aresample=48000,volume=8dB,adelay=250:all=1[b];[s][b]amix=2:normalize=0:duration=longest," if extra else "[s]")+"alimiter=limit=0.9:level=0,apad,asplit[v][k];"
    return D,f"-ss {ss} -i {S}music/track.mp3 {n} -filter_complex \"{v}[1:a]aresample=48000,volume={vol}dB,afade=t=in:d=0.05,afade=t=out:st={D-3.6:.2f}:d=3.5[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=500[d];[d][v]amix=2:normalize=0,alimiter=limit=0.84:level=0[a]\""
