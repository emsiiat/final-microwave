"""File loi giai .md -> .pdf cung ten, cung cho (qua xelatex). Danh sach tai lieu o bien TAI_LIEU.

Sua loi giai thi sua file .md roi chay lai:  python -B on-thi/hinh/src/md_pdf.py review|thi-thu-01 [thu muc tam]
Chi hieu phan Markdown ma cac file do dung: # ##, doan, > trich, **dam**, *nghieng*, `ma`, danh sach 2 cap, 1. 2. 3.,
$..$, $$..$$, anh, bang; [0,25] o cuoi dong la diem cua buoc.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ON_THI = os.path.normpath(os.path.join(HERE, "..", ".."))
TAI_LIEU = {                                              # rong: be rong tung hinh; sau: LaTeX chen ngay sau ten bai
    "review": dict(
        md="chua-de/Review-HK261.md", ten="Lời giải review HK261 (thầy Hiếu)", dau="Lời giải review HK261 · thầy Hiếu",
        rong={"ex14-mach": .60, "review-ex31": .62, "review-q2": .68, "review-q5": .60, "s-2-wilkinson-bai-mau": .68,
              "review-q3": .98},
        sau={"Question 5": r"\enlargethispage{5mm}"},      # vua du mot trang
        mo_dau="**Đề:** file Review_Final_Thay_Hieu_261_de.pdf. Lời giải viết gọn như trình bày trong bài thi; "
               "*chữ nghiêng màu xám* là giải thích thêm, không cần chép. Ex2.1 không có trong tập này."),
    "thi-thu-01": dict(
        md="thi-thu/De-thi-thu-01-dap-an.md", ten="Đáp án đề thi thử 01", dau="Đáp án đề thi thử 01 · EE3025",
        rong={"thi-thu-01-c1": .80, "thi-thu-01-c3": .98}, sau={}, mo_dau=None,       # None: lay phan dau cua file .md
        lien=("Câu 1", "Câu 2")),                         # cac bai viet noi tiep, khong sang trang moi
}

DAU = r"""\documentclass[11pt]{article}
\usepackage[a4paper,left=19mm,right=19mm,top=18mm,bottom=14mm,headsep=4mm,footskip=7mm]{geometry}
\usepackage{amsmath}
\usepackage{unicode-math}
\setmainfont{TeX Gyre Termes}
\setmathfont{TeX Gyre Termes Math}
\setmathfont{TeX Gyre Termes Math}[version=bold,FakeBold=2]
\newcommand{\dam}[1]{{\bfseries\boldmath #1}}
\setmonofont{TeX Gyre Cursor}[Scale=.92]
\usepackage{graphicx,xcolor,enumitem,fancyhdr,tikz,tabularx}
\usepackage[most]{tcolorbox}
\usepackage{newunicodechar}
\usepackage[hidelinks,bookmarksopen]{hyperref}
\hypersetup{pdftitle={@TEN@}}
\definecolor{do}{HTML}{B3122B}
\newunicodechar{∠}{\ensuremath{\angle}}
\newunicodechar{⇒}{\ensuremath{\Rightarrow}}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{λ}{\ensuremath{\lambda}}
\newunicodechar{Δ}{\ensuremath{\Delta}}
\newunicodechar{Ω}{\ensuremath{\Omega}}
\newcommand{\so}[1]{\tikz[baseline=(s.base)]\node[draw,circle,inner sep=.7pt,line width=.5pt,font=\footnotesize](s){#1};}
\newunicodechar{①}{\so1}\newunicodechar{②}{\so2}\newunicodechar{③}{\so3}\newunicodechar{④}{\so4}\newunicodechar{⑤}{\so5}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\setlength{\lineskiplimit}{2.5pt}\setlength{\lineskip}{3.5pt}
\raggedright
\setlist{leftmargin=5.5mm,itemsep=2.5pt,topsep=2pt,parsep=0pt}
\setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}
\newcommand{\tenbai}{}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{black!60}@DAU@}\fancyhead[R]{\small\color{black!60}@PHAI@}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{.4pt}\setlength{\headheight}{14pt}
\newcommand{\Bai}[3]{\clearpage\gdef\tenbai{#1}\phantomsection\pdfbookmark[1]{#1}{#3}\label{#3}%
  {\LARGE\bfseries #1}\hfill{\color{black!60}#2}\par\vspace{-1.5mm}\rule{\linewidth}{1pt}\par}
\newcommand{\Y}[1]{\par\pagebreak[2]\vspace{1.8mm}{\large\bfseries\boldmath #1\par}\nopagebreak}
\newtcolorbox{bay}{enhanced,colback=do!4,colframe=do!70,boxrule=.6pt,arc=1mm,left=2.5mm,right=2.5mm,top=1.5mm,bottom=1.5mm,
  before skip=3mm,after skip=2mm,fontupper=\setlength{\parskip}{3pt}}
\newcommand{\diem}[1]{\unskip\nobreak\hfill\penalty50\hskip1em\null\nobreak\hfill\mbox{\small\bfseries\color{do}[#1]}}
\begin{document}
"""


def chu(s):
    """Doan chu mot dong: giu nguyen $..$ va `..`, doi dam, nghieng."""
    kho = []

    def cat(m):
        x = m.group(0)
        if x[0] == "`":
            x = r"\texttt{" + re.sub(r"([#_%&])", r"\\\1", x[1:-1]) + "}"
        else:
            x = x.replace(r"\Re e", r"\mathrm{Re}")
        kho.append(x)
        return f"\x01{len(kho) - 1}\x02"

    s = re.sub(r"`[^`]*`|\$[^$]+\$", cat, s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"([#_%&])", r"\\\1", s).replace("½", r"$\frac12$")
    s = re.sub(r"(?<=[\d\x02]) (?=(?:V|A|W|mW|µW|Ω|dB|nH|pF|GHz|mA)(?!\w))", "~", s)      # so va don vi khong tach dong
    s = re.sub(r"\*\*(.+?)\*\*", r"\\dam{\1}", s)
    s = re.sub(r"\*(.+?)\*", r"{\\itshape\\color{black!70}\1}", s)
    s = re.sub(r"\s*\[(\d(?:,\d+)?)\]$", r"\\diem{\1}", s)
    s = re.sub(r' "([^"]+)"', r" “\1”", s)
    return re.sub(r"\x01(\d+)\x02", lambda m: kho[int(m.group(1))], s)


def cat_vien(f):
    """Chep hinh sang thu muc tam, bo vien trang."""
    a = Image.open(os.path.join(HERE, "..", f)).convert("RGB")
    x0, y0, x1, y1 = ImageChops.difference(a, Image.new("RGB", a.size, "white")).point(lambda v: 255 * (v > 12)).getbbox()
    a.crop((max(x0 - 6, 0), max(y0 - 6, 0), x1 + 6, y1 + 6)).save(os.path.join(tam, f))


def bang(dong):
    """Bang Markdown -> tabularx; cot nhieu chu nhat co gian."""
    h = [[o.strip() for o in d.strip().strip("|").split("|")] for d in dong]
    h.pop(1)                                              # dong |---|
    dai = [sum(len(r[k]) for r in h) for k in range(len(h[0]))]
    cot = "".join(r">{\raggedright\arraybackslash}X" if d == max(dai) else "l" for d in dai)
    h[0] = [f"**{o}**" for o in h[0]]
    than = [" & ".join(chu(o) for o in r) + r"\\" for r in h]
    return "\n".join([r"{\small\renewcommand{\arraystretch}{1.35}\begin{tabularx}{\linewidth}{@{}%s@{}}\hline" % cot, than[0] + r"\hline",
                      *than[1:], r"\hline\end{tabularx}\par}"])


def khoi(dong):
    """Cac dong Markdown -> LaTeX."""
    ra, mo = [], []                                       # mo: chong cac danh sach dang mo

    def dong_ds(cap=0):
        while len(mo) > cap:
            ra.append(r"\end{%s}" % mo.pop())

    i = 0
    while i < len(dong):
        d = dong[i]
        m = re.match(r"^( *)(-|\d+\.) (.*)$", d)
        if m:
            cap, loai = (2 if m.group(1) else 1), ("itemize" if m.group(2) == "-" else "enumerate")
            dong_ds(cap)
            if len(mo) < cap:
                mo.append(loai); ra.append(r"\begin{%s}" % loai)
            ra.append(r"\item " + chu(m.group(3)))
        elif d.startswith("$$"):
            ra.append(r"\[" + d.strip("$") + r"\]")
        elif d.startswith("!["):
            dong_ds()
            f = re.search(r"\(\.\./hinh/([^)]+)\)", d).group(1)
            ra.append(r"{\centering\includegraphics[width=%s\linewidth]{%s}\par}" % (
                TL["rong"][f[:-4]], f))
            cat_vien(f)
        elif d.startswith("|"):
            j = i
            while j < len(dong) and dong[j].startswith("|"):
                j += 1
            ra.append(bang(dong[i:j])); i = j - 1
        elif not d.strip():
            tiep = next((x for x in dong[i + 1:] if x.strip()), "")
            if not re.match(r"^ *(-|\d+\.) ", tiep):
                dong_ds()
            ra.append("%" if mo or tiep.startswith("$$") else "")
        else:
            ra.append(chu(d.removeprefix("> ")))
        i += 1
    dong_ds()
    return "\n".join(ra)


def than_bai(than):
    """Noi dung mot bai: phan truoc ## dau tien, cac y ##, khung Bay."""
    phan = re.split(r"^## ", than, flags=re.M)
    ra = [khoi(phan[0].strip("\n").split("\n"))]
    for p in phan[1:]:
        dau, nd = p.split("\n", 1)
        nd = khoi(nd.strip("\n").split("\n"))
        if dau.startswith("Bẫy"):
            ra.append("\\begin{bay}{\\bfseries\\color{do}%s}\n%s\n\\end{bay}" % (dau, nd))
        else:
            ra.append(r"\Y{%s}" % chu(dau)); ra.append(nd)
    return ra


TL = TAI_LIEU[sys.argv[1]]
tam = sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp()
MD = os.path.join(ON_THI, TL["md"])
TEN = os.path.splitext(os.path.basename(MD))[0]
_, chung, *cac_bai = re.split(r"^# ", open(MD, encoding="utf-8").read(), flags=re.M)     # chung: tieu de, loi dan
bai = []
for doan in cac_bai:
    dau, than = doan.split("\n", 1)
    ten, nhan = dau.split(" · ")                          # "tr. 3" (trang de) hoac "3 điểm"
    tr = int(nhan[4:]) if nhan.startswith("tr. ") else 0
    bai.append((tr, ten, r"đề: tr.\,%d" % tr if tr else nhan, re.sub(r"\n---\s*$", "\n", than.rstrip() + "\n")))
bai.sort(key=lambda b: b[0])                              # dung thu tu trong de

ra = [DAU.replace("@TEN@", TL["ten"]).replace("@DAU@", TL["dau"]).replace("@PHAI@", "" if "lien" in TL else r"\tenbai"), r"{\centering{\LARGE\bfseries %s}\par}" % TL["ten"], ""]
if TL["mo_dau"]:
    ra += [chu(TL["mo_dau"]), "",
           r"\renewcommand{\arraystretch}{1.25}\begin{tabular}{@{}llr@{}}\hline \textbf{Bài}&\textbf{Dạng}&\textbf{Trang}\\\hline"]
    for k, (_, ten, _, than) in enumerate(bai):
        dang = re.search(r"\*\*Dạng:\*\* (.+?)\. \*\*Học", than).group(1)
        ra.append(r"\hyperref[b%d]{%s}&%s&\pageref{b%d}\\" % (k, ten, chu(dang), k))
    ra.append(r"\hline\end{tabular}\par\vspace{6mm}")
else:
    ra += than_bai(chung.split("\n", 1)[1])
for k, (_, ten, nhan, than) in enumerate(bai):
    b = r"\Bai{%s}{%s}{b%d}" % (ten, nhan, k)
    lien = ten in TL["lien"] if "lien" in TL else k == 0
    ra.append(r"{\let\clearpage\relax\par\vspace{%dmm}" % (4 if "lien" in TL else 0) + b + "}" if lien else b)
    if ten in TL["sau"]:
        ra.append(TL["sau"][ten])
    than, nguon = than.rsplit("**Nguồn:**", 1)          # Question 3 (b) cung co chu "Nguồn:"
    nguon = re.split(r"\s*Số kiểm bằng", nguon.strip())[0]   # ten script chi can trong .md
    ra += than_bai(than)
    ra.append(r"{\footnotesize\color{black!60}" + chu("**Nguồn:** " + nguon) + r"\par}")
ra.append(r"\end{document}")

with open(os.path.join(tam, TEN + ".tex"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(ra))
for _ in range(2):                                        # lan 2 de co so trang o muc luc
    kq = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", TEN + ".tex"], cwd=tam,
                        capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    if kq is None or "Output written" not in kq:
        print((kq or "")[-2500:]); sys.exit(1)
for l in kq.splitlines():
    if re.match(r"(Overfull|Missing character|LaTeX Warning|Output written)", l):
        print(l)
shutil.copy(os.path.join(tam, TEN + ".pdf"), os.path.dirname(MD))
