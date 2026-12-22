# Giải 7 bài review HK261 (thầy Hiếu)

> **Đề:** [Review_Final_Thay_Hieu_261_de.pdf](../../Review_Final_Thay_Hieu_261_de.pdf). Lời giải viết gọn đúng như trình bày trong bài thi; chữ nghiêng là giải thích thêm, không cần chép.

# Ex1.4 · tr. 1

**Dạng:** nguồn – dây – tải (Câu 1 của đề). **Học trước:** file 01 mục 4.

**Đề:** $\tilde V_g=300$ V, $Z_g=50$ Ω, dây 50 Ω không tổn hao dài $l=0{,}15\lambda$, tải $Z_L=75$ Ω. *(Đề cho $P=\frac12\Re e[\tilde V\tilde I^*]$ nên 300 V là biên độ đỉnh.)*

![Mạch Ex1.4](../hinh/ex14-mach.png)

## (a) $Z_{in}$ tại đầu dây phía nguồn

$\beta l=360^\circ\times0{,}15=54^\circ$, $\quad\tan54^\circ=1{,}3764$

$Z_{in}=Z_0\dfrac{Z_L+jZ_0\tan\beta l}{Z_0+jZ_L\tan\beta l}=50\,\dfrac{75+j68{,}82}{50+j103{,}23}=$ **41,25 − j16,35 Ω**

## (b) $\tilde I_i$, $\tilde V_i$

*Thay cả dây lẫn tải bằng $Z_{in}$, mạch chỉ còn nguồn nối tiếp $Z_g$ và $Z_{in}$.*

$\tilde I_i=\dfrac{\tilde V_g}{Z_g+Z_{in}}=\dfrac{300}{91{,}25-j16{,}35}=$ **3,24∠10,16° A**

$\tilde V_i=\tilde I_iZ_{in}=(3{,}236\angle10{,}16^\circ)(44{,}37\angle{-21{,}62^\circ})=$ **143,6∠−11,46° V**

## (c) Công suất vào dây

$P_{in}=\frac12\Re e[\tilde V_i\tilde I_i^*]=\frac12|\tilde I_i|^2\,\Re e[Z_{in}]=\frac12(3{,}236)^2(41{,}25)=$ **216 W**

## (d) $\tilde V_L$, $\tilde I_L$, $P_L$; so sánh $P_{in}$ với $P_L$

$\Gamma_L=\dfrac{Z_L-Z_0}{Z_L+Z_0}=\dfrac{75-50}{75+50}=0{,}2$

$V^+=\dfrac{\tilde V_i}{1\angle\beta l+\Gamma_L\angle{-\beta l}}=\dfrac{143{,}6\angle{-11{,}46^\circ}}{1\angle54^\circ+0{,}2\angle{-54^\circ}}=\dfrac{143{,}6\angle{-11{,}46^\circ}}{0{,}9573\angle42{,}54^\circ}=150\angle{-54^\circ}$ V *(sóng tới tại tải)*

$\tilde V_L=V^+(1+\Gamma_L)=150\angle{-54^\circ}\times1{,}2=$ **180∠−54° V**

$\tilde I_L=\dfrac{V^+(1-\Gamma_L)}{Z_0}=\dfrac{150\angle{-54^\circ}\times0{,}8}{50}=$ **2,4∠−54° A**

$P_L=\frac12\Re e[\tilde V_L\tilde I_L^*]=\frac12(180)(2{,}4)=$ **216 W**

**So sánh:** $P_{in}=P_L=216$ W, vì dây không tổn hao: công suất đi vào đầu dây ra hết ở tải.

*Kiểm nhanh $V^+$: $Z_g=Z_0$ nên $V^+=\frac{V_g}{2}\angle{-\beta l}=150\angle{-54^\circ}$ V. Khớp.*

## (e) $P_g$, công suất trên $Z_g$; bảo toàn công suất

$P_g=\frac12\Re e[\tilde V_g\tilde I_i^*]=\frac12(300)(3{,}236)\cos10{,}16^\circ=$ **477,8 W**

$P_{Z_g}=\frac12|\tilde I_i|^2Z_g=\frac12(3{,}236)^2(50)=$ **261,8 W**

**Bảo toàn công suất:** $P_{Z_g}+P_{in}=261{,}8+216=477{,}8$ W $=P_g$. Thỏa.

## Bẫy của bài này

- Máy để chế độ radian khi bấm $\tan54$.
- Lấy $\tilde V_i$ làm $V^+$, hoặc quên góc −54° của $\tilde V_L$, $\tilde I_L$.
- Tính $P_{in}=\frac12|\tilde V_i||\tilde I_i|$: thiếu $\cos$ vì $Z_{in}$ là số phức. Dùng $\frac12|\tilde I_i|^2\,\Re e[Z_{in}]$ cho chắc.
- Quên số ½ (300 V là biên độ đỉnh).

**Nguồn:** review tr. 1 (ảnh gốc tr. 2). Công thức: file 01 mục 2, 4. Số kiểm bằng `hinh/src/check_review.py` (giải lại bằng ma trận ABCD của đoạn dây).

---

# Ex3.1 · tr. 2

**Dạng:** cho [S], tìm điện trở (Câu 2 của đề). **Học trước:** 03b mục 2, 3.

**Đề:** tìm các tham số S và các điện trở $R_1$, $R_2$, $R_3$ của mạng suy hao 3 dB hình T, đặt trong đường truyền $Z_0=50$ Ω.

![Mạng T, cổng 2 nối tải phối hợp](../hinh/review-ex31.png)

## Bước 1. Các tham số S *(dịch chữ "suy hao 3 dB" ra S)*

- Bộ suy hao phải phối hợp ở cả hai cổng: $S_{11}=S_{22}=0$.
- Suy hao 3 dB: công suất ra bằng nửa công suất vào, $|S_{21}|^2=\frac12$ ⇒ $S_{21}=\frac1{\sqrt2}=0{,}707$ *(chỉ có điện trở nên không lệch pha, lấy số dương)*.
- Mạch chỉ có điện trở nên thuận nghịch: $S_{12}=S_{21}$.

$$[S]=\frac1{\sqrt2}\begin{bmatrix}0&1\\1&0\end{bmatrix}$$

## Bước 2. Các điện trở

Hai cổng như nhau ⇒ $R_1=R_2=R$. Kích ở cổng 1, cổng 2 nối tải $Z_0$.

**Từ $S_{11}=0$:** $Z_{in}=R+R_3\parallel(R+Z_0)=Z_0$ ⇒ $R_3\parallel(R+Z_0)=Z_0-R$ (1)

**Từ $S_{21}$:** cổng 1 phối hợp nên $S_{21}=\dfrac{V_2}{V_1}$. Chia áp hai lần:

$V_m=V_1\dfrac{R_3\parallel(R+Z_0)}{Z_{in}}=V_1\dfrac{Z_0-R}{Z_0}$, $\quad V_2=V_m\dfrac{Z_0}{R+Z_0}$

⇒ $S_{21}=\dfrac{Z_0-R}{Z_0+R}=\dfrac1{\sqrt2}$ (2)

**Giải (2):** $R=Z_0\dfrac{1-S_{21}}{1+S_{21}}=50\,\dfrac{1-0{,}7071}{1+0{,}7071}$ ⇒ **$R_1=R_2=8{,}58$ Ω**

**Thay vào (1):** $\dfrac1{R_3}=\dfrac1{Z_0-R}-\dfrac1{Z_0+R}=\dfrac1{41{,}42}-\dfrac1{58{,}58}=0{,}00707$ ⇒ **$R_3=141{,}4$ Ω**

*Kiểm: $141{,}4\parallel58{,}58=41{,}42$ Ω; cộng 8,58 được đúng 50 Ω.*

*Slide chung Ch3 tr. 16 ghi 8,56 Ω và 141,8 Ω cho cùng mạch này; lệch nhỏ do làm tròn, cả hai đều được chấp nhận là 3 dB.*

## Bẫy của bài này

- Lấy $S_{21}=\frac12$. 3 dB là **công suất** còn một nửa, nên $S_{21}=\frac1{\sqrt2}$; $S_{21}=\frac12$ là 6 dB.
- Quên nối tải $Z_0$ ở cổng 2 khi tính $Z_{in}$.
- Quên $R_2$ khi chia áp từ $V_m$ ra $V_2$.

**Nguồn:** review tr. 2 (ảnh gốc tr. 4); slide chung Ch3 tr. PDF 16 (Example 3). Số kiểm bằng `hinh/src/check_review.py` (giải mạch ra lại đúng [S]); hình: `hinh/src/fig_review.py`.

---

# Question 2 · tr. 2

**Dạng:** nhánh rẽ + dây λ/4 (Câu 1 của đề). **Học trước:** file 01 mục 4, 6; 01b.

**Đề:** $V_s=12$ V (đỉnh), $R_s=50$ Ω. Tại A: điện trở 100 Ω xuống đất. Từ A tới B: dây không tổn hao $Z_c=50$ Ω, dài λ/4. Tại B: điện trở 150 Ω xuống đất.

![Mạch Question 2](../hinh/review-q2.png)

## (a) $\Gamma_L$ tại B

$\Gamma_L=\dfrac{Z_L-Z_c}{Z_L+Z_c}=\dfrac{150-50}{150+50}=$ **0,5**

## (b) $Z_{in}$ nhìn vào dây tại A

$\beta\ell=90^\circ$ ⇒ $Z_{in}=\dfrac{Z_c^2}{Z_L}=\dfrac{50^2}{150}=$ **16,67 Ω** *(chưa gồm điện trở 100 Ω)*

## (c) $V_A$, $V_B$

Tại A, điện trở 100 Ω song song với $Z_{in}$: $\;Z_A=100\parallel16{,}67=14{,}29$ Ω

$V_A=V_s\dfrac{Z_A}{R_s+Z_A}=12\,\dfrac{14{,}29}{50+14{,}29}=$ **2,667∠0° V**

$V^+=\dfrac{V_A}{1\angle\beta\ell+\Gamma_L\angle{-\beta\ell}}=\dfrac{2{,}667}{1\angle90^\circ+0{,}5\angle{-90^\circ}}=\dfrac{2{,}667}{0{,}5\angle90^\circ}=5{,}333\angle{-90^\circ}$ V

$V_B=V^+(1+\Gamma_L)=5{,}333\angle{-90^\circ}\times1{,}5=$ **8∠−90° V**

*Kiểm bằng lối tắt λ/4: $I_i=\frac{V_A}{Z_{in}}=0{,}16$ A, $V_B=-jZ_cI_i=-j(50)(0{,}16)=8\angle{-90^\circ}$ V.*

## (d) $P_{100\Omega}$, $P_{150\Omega}$

$P_{100\Omega}=\dfrac{|V_A|^2}{2\cdot100}=\dfrac{2{,}667^2}{200}=$ **35,6 mW**

$P_{150\Omega}=\dfrac{|V_B|^2}{2\cdot150}=\dfrac{8^2}{300}=$ **213,3 mW**

*Kiểm: công suất vào dây tại A là $\frac12V_AI_i=\frac12(2{,}667)(0{,}16)=213{,}3$ mW, đúng bằng $P_{150\Omega}$ vì dây không tổn hao.*

## (e) Thêm $C=2$ pF song song với 150 Ω tại B *(đề hỏi định tính)*

1. Dẫn nạp tại B có thêm phần dung: $Y_B=\frac1{150}+j\omega C$.
2. Qua dây λ/4: $Z_{in}=\dfrac{Z_c^2}{Z_B}=Z_c^2Y_B=16{,}67+jX$, với $X=Z_c^2\,\omega C>0$ *(tụ song song ở B thành cảm nối tiếp ở A)*.
3. Thevenin nguồn nhìn từ A: $12\cdot\frac{100}{150}=8$ V, nội trở $50\parallel100=33{,}33$ Ω. Dòng vào dây:
$$I_i=\frac{8}{33{,}33+16{,}67+jX}=\frac{8}{50+jX}$$
Có thêm $X$ nên $|I_i|$ giảm và trễ pha.
4. Dây λ/4: $V_B=-jZ_cI_i$ ⇒ $|V_B|=\dfrac{400}{\sqrt{50^2+X^2}}<8$ V.

**Kết luận:** $|V_B|$ **giảm**, pha **trễ thêm** (quá −90°). $P_{150\Omega}=\frac{|V_B|^2}{300}$ cũng **giảm** *(theo bình phương của $|V_B|$)*. Tần số càng cao thì giảm càng nhiều.

## Bẫy của bài này

- Coi 16,67 Ω là toàn bộ tải nguồn thấy, quên 100 Ω song song tại A.
- Tính $P_{100\Omega}$ bằng $V_B$, hoặc $P_{150\Omega}$ bằng $V_A$.
- Quên số 2 ở mẫu của công suất (12 V là biên độ đỉnh).
- Ở (e) nói "tụ không tiêu thụ công suất nên $P_{150\Omega}$ không đổi". Tụ làm $V_B$ đổi, nên $P_{150\Omega}$ đổi theo.

**Nguồn:** review tr. 2 (ảnh gốc tr. 5). Công thức: file 01 mục 2, 4, 6. Số kiểm bằng `hinh/src/check_review.py` (giải cả mạch tại hai nút A, B; ý (e) thử từ 0,1 đến 10 GHz); hình: `hinh/src/fig_review.py`.

---

# Question 5 · tr. 3

**Dạng:** ổn định, $\Gamma_{in}$, $G_T$ (Câu 3 của đề). **Học trước:** 04a, 04b.

**Đề:** FET cực S chung ở 4,0 GHz, nguồn $Z_S=50$ Ω, tải $Z_L=100+j50$ Ω, chuẩn $Z_0=50$ Ω:
$S_{11}=0{,}60\angle{-130^\circ}$, $S_{21}=3{,}20\angle45^\circ$, $S_{12}=0{,}08\angle30^\circ$, $S_{22}=0{,}45\angle{-75^\circ}$.

![Question 5: hướng nhìn của từng hệ số phản xạ](../hinh/review-q5.png)

## (a) $K$, $|\Delta|$, ổn định

$S_{11}S_{22}=0{,}27\angle155^\circ=-0{,}2447+j0{,}1141$, $\quad S_{12}S_{21}=0{,}256\angle75^\circ=0{,}0663+j0{,}2473$

$\Delta=S_{11}S_{22}-S_{12}S_{21}=-0{,}3110-j0{,}1332=0{,}338\angle{-156{,}8^\circ}$ ⇒ $|\Delta|=$ **0,338**

$K=\dfrac{1-|S_{11}|^2-|S_{22}|^2+|\Delta|^2}{2|S_{12}S_{21}|}=\dfrac{1-0{,}36-0{,}2025+0{,}1144}{2(0{,}256)}=\dfrac{0{,}5519}{0{,}512}=$ **1,078**

$K>1$ và $|\Delta|<1$ ⇒ transistor **ổn định vô điều kiện** (unconditionally stable) ở 4,0 GHz.

## (b) $\Gamma_L$ và $\Gamma_{in}$

$\Gamma_L=\dfrac{Z_L-Z_0}{Z_L+Z_0}=\dfrac{50+j50}{150+j50}=0{,}4+j0{,}2=$ **0,447∠26,6°**

$1-S_{22}\Gamma_L=1-0{,}2012\angle{-48{,}43^\circ}=0{,}8665+j0{,}1506=0{,}8795\angle9{,}86^\circ$

$\Gamma_{in}=S_{11}+\dfrac{S_{12}S_{21}\Gamma_L}{1-S_{22}\Gamma_L}=0{,}60\angle{-130^\circ}+\dfrac{0{,}1145\angle101{,}57^\circ}{0{,}8795\angle9{,}86^\circ}=0{,}60\angle{-130^\circ}+0{,}1302\angle91{,}71^\circ$

$\Gamma_{in}=-0{,}3896-j0{,}3295=$ **0,510∠−139,8°**

*Khác $S_{11}$ vì tải không phối hợp: sóng dội từ tải lọt ngược về ngõ vào qua $S_{12}$.*

## (c) $G_T$, so với $G_{TU}$

$Z_S=50$ Ω ⇒ $\Gamma_S=0$.

$G_T=\dfrac{1-|\Gamma_S|^2}{|1-\Gamma_S\Gamma_{in}|^2}\,|S_{21}|^2\,\dfrac{1-|\Gamma_L|^2}{|1-S_{22}\Gamma_L|^2}=1\times3{,}2^2\times\dfrac{1-0{,}2}{0{,}8795^2}=10{,}24\times1{,}034=10{,}59$

$G_T=10\log10{,}59=$ **10,25 dB**

$G_{TU}$ *(đơn hướng: coi $S_{12}=0$, thay $\Gamma_{in}$ bằng $S_{11}$)*:

$G_{TU}=\dfrac{1-|\Gamma_S|^2}{|1-S_{11}\Gamma_S|^2}\,|S_{21}|^2\,\dfrac{1-|\Gamma_L|^2}{|1-S_{22}\Gamma_L|^2}=1\times10{,}24\times1{,}034=$ **10,59 (10,25 dB)**

**So sánh:** $G_T=G_{TU}$. Hai công thức chỉ khác nhau ở thừa số chứa $\Gamma_S$; nguồn phối hợp ($\Gamma_S=0$) nên thừa số này đều bằng 1. *Bằng nhau là nhờ $\Gamma_S=0$, không phải vì $S_{12}$ nhỏ. Nếu nguồn khác 50 Ω thì hai giá trị khác nhau.*

## Bẫy của bài này

- Thứ tự trong đề là $S_{21}$ rồi mới tới $S_{12}$. Đảo hai số thì K và $\Delta$ vẫn đúng, nhưng $G_T$ sai hẳn.
- Trừ hai số phức ở dạng góc. $\Delta$ và $1-S_{22}\Gamma_L$ phải trừ ở dạng $a+jb$.
- Quên bình phương mẫu $|1-S_{22}\Gamma_L|^2$.
- Kết luận ổn định mà chỉ xét K. Phải ghi đủ **hai** điều kiện $K>1$ và $|\Delta|<1$.

**Nguồn:** review tr. 3 (ảnh gốc tr. 6). Công thức: 04a, 04b. Số kiểm bằng `hinh/src/check_review.py` (giải lại bằng sóng a, b); hình: `hinh/src/fig_review.py`.

---

# Câu 1 (S Matrix) · tr. 5

**Dạng:** Wilkinson, tải không phối hợp, nối thêm dây vào một cổng (Câu 2 của đề). **Học trước:** 03c.

**Đề:** Wilkinson lý tưởng, $Z_0=50$ Ω, $[S]=\dfrac{-j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}$. Sóng tới P1 mang 2 mW, nguồn phối hợp. Tải $Z_{L2}=50+j25$ Ω, $Z_{L3}=50-j25$ Ω.

![Câu 1: sóng đi, sóng dội và dây λ/2 ở P1](../hinh/s-2-wilkinson-bai-mau.png)

## (a) $\Gamma_2$, $\Gamma_3$ và công suất phản xạ về P1

$\Gamma_2=\dfrac{Z_{L2}-Z_0}{Z_{L2}+Z_0}=\dfrac{j25}{100+j25}=0{,}0588+j0{,}2353=$ **0,2425∠76,0°**

$\Gamma_3=\dfrac{Z_{L3}-Z_0}{Z_{L3}+Z_0}=\dfrac{-j25}{100-j25}=0{,}0588-j0{,}2353=$ **0,2425∠−76,0°**

Lượt đi: $b_2=S_{21}a_1$, $\;b_3=S_{31}a_1$ *(sóng từ P1 ra hai tải)*

Tải dội lại: $a_2=\Gamma_2b_2$, $\;a_3=\Gamma_3b_3$

Lượt về: $b_1=S_{12}a_2+S_{13}a_3$ *($S_{11}=0$)*

*Chỉ cần một lượt đi, một lượt về, vì $S_{22}=S_{33}=S_{23}=S_{32}=0$: sóng dội từ tải chỉ ra được P1.*

$\Gamma_{in}=\dfrac{b_1}{a_1}=S_{12}\Gamma_2S_{21}+S_{13}\Gamma_3S_{31}=\left(\dfrac{-j}{\sqrt2}\right)^2(\Gamma_2+\Gamma_3)=-\dfrac{\Gamma_2+\Gamma_3}{2}=-0{,}0588$

$P_{px}=|\Gamma_{in}|^2\,P_{\text{tới}}=0{,}0588^2\times2=0{,}00692$ mW $=$ **6,92 µW**

## (b) Thêm dây 50 Ω dài $\lambda/2$ vào P1

$\theta_1=\beta L=\dfrac{2\pi}{\lambda}\cdot\dfrac{\lambda}{2}=180^\circ$, $\;\theta_2=\theta_3=0$. Dùng $S'_{ij}=S_{ij}\,e^{-j(\theta_i+\theta_j)}$:

- $S'_{11}=S_{11}\,e^{-j360^\circ}=0$
- $S'_{12}=S'_{21}=S'_{13}=S'_{31}=\dfrac{-j}{\sqrt2}\,e^{-j180^\circ}=\dfrac{+j}{\sqrt2}$
- $S'_{22}=S'_{33}=S'_{23}=S'_{32}=0$ *(P2, P3 không thêm dây nên giữ nguyên)*

$$[S']=\frac{+j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}=-[S]$$

**Cách ly P2–P3 không đổi:** $S'_{23}=S'_{32}=0$ như cũ. Dây mắc ở P1, không nằm trên đường giữa P2 và P3; dây cùng $Z_0$ và không tổn hao nên chỉ quay pha, không đổi độ lớn của tham số S nào.

## Bẫy của bài này

- Cộng công suất dội của hai tải. Hai sóng cùng ra **một** cổng P1 nên phải cộng số phức $\Gamma_2+\Gamma_3$ trước, rồi mới bình phương độ lớn.
- Quên lượt về: sóng dội còn phải nhân $S_{12}$, $S_{13}$ mới tới P1.
- Nhân sai pha ở (b): $S_{21}$ đi qua dây một lần nên nhân $-1$; $S_{11}$ đi qua dây hai lần nên nhân $+1$.

**Nguồn:** review tr. 5 (ảnh gốc tr. 8). Công thức: 03c. Số kiểm bằng `hinh/src/check_review.py` (giải lại bằng sóng a, b và bằng mạch Wilkinson thật có thêm dây λ/2).

---

# Question 3 · tr. 4

**Dạng:** khuếch đại từ file .s2p, đủ 4 ý (Câu 3 của đề). **Học trước:** 04a (đọc .s2p), 04b (K, Δ), 04c ($\Gamma_{MS}$, $\Gamma_{ML}$), 04d (mạch phối hợp), 04e (NF).

**Đề:** MOSFET cực S chung ở 3,0 GHz, nguồn 50 Ω, tải 50 Ω.
- $S_{11}=0{,}460\angle{-142^\circ}$, $S_{21}=3{,}850\angle31{,}5^\circ$, $S_{12}=0{,}108\angle27^\circ$, $S_{22}=0{,}275\angle{-86{,}5^\circ}$
- $F_{min}=0{,}58$ dB, $\Gamma_{opt}=0{,}380\angle122^\circ$, $R_n/50=0{,}055$

## (a) Ý nghĩa dòng `# GHz S MA R 50` và các cột

- `#`: dòng khai báo cách đọc số liệu. `GHz`: đơn vị tần số. `S`: số liệu là tham số tán xạ. `MA`: ghi dạng mô-đun và góc (độ). `R 50`: trở kháng chuẩn $Z_0=50$ Ω.
- **Bảng S:** tần số, rồi $S_{11}$, $S_{21}$, $S_{12}$, $S_{22}$, mỗi hệ số hai cột MAG, ANG.
  - $S_{11}$, $S_{22}$: hệ số phản xạ ngõ vào (G), ngõ ra (D) khi cổng kia nối 50 Ω.
  - $S_{21}$: hệ số truyền thuận (khuếch đại). $S_{12}$: hệ số truyền ngược (hồi tiếp).
- **Bảng nhiễu:** tần số; $F_{min}$ hệ số nhiễu nhỏ nhất (dB); Gamma_opt là $\Gamma_{opt}$, giá trị $\Gamma_S$ để đạt $F_{min}$; $R_n/50$ điện trở nhiễu chuẩn hóa.

## (b) $\Gamma_S$, $\Gamma_L$ để độ lợi tối đa

**Ổn định:**

$\Delta=S_{11}S_{22}-S_{12}S_{21}=0{,}1265\angle131{,}5^\circ-0{,}4158\angle58{,}5^\circ=-0{,}3011-j0{,}2598=0{,}398\angle{-139{,}2^\circ}$

$K=\dfrac{1-|S_{11}|^2-|S_{22}|^2+|\Delta|^2}{2|S_{12}S_{21}|}=\dfrac{0{,}8709}{0{,}8316}=1{,}047$

$K>1$ và $|\Delta|<1$ ⇒ ổn định vô điều kiện ⇒ dùng được phối hợp liên hợp đồng thời (simultaneous conjugate match): $\Gamma_S=\Gamma_{MS}$, $\Gamma_L=\Gamma_{ML}$.

*Không dùng xấp xỉ đơn hướng vì $S_{12}\ne0$: cách trên cho kết quả chính xác, không cần xấp xỉ.*

**Nguồn:**

$B_1=1+|S_{11}|^2-|S_{22}|^2-|\Delta|^2=0{,}9778$, $\quad C_1=S_{11}-\Delta S_{22}^*=0{,}4715\angle{-155{,}41^\circ}$

$\Gamma_S=\Gamma_{MS}=\dfrac{B_1-\sqrt{B_1^2-4|C_1|^2}}{2C_1}=\dfrac{0{,}9778-0{,}2587}{2(0{,}4715)\angle{-155{,}41^\circ}}=$ **0,763∠155,4°**

**Tải:**

$B_2=1+|S_{22}|^2-|S_{11}|^2-|\Delta|^2=0{,}7059$, $\quad C_2=S_{22}-\Delta S_{11}^*=0{,}3284\angle{-120{,}35^\circ}$

$\Gamma_L=\Gamma_{ML}=\dfrac{B_2-\sqrt{B_2^2-4|C_2|^2}}{2C_2}=\dfrac{0{,}7059-0{,}2587}{2(0{,}3284)\angle{-120{,}35^\circ}}=$ **0,681∠120,4°**

*Kiểm: hai căn phải bằng nhau (0,2587); $\Gamma_{in}(\Gamma_{ML})=0{,}763\angle{-155{,}4^\circ}=\Gamma_{MS}^*$.*

## (c) Net_G bằng L, C; Net_D bằng dây + stub hở

*Cách tải ảo (04d): thay transistor bằng $\Gamma_{MS}^*$ (ngõ vào), $\Gamma_{ML}^*$ (ngõ ra), rồi phối hợp về tâm như chương 2 (02b, 02c).*

![Question 3(c): quỹ đạo Smith và sơ đồ](../hinh/review-q3.png)

**Net_G (L, C)**

① Tải ảo $\Gamma_{MS}^*=0{,}763\angle{-155{,}4^\circ}$ ⇒ $z=0{,}141-j0{,}214$ *($y=2{,}149+j3{,}260$ có $g>1$ nên không đặt phần tử song song trước được; phải bắt đầu bằng phần tử nối tiếp)*

② Nối tiếp, đi trên vòng $r=0{,}141$ tới vòng ảnh của $g=1$: $z=0{,}141+j0{,}348$ ⇒ $x=0{,}348-(-0{,}214)=+0{,}562$

③ Đối xứng qua tâm: $y=1-j2{,}469$

④ Song song, đi trên vòng $g=1$ về tâm: $b=+2{,}469$

Đổi ra linh kiện, $\omega=2\pi\cdot3\cdot10^9=1{,}885\cdot10^{10}$ rad/s:

$L=\dfrac{x\cdot50}{\omega}=\dfrac{28{,}09}{1{,}885\cdot10^{10}}=$ **1,49 nH** (nối tiếp, sát cực G)

$C=\dfrac{b/50}{\omega}=\dfrac{0{,}04937}{1{,}885\cdot10^{10}}=$ **2,62 pF** (song song, phía nguồn)

*Nghiệm còn lại cũng đúng: ② $z=0{,}141-j0{,}348$, $x=-0{,}134$, $b=-2{,}469$ ⇒ tụ 7,91 pF nối tiếp sát cực G, cuộn 1,07 nH song song phía nguồn.*

**Net_D (dây + stub hở, 50 Ω)**

① Tải ảo $\Gamma_{ML}^*=0{,}681\angle{-120{,}4^\circ}$ ⇒ $z=0{,}249-j0{,}546$ (WTG 0,417)

② Đối xứng qua tâm: $y=0{,}692+j1{,}515$ (WTG 0,167)

③ Quay thuận kim đồng hồ tới vòng $g=1$: $y=1-j1{,}859$ (WTG 0,315) ⇒ $d=0{,}3154-0{,}1672=$ **0,148λ** (sát cực D)

④ Stub thêm $+j1{,}859$ để về tâm; stub hở đo từ WTG 0 tới điểm $+j1{,}859$ (WTG 0,171) ⇒ $l=$ **0,171λ** (song song, phía $R_L$)

*Nghiệm còn lại: $d=0{,}017\lambda$ tới $1+j1{,}859$, stub hở $0{,}329\lambda$. Chọn nghiệm trên vì stub ngắn hơn λ/4.*

**Sơ đồ:** nguồn 50 Ω → C 2,62 pF song song → L 1,49 nH nối tiếp → G; D → dây 0,148λ → stub hở 0,171λ song song → $R_L$ 50 Ω (vẽ như hình trên).

## (d) NF khi độ lợi tối đa, so với $F_{min}$

$F_{min}=10^{0{,}58/10}=1{,}1429$, $\quad\Gamma_S=\Gamma_{MS}=0{,}763\angle155{,}4^\circ$

$F=F_{min}+\dfrac{4r_n|\Gamma_S-\Gamma_{opt}|^2}{(1-|\Gamma_S|^2)|1+\Gamma_{opt}|^2}=1{,}1429+\dfrac{4(0{,}055)(0{,}2422)}{(0{,}4184)(0{,}7417)}=1{,}3146$

$NF=10\log1{,}3146=$ **1,19 dB**

**So sánh:** lớn hơn $F_{min}=0{,}58$ dB khoảng **0,61 dB**, vì mạch chọn $\Gamma_S=\Gamma_{MS}$ (cho độ lợi) chứ không phải $\Gamma_{opt}$ (cho nhiễu). Muốn đạt 0,58 dB phải thiết kế Net_G để $\Gamma_S=\Gamma_{opt}=0{,}380\angle122^\circ$, khi đó độ lợi giảm.

## Bẫy của bài này

- Cột $S_{21}$ đứng **trước** $S_{12}$ trong bảng.
- Quên liên hợp: tải ảo là $\Gamma_{MS}^*$, $\Gamma_{ML}^*$ (giữ mô-đun, đổi dấu góc).
- Đặt ngược thứ tự: phần tử đầu tiên tính từ tải ảo (L, đoạn dây d) phải nằm **sát transistor**.
- Đổi L, C quên nhân 50 cho x, chia 50 cho b.
- Ý (d): thay thẳng 0,58 dB vào công thức F (phải đổi ra 1,1429), hoặc chia $R_n/50=0{,}055$ cho 50 thêm lần nữa (số này đã là $r_n$).

**Nguồn:** review tr. 4 (ảnh gốc tr. 7; ảnh gốc in dính "MAR 50"). Phương pháp: 04a–04e. Số kiểm bằng `hinh/src/check_review.py` (đi xuôi từ 50 Ω qua linh kiện, ra đúng $\Gamma_{MS}$, $\Gamma_{ML}$); hình: `hinh/src/fig_review_q3.py`.
