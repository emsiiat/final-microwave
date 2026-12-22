# Sinh to-A4-viet-tay.tex tu to-A4-moi.tex: CHI doi phan kieu trong preamble, than bai giu nguyen tung ky tu.
import sys
src,dst=sys.argv[1:3]
s=open(src,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
i0=s.index(r'\begin{document}'); than=s[i0:]
FP='hinh/src/viet-tay/'
D=[
("% To A4 ban dung hoa (EE3025): phuong phap + font cua to-A4.tex, cach soan \"theo dang, danh so buoc\".\n% Bien dich: xelatex to-A4-moi.tex.  Kiem cong thuc, so mau: python hinh/src/check_a4_moi.py\n",
 "% Ban CHU VIET TAY cua to-A4-moi.tex (ban FINAL). File nay do hinh/src/viet-tay/tao_tex.py sinh ra: dung sua tay.\n% Than bai giong het to-A4-moi.tex, chi khac kieu chu, mau muc va khung. Cach dung lai: xem hinh/src/viet-tay/README.md\n"),
(r"\setmainfont{FiraSans}[Extension=.otf,UprightFont=*-Book,BoldFont=*-SemiBold,ItalicFont=*-BookItalic,BoldItalicFont=*-SemiBoldItalic]",
 r"\setmainfont{TayChu}[Path=%s,Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,Contextuals=Alternate]"%FP+"\n"+r"\setmonofont{TayChu}[Path=%s,Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,Contextuals=Alternate]"%FP),
("\\setmathfont{FiraMath-Regular.otf}\n\\setmathfont{FiraMath-Regular.otf}[range=up]\n",
 "\\setmathfont{TayToan-Regular.otf}[Path=%s]\n\\setmathfont{TayToan-Regular.otf}[Path=%s,range=up]\n"%(FP,FP)),
("\\definecolor{nen}{gray}{0.88}\n",
 "\\definecolor{muc}{HTML}{1D3E8F}% muc xanh: than bai\n\\definecolor{den}{HTML}{1A1A1A}% muc den: tieu de, chu dam, net hinh\n\\AtBeginDocument{\\color{muc}}\n\\tikzset{every picture/.append style={color=den},every node/.append style={text=muc}}\n\\newcommand{\\dam}{\\color{den}}% chu dam: muc den, trong cau do thi giu do\n"),
(r"{\setlength{\fboxsep}{1pt}\colorbox{black}{\color{white}\bfseries #1}}\;{\bfseries #2}#3",
 r"{\setlength{\fboxsep}{.6pt}\setlength{\fboxrule}{.5pt}\fcolorbox{den}{white}{\color{den}\bfseries #1}}\;{\color{den}\bfseries #2}#3"),
(r"\leaders\hrule height 0.95mm depth -0.8mm\hfill\null\par\nobreak",
 r"{\color{den}\leaders\hrule height 0.95mm depth -0.8mm\hfill}\null\par\nobreak"),
(r"{\setlength{\fboxsep}{0.7pt}\colorbox{nen}{\hbox to \dimexpr\hsize-1.4pt{\bfseries\,#1\;\;#2\hfil}}}\par\nobreak",
 r"{\color{den}\hbox to \hsize{\rlap{\vrule height -\dimexpr\sDa+.3pt\relax depth \dimexpr\sDa+.75pt\relax width \rDa}\bfseries\,#1\;\;#2\hfil}}\par\nobreak"),
(r"{\color{do}\textbf{Bẫy:} #1}", r"{\let\dam\relax\color{do}\textbf{Bẫy:} #1}"),
(r"\newcommand{\Do}[1]{{\color{do}#1}}", r"\newcommand{\Do}[1]{{\let\dam\relax\color{do}#1}}"),
(r"\node[above left=-.8mm] at (yL){$y_L$}", r"\node[above left=-.3mm] at (yL){$y_L$}"),# nhich nhan cho chu L khong cham cham den
(r"\lineskip=0.4mm\lineskiplimit=0.3mm}", r"\lineskip=0.3mm\lineskiplimit=0.2mm}"),
(r"\textbf{Thử:} #1", r"\textbf{\dam Thử:} #1"),
(r"\textbf{Máy:} #1", r"\textbf{\dam Máy:} #1"),
(r"\newcommand{\B}[1]{\textbf{#1}}", r"\newcommand{\B}[1]{\textbf{\dam #1}}"),
(r"\makebox[3.5mm][l]{\bfseries #1.}", r"\makebox[3.5mm][l]{\bfseries\color{den}#1.}"),
(r"\newcommand{\cat}[1]{\,→\,\textbf{#1}}", r"\newcommand{\cat}[1]{\,→\,\textbf{\dam #1}}"),
(r"\fcolorbox{do}{do}{\color{white}\bfseries FINAL}}\;\;\textbf{#1}", r"\fcolorbox{do}{white}{\color{do}\bfseries FINAL}}\;\;\textbf{\color{den}#1}"),
]
pre=s[:i0]
for a,b in D:
    assert pre.count(a)==1,(pre.count(a),a[:70]); pre=pre.replace(a,b)
pre=pre.replace("\\newcommand{\\Da}[2]","\\newlength{\\rDa}\\newlength{\\sDa}% gach chan nam duoi moi chi so\n\\newcommand{\\Da}[2]",1)
pre=pre.replace(r"\par\vspace{0.3mm}{\color{den}\hbox to \hsize{\rlap",r"\par\vspace{0.3mm}\settowidth{\rDa}{\bfseries\,#1\;\;#2}\settodepth{\sDa}{\bfseries\,#1\;\;#2}{\color{den}\hbox to \hsize{\rlap",1)
open(dst,'w',encoding='utf-8',newline='').write((pre+than).replace('\n',nl)); print('ok',len(pre),len(than))
