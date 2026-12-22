# Đáp án đề thi thử 01

> Chỉ mở sau khi đã làm xong và ghi giờ kết thúc. Lời giải viết gọn như trình bày trong bài thi; *chữ nghiêng* là giải thích thêm, không cần chép. Số trong ngoặc vuông ở cuối dòng là điểm của bước đó (thang điểm tự đặt).

## Đáp số và thang điểm

| Ý | Điểm | Đáp số | Sai thì xem (tờ FINAL) |
|---|---|---|---|
| 1a | 1 | $\Gamma_B=1/3$; VSWR = 2; $Z_A=75$ Ω; $Z_{in}=33{,}3$ Ω | mục 2, 4A |
| 1b | 1,5 | $V_{in}=4\angle0^\circ$ V; $V_A=6\angle{-90^\circ}$ V; $V_B=6\angle90^\circ$ V; $P_A=P_B=120$ mW; $P_{in}=240$ mW | mục 3, 4A, 4B |
| 1c | 0,5 | balun; ở $2f_0$ không dùng được | mục 4B |
| 2a | 1 | $S_{22}=0$, $S_{12}=-j/\sqrt2$, $S_{23}=0$; thuận nghịch, có tổn hao | mục 10 |
| 2b | 1 | cùng pha: $2{,}83\angle{-90^\circ}$ V, 80 mW; ngược pha: 0 V, 0 mW; mất trên điện trở 100 Ω | mục 10, 11A, 14 |
| 2c | 1 | $S'_{13}=S'_{31}=-1/\sqrt2$, các hệ số khác giữ nguyên; $P_L=40$ mW | mục 13 |
| 3a | 0,5 | xem lời giải | mục 15 |
| 3b | 1 | $K=1{,}397$; $\vert\Delta\vert=0{,}439$; $\Gamma_S=0{,}638\angle144{,}9^\circ$; $\Gamma_L=0{,}597\angle44{,}1^\circ$ | mục 17A |
| 3c | 1,5 | Net_G: dây 0,119λ + stub hở 0,164λ; Net_D: L = 4,00 nH song song, C = 0,848 pF nối tiếp | mục 18, 7A, 8A |
| 3d | 1 | $G_T=14{,}6$ dB (hơn 3,6 dB); NF = 1,36 dB (cao hơn 0,64 dB) | mục 17A, 19 |

*Ý (c) của Câu 3 có nhiều nghiệm đúng, xem dòng "Nghiệm còn lại". Đọc trên giấy Smith lệch khoảng 0,005λ hoặc 3 % so với đáp số vẫn tính là đúng.*

# Câu 1 · 3 điểm

**Dạng:** nguồn – hai đoạn dây – hai tải, cùng kiểu mạch cáp với HK242 C1. **Học trước:** file 01 mục 4, 6; 01b.

![Câu 1: trở kháng và điện áp tại từng điểm](../hinh/thi-thu-01-c1.png)

## (a) $\Gamma_B$, VSWR, $Z_A$, $Z_{in}$

$\Gamma_B=\dfrac{R_B-Z_2}{R_B+Z_2}=\dfrac{150-75}{150+75}=$ **1/3 = 0,333** [0,25]

VSWR $=\dfrac{1+|\Gamma_B|}{1-|\Gamma_B|}=\dfrac{1{,}333}{0{,}667}=$ **2** [0,25]

Cáp 2 dài λ/2 nên lặp lại trở kháng: từ A nhìn vào cáp 2 thấy $R_B=150$ Ω.

$Z_A=R_A\parallel150=150\parallel150=$ **75 Ω** [0,25]

Cáp 1 dài λ/4: $\;Z_{in}=\dfrac{Z_1^2}{Z_A}=\dfrac{50^2}{75}=$ **33,3 Ω** [0,25]

## (b) Điện áp, công suất

$V_{in}=V_s\dfrac{Z_{in}}{R_s+Z_{in}}=10\,\dfrac{33{,}33}{83{,}33}=$ **4∠0° V** [0,25]

$\Gamma_A=\dfrac{Z_A-Z_1}{Z_A+Z_1}=\dfrac{75-50}{75+50}=0{,}2$ *(hệ số phản xạ ở cuối cáp 1)*

$V^+=\dfrac{V_{in}}{1\angle\beta l_1+\Gamma_A\angle{-\beta l_1}}=\dfrac{4}{1\angle90^\circ+0{,}2\angle{-90^\circ}}=\dfrac{4}{0{,}8\angle90^\circ}=5\angle{-90^\circ}$ V

$V_A=V^+(1+\Gamma_A)=5\angle{-90^\circ}\times1{,}2=$ **6∠−90° V** [0,5]

*Kiểm bằng lối tắt λ/4: $I_{in}=\frac{10}{83{,}33}=0{,}12$ A, $V_A=-jZ_1I_{in}=-j(50)(0{,}12)=6\angle{-90^\circ}$ V.*

Cáp 2 dài λ/2: điện áp giữ độ lớn, đổi dấu: $\;V_B=-V_A=$ **6∠+90° V** [0,25]

$P_A=\dfrac{|V_A|^2}{2R_A}=\dfrac{6^2}{300}=$ **120 mW**, $\quad P_B=\dfrac{|V_B|^2}{2R_B}=\dfrac{6^2}{300}=$ **120 mW** [0,25]

$P_{in}=\dfrac{|V_{in}|^2}{2Z_{in}}=\dfrac{4^2}{2(33{,}33)}=$ **240 mW** $=P_A+P_B$. Cáp không tổn hao nên công suất đi vào Input ra hết ở $R_A$ và $R_B$. [0,25]

## (c) Ứng dụng; khi tần số là $2f_0$

$V_A$ và $V_B$ cùng độ lớn, ngược pha 180° ⇒ mạch là **balun**: đổi tín hiệu không cân bằng (unbalance, một dây so với đất) thành cân bằng (balance), ví dụ để cấp cho anten dipole nối giữa A và B. [0,25]

Ở $2f_0$ bước sóng còn một nửa, cáp 2 dài đúng một λ ⇒ $V_B=+V_A$, hai điểm cùng pha, $V_A-V_B=0$ ⇒ **không còn là balun**. [0,25]

*Trả lời "chia đôi công suất ra hai tải ngược pha 180°" cũng đúng ý thứ nhất.*

## Bẫy của bài này

- Quên $R_A$ khi tính $Z_A$ (lấy 150 Ω), làm $Z_{in}$ ra 16,7 Ω.
- Tính $Z_{in}$ bằng $75^2/Z_A$. Đoạn λ/4 là **cáp 1**, phải dùng 50 Ω của nó.
- Dùng $\Gamma_B$ (của cáp 2) để tính $V^+$ trên cáp 1. Mỗi đoạn dây có $\Gamma$ và $V^+$ riêng.
- Quên dấu trừ của cáp λ/2, nên trả lời $V_B=V_A$ và không thấy balun.

**Nguồn:** tự soạn theo dạng HK242 C1 và Question 2 của review. Công thức: file 01 mục 2, 4, 6. Số kiểm bằng `hinh/src/check_thi_thu_01.py` (giải cả mạch tại Input, A, B, ở $f_0$ và $2f_0$); hình: `hinh/src/fig_thi_thu_01.py`.

# Câu 2 · 3 điểm

**Dạng:** Wilkinson dùng để gộp công suất, nối thêm dây vào một cửa. **Học trước:** 03a, 03c.

## (a) Ý nghĩa $S_{22}$, $S_{12}$, $S_{23}$; thuận nghịch, tổn hao

$S_{22}=0$: hệ số phản xạ tại P2 khi P1, P3 nối tải phối hợp. Bằng 0 nên P2 phối hợp, không có sóng dội. [0,25]

$S_{12}=\dfrac{-j}{\sqrt2}$: hệ số truyền từ P2 sang P1 khi P1, P3 nối tải phối hợp. $|S_{12}|^2=\frac12$: nửa công suất vào P2 ra được P1 (−3 dB), trễ pha 90°. [0,25]

$S_{23}=0$: hệ số truyền từ P3 sang P2 khi P1, P2 nối tải phối hợp. Bằng 0 nên P2 và P3 cách ly nhau. [0,25]

**Thuận nghịch:** có, vì $S_{ij}=S_{ji}$ (ma trận đối xứng). **Tổn hao:** có, vì cột 2 có $|S_{12}|^2+|S_{22}|^2+|S_{32}|^2=\frac12<1$. [0,25]

*Phần mất nằm trên điện trở $2Z_o$ giữa P2 và P3. Riêng cột 1 có tổng bằng 1: khi chia công suất từ P1 ra hai tải phối hợp thì không mất gì.*

## (b) Điện áp, công suất trên $R_L$

Nguồn có nội trở bằng $Z_o$ nên sóng tới bằng nửa điện áp hở mạch: $\;V_2^+=\dfrac{V_2}{2}=2$ V, $\;V_3^+=\dfrac{V_3}{2}=\pm2$ V [0,25]

$R_L$ phối hợp nên P1 chỉ có sóng ra: $\;V_L=V_1^-=S_{12}V_2^++S_{13}V_3^+=\dfrac{-j}{\sqrt2}\left(V_2^++V_3^+\right)$

**$V_3=4\angle0^\circ$ V (cùng pha):** $V_L=\dfrac{-j}{\sqrt2}(2+2)=$ **2,83∠−90° V**, $\;P_L=\dfrac{|V_L|^2}{2R_L}=\dfrac{8}{100}=$ **80 mW** [0,25]

*Mỗi nguồn cấp tối đa $\frac{4^2}{8\cdot50}=40$ mW, vậy cả hai nguồn ra hết ở tải.*

**$V_3=4\angle180^\circ$ V (ngược pha):** $V_L=\dfrac{-j}{\sqrt2}(2-2)=$ **0 V**, $\;P_L=$ **0** [0,25]

Khi đó cả 80 mW tiêu tán trên **điện trở $2Z_o=100$ Ω** giữa P2 và P3. *($S_{22}=S_{33}=S_{23}=0$ nên không có sóng nào dội về nguồn.)* [0,25]

## (c) Thêm dây 50 Ω dài λ/4 vào P3

$\theta_3=\beta l=\dfrac{2\pi}{\lambda}\cdot\dfrac{\lambda}{4}=90^\circ$, $\;\theta_1=\theta_2=0$. Dùng $S'_{ij}=S_{ij}\,e^{-j(\theta_i+\theta_j)}$: [0,25]

- $S'_{13}=S'_{31}=\dfrac{-j}{\sqrt2}\,e^{-j90^\circ}=-\dfrac1{\sqrt2}$
- $S'_{12}=S'_{21}=\dfrac{-j}{\sqrt2}$ *(P1, P2 không thêm dây nên giữ nguyên)*
- $S'_{11}=S'_{22}=S'_{33}=S'_{23}=S'_{32}=0$ [0,5]

$$[S']=\frac{-j}{\sqrt2}\begin{bmatrix}0&1&-j\\1&0&0\\-j&0&0\end{bmatrix}$$

$V_L=S'_{12}V_2^++S'_{13}V_3^+=\dfrac{-j}{\sqrt2}(2)-\dfrac1{\sqrt2}(2)=-1{,}414-j1{,}414=2\angle{-135^\circ}$ V

$P_L=\dfrac{|V_L|^2}{2R_L}=\dfrac{2^2}{100}=$ **40 mW** [0,25]

*Hai sóng tới P1 lệch pha 90° nên chỉ gộp được một nửa của 80 mW; 40 mW còn lại nằm trên điện trở 100 Ω.*

## Bẫy của bài này

- Lấy $V_2^+=4$ V. 4 V là điện áp hở mạch, nguồn phối hợp chỉ đưa ra sóng tới 2 V; quên chia 2 thì công suất sai 4 lần.
- Cộng công suất của hai nguồn. Hai sóng cùng ra **một** cửa P1 nên phải cộng điện áp (số phức) trước, rồi mới bình phương độ lớn.
- Trả lời "Wilkinson không tổn hao". Chỉ đúng khi chia từ P1 ra hai tải phối hợp; xét cả ma trận thì mạng có tổn hao.
- Ở (c) nhân $e^{-j180^\circ}$ cho $S_{13}$. Sóng P1–P3 đi qua đoạn dây **một** lần; chỉ $S_{33}$ mới đi hai lần.

**Nguồn:** tự soạn theo dạng HK242 C2 và Câu 1 (S Matrix) của review. Công thức: 03a, 03c. Số kiểm bằng `hinh/src/check_thi_thu_01.py` (giải lại bằng mạch Wilkinson thật có điện trở 100 Ω, hai nguồn và đoạn dây λ/4).

# Câu 3 · 4 điểm

**Dạng:** khuếch đại từ file .s2p, đủ 4 ý. **Học trước:** 04a (đọc .s2p), 04b (K, Δ), 04c ($\Gamma_{MS}$, $\Gamma_{ML}$), 04d (mạch phối hợp), 04e (NF).

**Hàng 2.4 GHz:** $S_{11}=0{,}602\angle{-130{,}5^\circ}$, $S_{21}=3{,}550\angle52{,}0^\circ$, $S_{12}=0{,}052\angle40{,}5^\circ$, $S_{22}=0{,}561\angle{-26{,}0^\circ}$; $F_{min}=0{,}72$ dB, $\Gamma_{opt}=0{,}420\angle96{,}0^\circ$, $R_n/50=0{,}130$.

## (a) Ý nghĩa các thành phần

- Dòng `!`: ghi chú, ở đây là loại linh kiện và điểm phân cực $V_{ds}$, $I_d$.
- Dòng `# GHz S MA R 50`: tần số tính bằng GHz, tham số S, ghi dạng mô-đun và góc (độ), trở kháng chuẩn 50 Ω.
- **Bảng S:** $S_{11}$, $S_{22}$ là hệ số phản xạ ngõ vào (G), ngõ ra (D); $S_{21}$ là hệ số truyền thuận (khuếch đại); $S_{12}$ là hệ số truyền ngược. Mỗi hệ số đo khi cổng kia nối 50 Ω.
- **Bảng nhiễu:** $F_{min}$ là hệ số nhiễu nhỏ nhất (dB); Gammaopt là $\Gamma_{opt}$, giá trị $\Gamma_S$ để đạt $F_{min}$; $R_n/50$ là điện trở nhiễu chuẩn hóa. [0,5]

## (b) Ổn định; $\Gamma_S$, $\Gamma_L$ để $G_T$ tối đa

$\Delta=S_{11}S_{22}-S_{12}S_{21}=0{,}3377\angle{-156{,}5^\circ}-0{,}1846\angle92{,}5^\circ=-0{,}3017-j0{,}3191=0{,}439\angle{-133{,}4^\circ}$

$K=\dfrac{1-|S_{11}|^2-|S_{22}|^2+|\Delta|^2}{2|S_{12}S_{21}|}=\dfrac{1-0{,}3624-0{,}3147+0{,}1928}{2(0{,}1846)}=\dfrac{0{,}5157}{0{,}3692}=$ **1,397** [0,25]

$K>1$ và $|\Delta|<1$ ⇒ **ổn định vô điều kiện** ⇒ dùng được phối hợp liên hợp đồng thời: $\Gamma_S=\Gamma_{MS}$, $\Gamma_L=\Gamma_{ML}$. [0,25]

$B_1=1+|S_{11}|^2-|S_{22}|^2-|\Delta|^2=0{,}8549$, $\quad C_1=S_{11}-\Delta S_{22}^*=0{,}3877\angle{-144{,}94^\circ}$

$\Gamma_S=\Gamma_{MS}=\dfrac{B_1-\sqrt{B_1^2-4|C_1|^2}}{2C_1}=\dfrac{0{,}8549-0{,}3600}{2(0{,}3877)\angle{-144{,}94^\circ}}=$ **0,638∠144,9°** [0,25]

$B_2=1+|S_{22}|^2-|S_{11}|^2-|\Delta|^2=0{,}7595$, $\quad C_2=S_{22}-\Delta S_{11}^*=0{,}3344\angle{-44{,}08^\circ}$

$\Gamma_L=\Gamma_{ML}=\dfrac{B_2-\sqrt{B_2^2-4|C_2|^2}}{2C_2}=\dfrac{0{,}7595-0{,}3600}{2(0{,}3344)\angle{-44{,}08^\circ}}=$ **0,597∠44,1°** [0,25]

*Kiểm: hai căn phải bằng nhau (0,3600); $\Gamma_{in}(\Gamma_{ML})=0{,}638\angle{-144{,}9^\circ}=\Gamma_{MS}^*$.*

## (c) Net_G bằng dây + stub hở; Net_D bằng L, C

*Cách tải ảo (04d): thay transistor bằng $\Gamma_{MS}^*$ (ngõ vào), $\Gamma_{ML}^*$ (ngõ ra), rồi phối hợp về tâm.*

![Câu 3(c): quỹ đạo Smith và sơ đồ](../hinh/thi-thu-01-c3.png)

**Net_G (dây + stub hở, 50 Ω)**

① Tải ảo $\Gamma_{MS}^*=0{,}638\angle{-144{,}9^\circ}$ ⇒ $z=0{,}242-j0{,}299$ (WTG 0,451)

② Đối xứng qua tâm: $y=1{,}635+j2{,}023$ (WTG 0,201) [0,25]

③ Quay thuận kim đồng hồ tới vòng $g=1$: $y=1-j1{,}658$ (WTG 0,320) ⇒ $d=0{,}3199-0{,}2013=$ **0,119λ** (sát cực G) [0,25]

④ Stub thêm $+j1{,}658$ để về tâm; stub hở đo từ WTG 0 tới điểm $+j1{,}658$ ⇒ $l=$ **0,164λ** (song song, phía nguồn) [0,25]

*Nghiệm còn lại: $d=0{,}479\lambda$ tới $1+j1{,}658$, stub hở $0{,}336\lambda$. Chọn nghiệm trên vì ngắn hơn.*

**Net_D (L, C)**

① Tải ảo $\Gamma_{ML}^*=0{,}597\angle{-44{,}1^\circ}$ ⇒ $z=1{,}290-j1{,}667$ *(có $r>1$ nên không bắt đầu bằng phần tử nối tiếp được; phải bắt đầu bằng phần tử song song, làm với y)*

② Đối xứng qua tâm: $y=0{,}290+j0{,}375$ [0,25]

③ Song song, đi trên vòng $g=0{,}290$ tới vòng ảnh của $r=1$: $y=0{,}290-j0{,}454$ ⇒ $b=-0{,}454-0{,}375=-0{,}829$

④ Đối xứng qua tâm, trở lại z: $z=1+j1{,}563$

⑤ Nối tiếp, đi trên vòng $r=1$ về tâm: $x=-1{,}563$ [0,25]

Đổi ra linh kiện, $\omega=2\pi\cdot2{,}4\cdot10^9=1{,}508\cdot10^{10}$ rad/s:

$L=\dfrac{50}{|b|\,\omega}=\dfrac{50}{0{,}829\times1{,}508\cdot10^{10}}=$ **4,00 nH** (song song, sát cực D)

$C=\dfrac{1}{|x|\cdot50\,\omega}=\dfrac{1}{1{,}563\times50\times1{,}508\cdot10^{10}}=$ **0,848 pF** (nối tiếp, phía $R_L$) [0,25]

*Nghiệm còn lại: ③ $y=0{,}290+j0{,}454$, $b=+0{,}079$, $x=+1{,}563$ ⇒ tụ 0,10 pF song song sát cực D, cuộn 5,18 nH nối tiếp. Đúng về lý thuyết, nhưng tụ 0,10 pF quá nhỏ, khó làm.*

**Sơ đồ:** nguồn 50 Ω → stub hở 0,164λ song song → dây 0,119λ → G; D → L 4,00 nH song song → C 0,848 pF nối tiếp → tải 50 Ω (vẽ như hình trên).

## (d) $G_T$, NF và so sánh

$G_{T\max}=\dfrac{1}{1-|\Gamma_{MS}|^2}\,|S_{21}|^2\,\dfrac{1-|\Gamma_{ML}|^2}{|1-S_{22}\Gamma_{ML}|^2}=1{,}687\times12{,}60\times1{,}354=28{,}78$ ⇒ **14,6 dB** [0,25]

Nối trực tiếp vào 50 Ω: $\Gamma_S=\Gamma_L=0$ ⇒ $G_T=|S_{21}|^2=3{,}55^2=12{,}60$ ⇒ 11,0 dB. Hai mạch phối hợp làm độ lợi **tăng 3,6 dB** (2,28 lần). [0,25]

$F_{min}=10^{0{,}72/10}=1{,}1803$, $\quad\Gamma_S=\Gamma_{MS}=0{,}638\angle144{,}9^\circ$

$F=F_{min}+\dfrac{4r_n|\Gamma_S-\Gamma_{opt}|^2}{(1-|\Gamma_S|^2)|1+\Gamma_{opt}|^2}=1{,}1803+\dfrac{4(0{,}130)(0{,}2316)}{(0{,}5927)(1{,}0886)}=1{,}367$ ⇒ $NF=$ **1,36 dB** [0,25]

NF cao hơn mức thấp nhất 0,72 dB khoảng **0,64 dB**, vì mạch chọn $\Gamma_S=\Gamma_{MS}$ (cho độ lợi) chứ không phải $\Gamma_{opt}$ (cho nhiễu). [0,25]

## Bẫy của bài này

- Lấy nhầm hàng 2.0 hoặc 2.8 GHz. Khoanh đúng hàng trước khi bấm máy.
- Cột $S_{21}$ đứng **trước** $S_{12}$ trong bảng.
- Quên liên hợp: tải ảo là $\Gamma_{MS}^*$, $\Gamma_{ML}^*$ (giữ mô-đun, đổi dấu góc).
- Áp máy móc "nối tiếp trước" cho Net_D. Ở đây $r=1{,}290>1$: vòng $r=1{,}290$ không cắt vòng ảnh của $g=1$, nên phải song song trước.
- Đặt ngược thứ tự: phần tử đầu tiên tính từ tải ảo (đoạn dây $d$, cuộn L) phải nằm **sát transistor**.
- Ý (d): thay thẳng 0,72 dB vào công thức F (phải đổi ra 1,1803), hoặc chia $R_n/50=0{,}130$ cho 50 thêm lần nữa.

**Nguồn:** tự soạn theo dạng HK253 C3 và Question 3 của review; số liệu transistor là giả định. Phương pháp: 04a–04e. Số kiểm bằng `hinh/src/check_thi_thu_01.py` (giải cả tầng khuếch đại với 4 tổ hợp nghiệm, đều ra đúng 14,59 dB); hình: `hinh/src/fig_thi_thu_01.py`.
