# 04d · Mạch phối hợp cho bộ khuếch đại (Net_G, Net_D)

> **Mục tiêu:** từ đích $\Gamma_S$, $\Gamma_L$ của 04c, thiết kế mạch phối hợp vào (Net_G) và ra (Net_D) trên giấy Smith: dây + stub hở/ngắn, hoặc L, C. Biết hai cách nhìn, cách chọn nghiệm, cách kiểm lại, và cách xử lý nguồn, tải không phải 50 Ω.
> **Cần trước:** 02b (mạng L), 02c (stub đơn), 04c ($\Gamma_{MS}$, $\Gamma_{ML}$). Phần này là **dùng lại** 02b, 02c; cái mới chỉ là "đích" bây giờ không còn là tâm giấy Smith.

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| HK241 C3(c), HK242 C3(c) | Hai mạch phối hợp bằng đường truyền + stub hở, nộp kèm giấy Smith (cùng ý với $\Gamma_{MS}$, $\Gamma_{ML}$: 2đ) |
| Review Q3(c) | Net_G bằng L, C; Net_D bằng dây vi dải + stub hở (Z0 = 50 Ω); trình bày quỹ đạo từng bước trên Smith |
| HK243 C3(d) | Phối hợp vào, ra bằng dây chêm **ngắn mạch** để đạt $G_{T,max}$ |
| HK231 C3(b) | Hai mạch stub hở; nguồn 25 Ω, tải $25+j25$ Ω (**không phải 50 Ω**) |
| HK211 C3(c) | Anten $50+j50$ Ω: Net_G bằng L, C; Net_D bằng dây + stub ngắn |
| HK191 C3(c) | Mạch phối hợp ra bằng stub ngắn (nhưng xem bẫy ổn định ở 04b Bài 6) |

## 1. Hiểu bằng hình

### 1a. Mạch phối hợp làm gì?

- Net_G nằm giữa nguồn (thường 50 Ω) và cực G. Đứng ở cực G nhìn về nguồn **qua Net_G** phải thấy đúng $\Gamma_S$ (thường là $\Gamma_{MS}$).
- Net_D nằm giữa cực D và tải. Đứng ở cực D nhìn về tải qua Net_D phải thấy đúng $\Gamma_L$.
- Dây, stub, L, C lý tưởng không tổn hao: công suất đi qua không mất. Vì vậy đặt đúng đích thì $G_T$ đạt đúng con số của 04c.

### 1b. Hai cách nhìn cùng một mạch

Hình từng bước (HK241, 3 GHz, giảng trong chat 20/12): tải ảo → y → dây d → stub → kiểm đi xuôi → sơ đồ.

![HK241 Net_G: bốn bước của cách tải ảo, ô kiểm đi xuôi và sơ đồ](hinh/kd-5-netG-tung-buoc.png)

Cùng transistor, Net_G làm bằng L, C (dạng đề HK253, Review Q3): chỉ kiểu nối tiếp sát cực G dùng được vì $g_v=6{,}81>1$.

![HK241 Net_G bằng L, C: hai nghiệm](hinh/kd-5-netG-LC.png)

![Hai cách nhìn cho Pozar Ex 12.3: cùng d và cùng chiều dài stub](hinh/kd-3-hai-cach-nhin.png)

- **Cách 1 – tải ảo** (hình a). Thay transistor bằng một **tải ảo** có trở kháng đúng bằng $Z_{in}$ của transistor, tức $\Gamma_v=\Gamma_{MS}^*$. Rồi phối hợp tải ảo này về 50 Ω, **y hệt 02b, 02c**.
  - Vì sao được? Mạng không tổn hao mà phối hợp liên hợp ở một đầu thì đầu kia cũng phối hợp liên hợp. Nguồn 50 Ω thấy 50 Ω, thì transistor thấy $Z_{in}^*=Z_S$, đúng đích.
  - Phần tử nào trong 02b, 02c nằm "sát tải" thì nay nằm **sát transistor**. Với stub: đoạn dây d chạm transistor, stub ở phía 50 Ω.
- **Cách 2 – đi xuôi** (hình b). Đứng ở nguồn 50 Ω (tâm giấy), đi qua từng phần tử về phía cực G. Phải tới **đúng** điểm $\Gamma_{MS}$.
  - Stub (gắn ở nguồn) chỉ cộng jb: đi trên vòng g = 1 từ tâm ra.
  - Đoạn dây: quay theo **chiều kim đồng hồ**. Lý do: ta luôn nhìn về phía nguồn, nên nguồn đóng vai "tải" của phép nhìn. Đi ra xa nó là "đi về phía máy phát" theo quy ước giấy Smith.
- Hình (b) là ảnh đối xứng của hình (a) qua trục ngang. Vì thế hai cách cho **cùng d, cùng chiều dài stub** (ở đây d = 0,119λ, stub hở 0,206λ, khớp thầy Hiếu tr. 72).
- Pozar (tr. 594) làm cách 2 theo chiều ngược lại: chấm $\Gamma_S$, đổi ra y, đi **ngược** chiều kim đồng hồ (về phía tải) tới vòng 1 + jb, rồi đọc stub. Cùng một đường, chỉ đi ngược.
- Dùng cách 1 để thiết kế (quen tay từ 02). Dùng cách 2 để **kiểm**, và để làm khi nguồn, tải không phải 50 Ω (mục 1d).

### 1c. Chọn nghiệm nào?

- Stub: vòng SWR cắt vòng g = 1 ở 2 điểm, nên có 2 nghiệm (02c). Mạng L: 2 nghiệm cho mỗi kiểu dùng được (02b).
- **Stub hở:** chọn nghiệm có $b_{stub}>0$. Khi đó stub ngắn hơn λ/4 (vì $y=j\tan\beta l$ dương khi $l<\lambda/4$).
- **Stub ngắn:** chọn nghiệm có $b_{stub}<0$, cũng cho stub ngắn hơn λ/4 (vì $y=-j\cot\beta l$).
- Lý do chọn stub ngắn: gọn, ít tổn hao, và lệch tần số ít hơn (dải rộng hơn một chút).
- Mạng L, C: chọn nghiệm có giá trị linh kiện vừa phải (nH, pF thực tế). Nghiệm có **tụ nối tiếp** còn kiêm luôn tụ chặn DC.
- Nghiệm nào cũng đúng nếu kiểm lại ra đúng đích. Đề không bắt chọn thì nêu cả hai, chọn một và nói lý do.

### 1d. Nguồn, tải không phải 50 Ω (HK231, HK211)

- Đi xuôi từ **điểm của nguồn thật** (25 Ω: z = 0,5; anten $50+j50$ Ω: z = 1 + j1), không phải từ tâm.
- Thứ tự dây, stub bây giờ quan trọng. HK231 ngõ vào: nguồn 25 Ω có g = 2. Gắn stub ngay ở nguồn thì điểm chạy trên vòng g = 2, mà mọi điểm trên vòng này có $\vert\Gamma\vert\ge1/3$. Sau đó đoạn dây chỉ quay trên vòng $\vert\Gamma\vert$ cố định, không thể tới $\vert\Gamma_S\vert=0{,}25$. Phải đặt **dây ở nguồn trước, stub sát cực G**.
- Quy tắc chung: thử cả hai thứ tự; thứ tự nào cho giao điểm thì dùng.

## 2. Công thức (nhắc lại từ 02b, 02c)

| Việc | Công thức | Ghi chú |
|---|---|---|
| Tải ảo | $\Gamma_v=\Gamma_{MS}^*$ (Net_G), $\;\Gamma_v=\Gamma_{ML}^*$ (Net_D) | Chính là $Z_{in}$, $Z_{out}$ của transistor khi SCM |
| Điểm trên vòng g = 1 | $y_d=1\pm j\dfrac{2\vert\Gamma_v\vert}{\sqrt{1-\vert\Gamma_v\vert^2}}$ | |
| Vị trí stub | $d=\mathrm{WTG}(y_d)-\mathrm{WTG}(y_v)$, âm thì cộng 0,5 | tính từ transistor |
| Stub hở | $l=\dfrac{\arctan b_{stub}}{360^\circ}\lambda$ (âm thì cộng 0,5λ) | trên giấy: WTG(điểm $jb_{stub}$) − 0 |
| Stub ngắn | $l=\dfrac{\arctan(-1/b_{stub})}{360^\circ}\lambda$ (âm thì cộng 0,5λ) | trên giấy: WTG(điểm $jb_{stub}$) − 0,25 |
| Mạng L kiểu Γ (nối tiếp sát tải ảo, cần $r_v\le1$) | $X=\pm\sqrt{r_v(1-r_v)}$, $\;x_1=X-x_v$, $\;b_2=X/r_v$ | 02b |
| Mạng L kiểu ⅂ (song song sát tải ảo, cần $g_v\le1$) | $B=\pm\sqrt{g_v(1-g_v)}$, $\;b_2=B-b_v$, $\;x_1=B/g_v$ | 02b |
| Đổi ra linh kiện | nối tiếp: $X=x\,Z_0$; $X>0$: $L=X/\omega$; $X<0$: $C=1/(\omega\vert X\vert)$ | $\omega=2\pi f$ |
| | song song: $B=b/Z_0$; $B>0$: $C=B/\omega$; $B<0$: $L=1/(\omega\vert B\vert)$ | |
| Kiểm (đi xuôi) | $y=\dfrac{y_0+jt}{1+jy_0t}$, $t=\tan\beta d$; rồi $\Gamma=\dfrac{1-y}{1+y}$ | phải bằng đích |

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Lấy đích $\Gamma_{MS}$ (04c). Tải ảo $\Gamma_v=\Gamma_{MS}^*$. Chấm $z_v$, vẽ vòng $\vert\Gamma_v\vert$ | Biến bài khuếch đại thành bài 02 |
| 2a | **Stub:** đối xứng qua tâm được $y_v$; quay chiều kim đồng hồ tới vòng g = 1; đọc d, $y_d=1+jb$; stub $b_{stub}=-b$; đọc chiều dài | 02c |
| 2b | **L, C:** xem $r_v$, $g_v$ để biết kiểu dùng được; đi trên vòng r hoặc g tới vòng ảnh; đọc $x_1$, $b_2$; đổi ra L, C | 02b |
| 3 | Bố trí: phần tử chạm tải ảo thì đặt sát transistor; phần tử cuối (stub, hoặc phần tử thứ hai) ở phía 50 Ω | Tải ảo đứng thay transistor |
| 4 | Chọn nghiệm (mục 1c), nói lý do | |
| 5 | Kiểm bằng cách 2: từ tâm đi xuôi, phải tới đúng $\Gamma_{MS}$ | Bắt lỗi chiều quay, lỗi liên hợp |
| 6 | Làm lại cho Net_D với $\Gamma_{ML}$ | |
| 7 | Vẽ sơ đồ: nguồn – Net_G – transistor – Net_D – tải, ghi d, l (theo λ), L, C | Đề luôn đòi sơ đồ |

- Nếu đề cho bề rộng vi dải hay $\varepsilon_{eff}$ thì đổi λ ra mm: $\lambda=\lambda_0/\sqrt{\varepsilon_{eff}}$. Các đề đã gặp chỉ cần ghi theo λ.

## 4. Bài mẫu: Review Question 3 (c) (review tr. 7)

Dùng transistor ở 3,0 GHz giữa nguồn 50 Ω và tải 50 Ω. Thiết kế Net_G bằng L, C và Net_D bằng dây vi dải + stub hở song song (Z0 = 50 Ω). Trình bày quỹ đạo từng bước trên giấy Smith. Đích từ 04c: $\Gamma_{MS}=0{,}7626\angle155{,}41^\circ$, $\Gamma_{ML}=0{,}6809\angle120{,}35^\circ$.

![Review Q3 (c): Net_G bằng L, C (a) và Net_D bằng dây + stub hở (b)](hinh/kd-3-bai-mau-q3.png)

### Net_G bằng L, C (hình a)

| Điểm | Giá trị | $\vert\Gamma\vert$ | WTG | Vì sao |
|---|---|---|---|---|
| ① tải ảo | $z_v=0{,}141-j0{,}214$ | 0,763 | 0,466 | $\Gamma_v=\Gamma_{MS}^*=0{,}763\angle{-155{,}4^\circ}$, tức $Z_{in}$ transistor $=7{,}05-j10{,}69$ Ω |
| (cùng điểm đọc y) | $y_v=2{,}149+j3{,}260$ | | 0,216 | $g_v>1$: kiểu ⅂ không dùng được. $r_v<1$: kiểu Γ dùng được |
| ② sau phần tử nối tiếp | $z=0{,}141+j0{,}348$ | 0,777 | 0,054 | Đi trên vòng r = 0,141 tới vòng ảnh của g = 1. $x_1=+0{,}562$ |
| ③ đối xứng | $y=1-j2{,}469$ | | 0,304 | Nằm trên g = 1 |
| ④ sau phần tử song song | $y=1$ (tâm) | 0 | | $b_2=+2{,}469$ |

- Đổi ra linh kiện ở 3 GHz ($\omega=1{,}885\cdot10^{10}$ rad/s):
  - $x_1=+0{,}562$: $X=+28{,}09$ Ω, cuộn **L = 1,49 nH nối tiếp sát cực G**.
  - $b_2=+2{,}469$: $B=49{,}37$ mS, tụ **C = 2,62 pF song song phía nguồn**.
- Nghiệm B (vòng tròn rỗng trên hình): $z=0{,}141-j0{,}348$ (WTG 0,446), $y=1+j2{,}469$ (WTG 0,196). Được **tụ 7,91 pF nối tiếp** sát cực G ($x_1=-0{,}134$, −6,71 Ω) và **cuộn 1,07 nH song song** phía nguồn. Nghiệm này có tụ nối tiếp, kiêm chặn DC.

### Net_D bằng dây + stub hở (hình b)

| Điểm | Nghiệm 1 | Nghiệm 2 (chọn) | Vì sao |
|---|---|---|---|
| ① tải ảo | $z_v=0{,}249-j0{,}546$ ($\vert\Gamma\vert$ 0,681, WTG 0,417) | như trái | $\Gamma_v=\Gamma_{ML}^*$, tức $Z_{out}=12{,}46-j27{,}31$ Ω |
| ② đối xứng | $y_v=0{,}692+j1{,}515$ (WTG 0,167) | như trái | Stub song song nên làm với y |
| ③ quay về nguồn tới g = 1 | $1+j1{,}859$ (WTG 0,185), **d = 0,0175λ** | $1-j1{,}859$ (WTG 0,315), **d = 0,1482λ** | d = hiệu WTG |
| ④ stub | $b_{stub}=-1{,}859$ (WTG 0,329): hở **0,3285λ** | $b_{stub}=+1{,}859$ (WTG 0,171): hở **0,1715λ** | Hở: l = WTG − 0 |
| ⑤ | tâm | tâm | |

- Chọn nghiệm 2: $b_{stub}>0$ nên stub hở ngắn hơn λ/4.
- **Kiểm bằng cách 2** (đi xuôi từ tải 50 Ω về cực D): tâm → stub $+j1{,}859$ → $y=1+j1{,}859$ (WTG 0,185) → quay 0,1482λ → $y=0{,}692-j1{,}515$ (WTG 0,333). Điểm này chính là $\Gamma_{ML}$ đọc theo y.
- **Kiểm cả mạch:** với Net_G nghiệm A và Net_D nghiệm 2, transistor thấy đúng $\Gamma_{MS}$, $\Gamma_{ML}$; $G_T=14{,}19$ dB = $G_{T,max}$.
- Sơ đồ: nguồn 50 Ω → tụ 2,62 pF xuống đất → cuộn 1,49 nH nối tiếp → cực G. Cực D → dây 50 Ω dài 0,1482λ → stub hở 0,1715λ song song → tải 50 Ω.

## 5. Câu hỏi hiểu

1. Vì sao tải ảo là $\Gamma_{MS}^*$ chứ không phải $\Gamma_{MS}$?
2. Làm theo cách 1, đoạn dây d nằm sát transistor hay sát nguồn 50 Ω? Đảo lại thì sao?
3. Vì sao Net_G của Review Q3 chỉ làm được kiểu Γ (nối tiếp sát cực G)?
4. HK243 ngõ vào: $y_v=1+j2$ đã nằm trên vòng g = 1. Thiết kế thế nào?
5. Sau khi phối hợp, nhìn từ nguồn 50 Ω vào bộ khuếch đại thấy gì? Vì sao?
6. Có dùng biến áp λ/4 làm Net_G được không?

<details><summary>Đáp án</summary>

1. Tải ảo đóng vai transistor, mà transistor có $Z_{in}=Z_S^*$, tức $\Gamma_{in}=\Gamma_{MS}^*$. Mạng đưa tải ảo về 50 Ω thì nhìn ngược lại, transistor thấy liên hợp của tải ảo, tức $\Gamma_{MS}$. Lấy nhầm $\Gamma_{MS}$ làm tải ảo thì transistor sẽ thấy $\Gamma_{MS}^*$: sai đích.
2. Sát transistor, vì trong 02c đoạn dây d tính từ tải. Đảo thứ tự (stub sát transistor, dây phía 50 Ω) là một thiết kế khác hẳn, phải tính lại (kiểu "stub rồi dây" của HK231).
3. Tải ảo có $g_v=2{,}15>1$: nằm trong vòng g = 1, nên phần tử song song đặt trước không bao giờ đưa được tới vòng ảnh của r = 1 (vùng cấm của kiểu ⅂ ở 02b). Còn $r_v=0{,}14<1$ nên kiểu Γ dùng được.
4. Không cần đoạn dây: d = 0. Đặt stub ngay tại cực G với $b_{stub}=-2$: stub ngắn $l=0{,}0738\lambda$ (WTG 0,3238 − 0,25). Nghiệm còn lại: d = 0,125λ tới $1-j2$, stub ngắn 0,4262λ.
5. Thấy đúng 50 Ω ($\Gamma=0$): không dội về nguồn, VSWR ngõ vào bằng 1. Lý do: mạng không tổn hao phối hợp liên hợp ở phía transistor thì phía nguồn cũng phối hợp (Pozar tr. 591).
6. Được nhưng dài hơn: $\Gamma_{MS}$ phức nên phải thêm một đoạn dây để quay tới trục thực (điểm thuần trở), rồi mới dùng biến áp λ/4 với $Z_T=\sqrt{Z_0R}$ (02d). Đề hỏi stub thì làm stub.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước. Đích lấy từ 04c. Mỗi bài: lập bảng tọa độ như bài mẫu, vẽ trên giấy Smith (`refs/SmithChart.pdf`), rồi kiểm bằng cách 2.

**Bài 1 [Ưu tiên] HK241 C3(c)** (3 GHz): Net_G và Net_D bằng dây + stub hở. Đích $\Gamma_{MS}=0{,}7579\angle175{,}91^\circ$, $\Gamma_{ML}=0{,}6923\angle121{,}79^\circ$.

**Bài 2 [Ưu tiên] HK242 C3(c)** (5 GHz): như Bài 1 với $\Gamma_{MS}=0{,}7087\angle152{,}95^\circ$, $\Gamma_{ML}=0{,}6139\angle120{,}83^\circ$.

**Bài 3 [Ưu tiên] HK243 C3(d)**: phối hợp vào, ra bằng **stub ngắn mạch** để đạt $G_{T,max}$. Đích $\Gamma_S=S_{11}^*=0{,}707\angle135^\circ$, $\Gamma_L=S_{22}^*=0{,}274\angle{-24{,}9^\circ}$.

**Bài 4 [Ưu tiên] HK231 C3(b)**: hai mạch stub hở. Nguồn 25 Ω, tải $25+j25$ Ω. Đích $\Gamma_S=0{,}25\angle{-120^\circ}$, $\Gamma_L=0{,}7348\angle52{,}68^\circ$ (04c Bài 3). Gợi ý: đi xuôi từ nguồn, tải thật (mục 1d).

**Bài 5** (Pozar Ex 12.3 = thầy Hiếu Example 1 tr. PDF 72 = slide chung tr. PDF 37–38, 4 GHz): đích $\Gamma_{MS}=0{,}872\angle123{,}4^\circ$, $\Gamma_{ML}=0{,}876\angle61{,}0^\circ$. (a) Dây + stub hở cả hai phía. (b) L, C kiểu Γ cả hai phía. So với slide.

**Bài 6** (HK211 C3(c), 5,5 GHz): nguồn là anten $Z_{Ant}=50+j50$ Ω, tải $R_o=50$ Ω. Net_G bằng L, C; Net_D bằng dây + stub ngắn. Đích $\Gamma_{MS}=0{,}7351\angle165{,}66^\circ$, $\Gamma_{ML}=0{,}6545\angle121{,}09^\circ$ (04c Bài 5).

**Bài 7. Biến thể bài mẫu:** Review Q3 nhưng **đổi vai**: Net_G bằng dây + stub hở, Net_D bằng L, C (3 GHz). Net_D có mấy kiểu mạng L dùng được?

<details><summary>Đáp số</summary>

- Bài 1: Net_G: $z_v=0{,}138-j0{,}035$ ($\vert\Gamma\vert$ 0,758, WTG 0,494), $y_v=6{,}814+j1{,}731$ (WTG 0,244). Nghiệm chọn: **d = 0,0622λ** tới $1-j2{,}324$ (WTG 0,307), $b_{stub}=+2{,}324$, **stub hở 0,1853λ**. (Nghiệm kia: d = 0,4491λ, stub 0,3147λ.) Net_D: $z_v=0{,}236-j0{,}533$ ($\vert\Gamma\vert$ 0,692, WTG 0,419), $y_v=0{,}695+j1{,}570$ (WTG 0,169). Chọn **d = 0,1450λ** tới $1-j1{,}919$ (WTG 0,314), **stub hở 0,1735λ**. (Kia: d = 0,0167λ, stub 0,3265λ.) Kiểm cả mạch: đúng 13,72 dB. Hình và bảng đủ: [chua-de/HK241-C3.md](chua-de/HK241-C3.md).
- Bài 2: Net_G: $y_v=2{,}075+j2{,}687$ (WTG 0,212). Chọn **d = 0,0999λ** tới $1-j2{,}009$ (WTG 0,312), **stub hở 0,1765λ**. (Kia: 0,4752λ; 0,3235λ.) Net_D: $y_v=0{,}834+j1{,}410$ (WTG 0,168). Chọn **d = 0,1546λ** tới $1-j1{,}555$ (WTG 0,322), **stub hở 0,1591λ**. (Kia: 0,0098λ; 0,3409λ.) Kiểm cả mạch: đúng 14,26 dB. [chua-de/HK242-C3.md](chua-de/HK242-C3.md).
- Bài 3: ngõ vào: tải ảo là $S_{11}$, $z_v=0{,}2-j0{,}4$ (chính là $Z_{in}=10-j20$ Ω), $y_v=1+j2$ đã trên g = 1: **d = 0**, $b_{stub}=-2$, **stub ngắn 0,0738λ** ngay tại cực G. Ngõ ra: $z_v=1{,}6+j0{,}4$ ($\vert\Gamma\vert$ 0,274, WTG 0,215), $y_v=0{,}588-j0{,}147$ (WTG 0,465). Chọn **d = 0,1817λ** tới $1+j0{,}570$ (WTG 0,147), $b_{stub}=-0{,}570$ (WTG 0,4175), **stub ngắn 0,1675λ**. (Kia: d = 0,3875λ, stub 0,3325λ.) Kiểm cả mạch: đúng 23,01 dB. [chua-de/HK243-C3.md](chua-de/HK243-C3.md).
- Bài 4: ngõ vào (nguồn 25 Ω: y = 2, $\vert\Gamma\vert=1/3$; đích $y_S=1{,}154+j0{,}533$, WTG 0,167): "stub ở nguồn rồi dây" **vô nghiệm**. "Dây ở nguồn rồi stub sát cực G": **d = 0,0823λ** tới $y=1{,}154-j0{,}744$ (WTG 0,332), stub $b=+1{,}277$, **hở 0,1443λ**. (Kia: d = 0,4177λ, $b=-0{,}211$, hở 0,4669λ.) Ngõ ra (tải y = 1 − j1, đã có g = 1; đích $y_L=0{,}189-j0{,}481$, WTG 0,427): "dây ở tải rồi stub" vô nghiệm; "stub ở tải rồi dây": stub $b=+3{,}167$, **hở 0,2013λ** tới $1+j2{,}167$ (WTG 0,191), rồi **dây 0,2362λ**. (Kia: stub $-1{,}167$, hở 0,3628λ, dây 0,1175λ.) Kiểm cả mạch: đúng 10,48 dB. [chua-de/HK231-C3.md](chua-de/HK231-C3.md).
- Bài 5: (a) Ngõ vào: $z_v=0{,}088-j0{,}535$, $y_v=0{,}300+j1{,}819$ (WTG 0,171); **d = 0,1193λ** tới $1-j3{,}559$ (WTG 0,291), **stub hở 0,2064λ**. Ngõ ra: $y_v=0{,}089+j0{,}586$ (WTG 0,085); **d = 0,2052λ** tới $1-j3{,}638$ (WTG 0,290), **stub hở 0,2073λ**. Slide, Pozar: 0,120λ + 0,206λ; 0,206λ + 0,206λ: khớp trong sai số đọc giấy. (b) Ngõ vào: **L 1,63 nH** nối tiếp sát cực G, **C 2,56 pF** song song phía nguồn. Ngõ ra: **L 4,18 nH** nối tiếp sát cực D, **C 1,37 pF** song song phía tải. Slide chung tr. PDF 38 ghi 1,63 nH, 2,54 pF, 4,19 nH, **1,32 pF**: con số cuối lệch vì slide làm tròn $\vert\Gamma\vert$ còn 0,87 (tính lại với 0,87 được 1,32 pF).
- Bài 6: Net_G: anten $z=1+j1$ ($\vert\Gamma\vert$ 0,447, WTG 0,162), $y=0{,}5-j0{,}5$; đích $z_{MS}=0{,}155+j0{,}123$, $g_{MS}=3{,}96>1$, nên "nối tiếp ở anten, song song sát cực G" vô nghiệm. Dùng **song song ở anten, nối tiếp sát cực G**: đi trên vòng g = 0,5 tới $y=0{,}5\pm j1{,}725$ (đọc z: $0{,}155\mp j0{,}535$, nằm trên vòng r = 0,155), rồi đi trên vòng r = 0,155 tới $z_{MS}$ (WTG 0,020). Nghiệm 1: **C 1,29 pF** song song ở anten ($b=+2{,}225$), **L 0,95 nH** nối tiếp ($x=+0{,}658$). Nghiệm 2: **L 1,18 nH** song song ($b=-1{,}225$), **C 1,41 pF** nối tiếp ($x=-0{,}412$, có tụ chặn DC). Net_D: $z_v=0{,}272-j0{,}533$, $y_v=0{,}760+j1{,}490$ (WTG 0,168). Chọn **d = 0,0136λ** tới $1+j1{,}731$ (WTG 0,182), $b_{stub}=-1{,}731$, **stub ngắn 0,0834λ**. (Kia: d = 0,1500λ, stub ngắn 0,4166λ.) Kiểm cả mạch: đúng 14,03 dB.
- Bài 7: Net_G bằng stub: $y_v=2{,}149+j3{,}260$ (WTG 0,216). Chọn **d = 0,0901λ** tới $1-j2{,}358$ (WTG 0,306), $b=+2{,}358$, **stub hở 0,1862λ**. (Kia: 0,4782λ; 0,3138λ.) Net_D bằng L, C: $z_v=0{,}249-j0{,}546$ có $r_v<1$ **và** $g_v=0{,}692<1$, nên **cả hai kiểu** dùng được, 4 nghiệm. Kiểu Γ: L 2,60 nH nối tiếp sát cực D + C 1,84 pF song song phía tải; hoặc L 0,30 nH nối tiếp + L 1,53 nH song song. Kiểu ⅂: L 2,52 nH song song sát cực D + L 1,77 nH nối tiếp phía tải; hoặc L 1,34 nH song song + C 1,59 pF nối tiếp.
</details>

## 7. Lỗi hay gặp

- Lấy $\Gamma_{MS}$ làm tải ảo (quên liên hợp): transistor sẽ thấy $\Gamma_{MS}^*$.
- Đặt stub sát transistor, dây phía 50 Ω khi tính theo cách 1 (đảo thứ tự so với 02c).
- Quay ngược chiều kim đồng hồ khi đi về nguồn.
- Stub hở mà tính chiều dài từ WTG 0,25 (là điểm xuất phát của stub ngắn), hoặc ngược lại.
- Đổi linh kiện sai: quên nhân $Z_0$ cho x, quên chia $Z_0$ cho b; dùng f thay cho $\omega=2\pi f$.
- Nguồn, tải không phải 50 Ω mà vẫn xuất phát từ tâm.
- Không kiểm lại bằng cách đi xuôi. Đây là bước rẻ nhất để bắt lỗi.
- Quên sơ đồ mạch cuối bài, hoặc không ghi rõ phần tử nào sát transistor.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 5.1 | Thiết kế Net_G, Net_D bằng L, C cho đích phức; chọn kiểu Γ hay ⅂ theo $r_v$, $g_v$ | [ ] |
| 5.2 | Thiết kế bằng dây + stub hở hoặc ngắn; ghi d, l theo λ, chọn nghiệm stub < λ/4 | [ ] |
| 5.2 | Lập bảng tọa độ (z hoặc y, $\vert\Gamma\vert$, WTG) từng bước để vẽ lại trên giấy Smith | [ ] |
| 7.3 | Giải thích hai cách nhìn (tải ảo, đi xuôi) và kiểm lại đích | [ ] |
| 7.3 | Làm được khi nguồn, tải không phải 50 Ω (thử cả hai thứ tự dây, stub) | [ ] |

**Nguồn:** Slide chung Ch4: tr. PDF 37 (Example 4, mạng stub), 38 (mạng L, C: 1,63 nH, 2,54 pF, 4,19 nH, 1,32 pF), 39 (bài tập Pozar 12.1–12.4). Slide thầy Hiếu Ch4: tr. PDF 72 (Example 1, Step 4: giấy Smith và sơ đồ: dây 0,120λ + stub hở 0,206λ ở ngõ vào; dây 0,206λ + stub 0,206λ ở ngõ ra). Pozar: tr. PDF 591 (mạng không tổn hao phối hợp hai đầu), 593–594 (Ex 12.3, Fig. 12.7). Phương pháp: 02b (mạng L), 02c (stub đơn), 02d (biến áp λ/4). Review tr. 7. Đề: HK241 tr. 2, `test/HK242_3.jpg`, `test/HK243_2.jpg`, `test/HK231.pdf` tr. 2, `test/HK211.pdf`, `test/HK191.pdf`. Mọi số tính lại bằng Python: `hinh/src/check_04d.py`; hình: `hinh/src/fig_04d.py`.
