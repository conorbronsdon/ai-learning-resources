"""Draws the cover and link preview: the lantern path, with "Learning" built from trail stones.

    pip install numpy pillow scipy
    python docs/cover/cover.py docs/social-preview.jpg

art.jpg is AI-generated (Higgsfield, nano_banana_3): a linocut of a path climbing past five
lantern-topped cairns to a workshop. The lettering and the stones are drawn here.
glyphs.txt holds letter shapes from Inter (https://github.com/rsms/inter), under the
SIL Open Font License in INTER-LICENSE.txt. GitHub doesn't read the preview from the
repository: after a change, upload it under Settings, Social preview.
"""
import os,sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
W,H,K=1280,640,1280/1920   # positions below are for a picture 1920 wide
rng=np.random.default_rng(11)
HERE=os.path.dirname(os.path.abspath(__file__))
GLYPHS='glyphs.txt'
GL={}
for line in open(os.path.join(HERE,GLYPHS)):
    v=list(map(int,line.split())); at=4; cs=[]
    for _ in range(v[3]):
        n=v[at]; cs.append(np.array(v[at+1:at+1+2*n],float).reshape(-1,2)/1e4); at+=1+2*n
    GL[v[0],v[1]]=(v[2]/1e4,cs)
def width(font,s,size,track=0): return sum((GL[font,ord(c)][0]+track)*size for c in s)
def text_mask(font,s,x,y,size,track,w=W,h=H,scale=K,ss=4):
    tot=np.zeros((h*ss,w*ss),np.int8)
    for ch in s:
        adv,cs=GL[font,ord(ch)]
        for c in cs:
            p=np.c_[x+c[:,0]*size,y-c[:,1]*size]*scale*ss
            area=np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1])
            im=Image.new('1',(w*ss,h*ss)); ImageDraw.Draw(im).polygon([tuple(q) for q in p],fill=1)
            tot+=np.array(im).astype(np.int8)*(1 if area>0 else -1)
        x+=(adv+track)*size
    return (tot!=0).reshape(h,ss,w,ss).mean((1,3))
def ramp(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# ---- Trail stones and a lantern, set into the lantern-path artwork
from scipy.ndimage import distance_transform_edt
ORANGE,CREAM,NIGHT=[np.array(c)/255 for c in ((222,125,52),(251,233,205),(10,15,24))]     # the print's own colors
Q=2; WW,HH=W*Q,H*Q
def words(font,s,x,y,size,track): return text_mask(font,s,x,y,size,track,WW,HH,Q,2)      # positions are in final pixels
def scene():
    """The artwork, a little smaller, with its sky and dark hill carried on to the left and up."""
    im=Image.open(os.path.join(HERE,'art.jpg')).crop((26,22,1384,733)); k=.80*Q
    a=np.asarray(im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS),float)/255
    h,w=a.shape[:2]; t=HH-h; out=np.pad(a,((t,0),(WW-w,0),(0,0)),'reflect')
    sky=np.pad(a[:t+40*Q,:560*Q][::-1],((0,0),(0,WW-560*Q),(0,0)),'reflect'); f=1-ramp(t-22*Q,t+22*Q,np.arange(t+40*Q))[:,None,None]     # clean sky along the top
    out[:t+40*Q]=out[:t+40*Q]*(1-f)+sky*f; return out,k,(WW-w,t)
def stones(m,r):
    """Packs a shape with stones. Returns each pixel's nearest stone, and how far inside that stone it is."""
    inside=distance_transform_edt(m); g=r*1.55; ys,xs=np.nonzero(m); P=[]
    for i in rng.permutation(len(xs)):                                       # scatter, then even out
        if len(P)==0 or ((np.array(P)-(xs[i],ys[i]))**2).sum(1).min()>g*g: P.append((xs[i],ys[i]))
        if i%4001==0 and len(P)>4000: break
    P=np.array(P,float); X=np.stack([xs,ys],-1)
    for _ in range(12):
        n=cKDTree(P).query(X)[1]; c=np.bincount(n,minlength=len(P)); P=np.stack([np.bincount(n,X[:,j],len(P))/np.maximum(c,1) for j in (0,1)],-1)
    d,n=cKDTree(P).query(X,k=2); gap=np.linalg.norm(P[n[:,1]]-P[n[:,0]],axis=1)+1e-6
    e=(d[:,1]**2-d[:,0]**2)/(2*gap); D=np.zeros(m.shape); I=np.zeros(m.shape,int); D[ys,xs]=np.minimum(e,inside[ys,xs]); I[ys,xs]=n[:,0]; return D,I,len(P)
def carve(img,m,r):
    D,I,n=stones(m,r); D=gaussian_filter(D,1.0*Q); body=(D>1.05*Q)&m
    hgt=gaussian_filter(np.sqrt(np.clip(D,0,r*.75)),1.5*Q); gy,gx=np.gradient(hgt); lit=gx*.45+gy  # light from above, slightly left
    lit=lit/np.percentile(abs(lit[body]),92); X,Y=np.meshgrid(np.arange(m.shape[1]),np.arange(m.shape[0]))
    a=rng.uniform(-.5,.5,n)[I]; wob=gaussian_filter(rng.normal(size=m.shape),6*Q); wob/=wob.std()
    lines=(np.sin((X*np.sin(a)+Y*np.cos(a))/(1.05*Q)+wob*1.1)+1)/2                                            # gouge marks
    tone=rng.uniform(-.18,.18,n)[I]; col=np.where((lit>.78+tone)[...,None],CREAM,ORANGE)
    dark=(lit<-.30+tone)&(lines<np.clip((-lit-.12)*.75,0,.80)); nick=(lit>.35)&(lit<.78+tone)&(lines>.93); col=np.where(dark[...,None],NIGHT,col); col=np.where(nick[...,None],CREAM,col)
    img+=(NIGHT-img)*np.clip(gaussian_filter(m.astype(float),1.2*Q)*3,0,1)[...,None]                          # dark ground behind the stones
    img[body]=col[body]
def lantern(img,k,off,cx,cy,size):
    """Copies one of the picture's lanterns, with its rays, to cx, cy."""
    x,y,r=(1059-26)*k+off[0],(160-22)*k+off[1],40*k; p=SCENE[int(y-r):int(y+r),int(x-r):int(x+r)]; n=int(size*Q)
    p=np.asarray(Image.fromarray((p*255).astype('uint8')).resize((n,n),Image.LANCZOS),float)/255
    v=(np.arange(n)+.5)/n*2-1; f=1-ramp(.78,1,np.hypot(*np.meshgrid(v,v))); f=f*(1-ramp(.50,.62,v))[:,None]; f=f[...,None]
    a,b=int(cy*Q-n/2),int(cx*Q-n/2); s=img[a:a+n,b:b+n]; s+=(np.maximum(p,s)-s)*f
def ink(img,m,col):
    """Prints flat lettering with worn spots, like the rest of the picture."""
    worn=gaussian_filter(rng.normal(size=m.shape),1.0*Q); worn=ramp(2.7,3.3,worn/worn.std()); img+=(col-img)*(m*(1-worn*.8))[...,None]
def card():
    global SCENE
    SCENE,k,off=scene(); img=SCENE.copy(); X=np.linspace(0,1,WW)[None,:,None]; img*=1-.35*(1-ramp(.45,.68,X)); lx=54; wide=800
    ink(img,words(0,'AI',lx+4,124,112,.0),CREAM)
    size=wide/width(0,'Learning',1,.004); m=words(0,'Learning',lx,300,size,.004)>.5
    ix=lx+width(0,'Learn',size,.004)+GL[0,ord('i')][0]*size/2; yy,xx=np.mgrid[0:HH,0:WW]; dot=(abs(xx/Q-ix)<size*.16)&(yy/Q<300-size*.565); m&=~dot
    glow=np.exp(-(((xx/Q-ix)/95)**2+((yy/Q-(300-size*.70))/80)**2)); img+=glow[...,None]*np.array([.30,.15,.05]); carve(img,m,12*Q)
    lantern(img,k,off,ix,300-size*.715,104)
    z=690/width(0,'Resources',1,-.012); ink(img,words(0,'Resources',lx,474,z,-.012),CREAM)
    s='From the basics to building with coding agents.'; ink(img,words(1,s,lx+4,566,min(32,wide/width(1,s,1,-.012)),-.012),CREAM)
    return img.reshape(H,Q,W,Q,3).mean((1,3))
def keep(img,path): Image.fromarray((np.clip(img,0,1)*255).round().astype('uint8')).save(path,quality=93,subsampling=0)
if __name__=='__main__': keep(card(),sys.argv[1])
