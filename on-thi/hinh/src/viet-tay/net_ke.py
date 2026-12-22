# Lam cac net ke (gach phan so, khung, day dan trong hinh) hoi run nhu ke tay. KHONG dung toi chu: chi sua lenh ve duong.
import sys, math, random, pikepdf
from pikepdf import Operator
def lam(src,dst,seed=580):
    pdf=pikepdf.open(src,allow_overwriting_input=True); rnd=random.Random(seed); N=0
    def doan(p,q):                       # doan thang -> 1..n cung Bezier, hai dau giu nguyen vi tri
        (x0,y0),(x1,y1)=p,q; L=math.hypot(x1-x0,y1-y0)
        if L<5: return [([x1,y1],'l')]
        n=max(1,round(L/34)); A=min(.34,.07+.010*L); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux
        off=[0]+[rnd.uniform(-A,A)*.75 for _ in range(n-1)]+[0]; h=L/n/3; sl=[rnd.uniform(-A,A)/(L/n)*2.2 for _ in range(n+1)]; out=[]
        for i in range(n):
            a,b=i*L/n,(i+1)*L/n; pt=lambda s,o:(x0+ux*s+nx*o,y0+uy*s+ny*o)
            c1=pt(a+h,off[i]+sl[i]*h); c2=pt(b-h,off[i+1]-sl[i+1]*h); e=(x1,y1) if i==n-1 else pt(b,off[i+1]); out.append(([*c1,*c2,*e],'c'))
        return out
    for pg in pdf.pages:
        out=[]; path=[]; cur=st=None; dash=False; stack=[]
        for ins in pikepdf.parse_content_stream(pg):
            op=str(ins.operator); a=list(ins.operands)
            if op=='q': stack.append(dash)
            elif op=='Q' and stack: dash=stack.pop()
            elif op=='d': dash=len(a[0])>0
            if op in('m','l','c','h','re'):
                path.append((op,[float(v) for v in a],ins)); continue
            if path and op in('S','s','B','b','f','n','W','W*','f*','B*'):
                if op in('S','B'):
                    P=[(v[i],v[i+1]) for o,v,_ in path if o in 'mlc' for i in range(0,len(v),2)]; big=max(max(x for x,_ in P)-min(x for x,_ in P),max(y for _,y in P)-min(y for _,y in P)) if P else 0
                    if op=='S' and not dash and big>=5: out.append(([1],Operator('J')))
                    for o,v,i in path:
                        if o=='m': cur=st=tuple(v); out.append((v,Operator('m')))
                        elif o=='l' and big>=5:
                            for w,oo in doan(cur,tuple(v)): out.append((w,Operator(oo)))
                            cur=tuple(v); N+=1
                        elif o=='h':
                            if big>=5 and cur and math.dist(cur,st)>=5:
                                for w,oo in doan(cur,st): out.append((w,Operator(oo)))
                                N+=1
                            out.append(([],Operator('h'))); cur=st
                        else:
                            out.append((v,Operator(o))); cur=tuple(v[-2:]) if o in 'lc' else cur
                else: out+=[i for _,_,i in path]
                path=[]
            out.append(ins)
        out=[(([round(x,3) if isinstance(x,float) else x for x in o[0]]),o[1]) if isinstance(o,tuple) else o for o in out]
        pg.Contents=pdf.make_stream(pikepdf.unparse_content_stream(out))
    pdf.docinfo['/Title']='To A4 EE3025 - ban chu viet tay'; pdf.save(dst,compress_streams=True,object_stream_mode=pikepdf.ObjectStreamMode.generate); return N
if __name__=="__main__": print('so net ke da lam run:',lam(*sys.argv[1:3]))
