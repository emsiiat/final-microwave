# Kiem ban viet tay: python kiem.py <to-A4-moi.tex> <to-A4-moi.pdf> <to-A4-viet-tay.tex> <to-A4-viet-tay.pdf> <thu muc font> [log]
import sys,json,unicodedata,difflib,re,collections
import pymupdf as fitz, numpy as np, cv2
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
g_tex,g_pdf,v_tex,v_pdf,fdir=sys.argv[1:6]; log=sys.argv[6] if len(sys.argv)>6 else None; loi=0; import os; PHONG=float(os.environ.get('PHONG','1')); HO=int(os.environ.get('HO','0'))
def bao(ok,m):
    global loi; loi+=not ok; print('[DAT] ' if ok else '[LOI] ',m)
rd=lambda p:open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
A,B=rd(g_tex),rd(v_tex); a,b=(x[x.index(r'\begin{document}'):] for x in (A,B)); bao(a==b,f'than bai .tex giong het ban FINAL ({len(a)} ky tu)')
h1,h2=(x[x.index('% ================= HINH'):x.index(r'\begin{document}')] for x in (A,B)); h2=h2.replace('above left=-.3mm] at (yL)','above left=-.8mm] at (yL)'); bao(h1==h2,f'ma cac hinh ve giong het ({len(h1)} ky tu)')
if log:
    L=open(log,encoding='utf-8',errors='replace').read(); bao('Missing character' not in L and '\n!' not in L and 'Overfull' not in L,'bien dich: khong loi, khong thieu ky tu, khong tran ngang')
    c=[float(x) for x in re.findall(r'COT \w+: cao ([\d.]+)pt',L)]; bao(len(c)==4 and max(c)<=799.5,f'chieu cao 4 cot {c} <= 799.5 pt')
def day(pdf):                                     # chuoi ky tu theo dung thu tu ghi trong PDF
    d=fitz.open(pdf); R=[]
    for i,pg in enumerate(d):
        for sp in pg.get_texttrace():
            for u,gid,org,bb in sp['chars']: R.append((i,sp['font'],sp['size'],u,gid,org,sp['color']))
    return d,R
d1,R1=day(g_pdf); d2,R2=day(v_pdf); bao(len(d1)==len(d2)==2,'2 trang'); bao(all(abs(p.rect.width-595.28)<.1 and abs(p.rect.height-841.89)<.1 for p in d2),'kho A4')
nf=lambda R:[c for r in R for c in unicodedata.normalize('NFKC',chr(r[3])) if not c.isspace()]
s1,s2=nf(R1),nf(R2); bao(s1==s2,f'chuoi ky tu trong PDF: {len(s1)} (FINAL) va {len(s2)} (viet tay), trung tung ky tu theo thu tu')
if s1!=s2:
    for t,i,j,k,l in [o for o in difflib.SequenceMatcher(None,s1,s2,autojunk=False).get_opcodes() if o[0]!='equal'][:30]: print('   ',t,repr(''.join(s1[max(0,i-8):j+4])),'->',repr(''.join(s2[max(0,k-8):l+4])), [hex(ord(c)) for c in s1[i:j]][:6],[hex(ord(c)) for c in s2[k:l]][:6])
ho=json.load(open(fdir+'/hotro.json')); F={k:TTFont(f'{fdir}/{k}.otf') for k in ('TayChu-Regular','TayChu-Bold','TayToan-Regular')}; O={k:f.getGlyphOrder() for k,f in F.items()}
ten=lambda r:r[1].split('+')[-1].replace('-Identity-H',''); fs=collections.Counter(ten(r) for r in R2); bao(set(fs)<=set(F),f'chi dung font viet tay {dict(fs)}')
xau={O['TayToan-Regular'][r[4]] for r in R2 if ten(r)=='TayToan-Regular'}-set(ho['ten_toan']); bao(not xau,f'moi ky hieu toan deu la net viet tay {sorted(xau)[:10] if xau else ""}'); bao(not any(r[4]==0 for r in R2),'khong co o vuong thieu chu')
# do muc de len nhau: to tung chu len khung 600 dpi roi dem diem anh bi hai chu cung phu
Z=600/72; GS={k:f.getGlyphSet() for k,f in F.items()}; kho={}
def vien(k,g):
    if (k,g) in kho: return kho[k,g]
    p=DecomposingRecordingPen(GS[k]); GS[k][O[k][g]].draw(p); C=[]; cur=[]
    for op,v in p.value:
        if op=='moveTo': cur=[v[0]]
        elif op=='lineTo': cur.append(v[0])
        elif op=='curveTo':
            a0=np.array(cur[-1]); a1,a2,a3=map(np.array,v)
            for t in np.linspace(0,1,7)[1:]: cur.append(tuple((1-t)**3*a0+3*(1-t)**2*t*a1+3*(1-t)*t*t*a2+t**3*a3))
        elif op in('closePath','endPath') and len(cur)>2: C.append(np.array(cur))
    kho[k,g]=C; return C
kq=[]; khop=[]; import os
for pg in range(2):
    H,W=int(842*Z)+2,int(596*Z)+2; dem=np.zeros((H,W),np.uint8); chu=np.full((H,W),-1,np.int32); cap=collections.Counter()
    for n,r in enumerate(R2):
        if r[0]!=pg or chr(r[3]).isspace(): continue
        C=vien(ten(r),r[4]); k=r[2]/1000*Z*PHONG; ox,oy=r[5][0]*Z,r[5][1]*Z; P=[np.stack([ox+c[:,0]*k,oy-c[:,1]*k],1) for c in C]
        if not P: continue
        q=np.concatenate(P); x0,y0=np.floor(q.min(0)).astype(int)-1-HO; x1,y1=np.ceil(q.max(0)).astype(int)+2+HO; t=np.zeros((y1-y0,x1-x0),np.uint8)
        for c in P: m=np.zeros_like(t); cv2.fillPoly(m,[np.round((c-[x0,y0])*16).astype(np.int32)],1,shift=4); t^=m
        if HO: t=cv2.dilate(t,np.ones((2*HO+1,2*HO+1),np.uint8))
        s=chu[y0:y1,x0:x1]; de=(t>0)&(s>=0)
        if de.any():
            for o,z in zip(*np.unique(s[de],return_counts=True)): cap[(int(o),n)]+=int(z)
        s[t>0]=n
    pm=d2[pg].get_pixmap(dpi=600); im=np.frombuffer(pm.samples,np.uint8).reshape(pm.h,pm.w,pm.n)[:,:,:3].min(2)<150; mm=chu[:pm.h,:pm.w]>=0; mm=mm[:im.shape[0]]; im=im[:mm.shape[0],:mm.shape[1]]; khop.append(round(float((mm&(cv2.dilate(im.astype(np.uint8),np.ones((3,3)))>0)).sum()/mm.sum()),4))
    for (o,n),z in cap.items():
        if z>=12: kq.append((z,pg+1,o,n))
kq.sort(reverse=True); ctx=lambda n:''.join(chr(R2[i][3]) for i in range(max(0,n-6),min(len(R2),n+6)))
bao(min(khop)>.97,f'phep do de chu khop voi trang in that: {khop}')
xa=[q for q in kq if abs(q[3]-q[2])>4]; print(f'chu cham nhau: {len(kq)} cap, trong do {len(xa)} cap khac dong/khac cum')
for z,p,o,n in (xa[:14]+[q for q in kq if q not in xa][:14]): print(f'   tr.{p} {z:4d} px  {chr(R2[o][3])!r}~{chr(R2[n][3])!r}  «{ctx(o)}» / «{ctx(n)}»  tai ({R2[n][5][0]/72*25.4:.0f},{R2[n][5][1]/72*25.4:.0f}) mm')
print('TONG:', 'tat ca dat' if not loi else f'{loi} muc loi'); sys.exit(loi>0)
