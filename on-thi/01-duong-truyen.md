# 01 · Đường truyền (Câu 1 của đề, phần tính tay)

> **Mục tiêu:** tự giải Ex1.4 và Question 2 của bản review, rồi làm HK231 Câu 1 và HK243 Câu 1(a–b).
> **Cách đọc:** mục 1–3 để hiểu, mục 4 là các bước giải cần thuộc, mục 5 là bài mẫu. Che lời giải, tự làm lại, rồi sang mục 9.

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi | Điểm |
|---|---|---|
| HK243 C1(a–b) | Điện áp tại tải (không dùng Smith); công suất tới, phản xạ, truyền vào tải | ~2đ |
| HK231 C1 | Hai đoạn dây có nhánh rẽ $Z_1$: V, I ở đầu vào và tại nút; công suất theo dBm | 3đ |
| HK241 C1(a) | Từ $V_{max}$, $V_{min}$ và vị trí bụng, suy ra $Z_L$ | 1đ |
| HK242 C1 | Hai cáp $\lambda/2$, hai nguồn: $Z_{in}$, $\Gamma_{in}$, điện áp các điểm, công suất | 3đ |

Các phần stub và Smith của những câu này học ở file `02`.

## 1. Bức tranh vật lý: hai sóng trên một sợi dây

![Sóng tới (xanh) đi về tải, sóng phản xạ (đỏ) đi về nguồn](hinh/phan-xa-tai-tai.png)

*Slide thầy Hiếu Ch1, tr. PDF 21–22.*

- Sóng **tới** $V^+$ chạy về tải. Trên dây, tỉ số điện áp/dòng của **riêng** nó luôn bằng $Z_0$.
- Tải lại đòi tỉ số $V/I = Z_L$. Nếu $Z_L \ne Z_0$, một mình sóng tới không thỏa được tải, nên tại tải sinh ra sóng **phản xạ** $V^-$ chạy ngược về nguồn.
- Đầu dò đặt ở đâu cũng đo **tổng** hai sóng:
$$\boxed{V = V^+ + V^-,\qquad I = \frac{V^+ - V^-}{Z_0}}$$
  Dấu trừ trong $I$ xuất hiện vì sóng phản xạ chạy ngược chiều, nên dòng của nó ngược chiều quy ước.
- **Ví dụ 1 V:** cáp 50 Ω, tải 75 Ω. Sóng tới 1 V mang 20 mA, nhưng tải 75 Ω ở 1 V chỉ nhận 13,3 mA. Phải có sóng về $x$ thỏa $\frac{1+x}{(1-x)/50}=75$, suy ra $x=+0{,}2$ V. Tải nhận 1,2 V và 16 mA.

## 2. Công thức cần nhớ

Gọi $d$ là khoảng cách **tính từ tải về phía nguồn** ($d=0$ tại tải). $V^+$ là biên độ sóng tới **tại tải**.

| Đại lượng | Công thức | Ý nghĩa / khi dùng |
|---|---|---|
| Hệ số phản xạ tại tải | $\Gamma_L=\dfrac{V^-}{V^+}=\dfrac{Z_L-Z_0}{Z_L+Z_0}$ | Mỗi volt tới thì bao nhiêu volt quay về, lệch pha bao nhiêu |
| Điện áp, dòng dọc dây | $V(d)=V^+\left(e^{j\beta d}+\Gamma_Le^{-j\beta d}\right)$ <br> $I(d)=\frac{V^+}{Z_0}\left(e^{j\beta d}-\Gamma_Le^{-j\beta d}\right)$ | Tìm V, I tại **bất kỳ** điểm nào |
| $\Gamma$ dọc dây | $\Gamma(d)=\Gamma_L e^{-j2\beta d}$ | Đi về nguồn thì $\Gamma$ quay **thuận chiều kim đồng hồ**, $\lambda/2$ là một vòng |
| Trở kháng vào | $Z_{in}=Z_0\dfrac{Z_L+jZ_0\tan\beta l}{Z_0+jZ_L\tan\beta l}=Z_0\dfrac{1+\Gamma(l)}{1-\Gamma(l)}$ | Thay cả dây lẫn tải bằng **một** trở kháng |
| VSWR | $S=\dfrac{V_{max}}{V_{min}}=\dfrac{1+\vert{}\Gamma_L\vert{}}{1-\vert{}\Gamma_L\vert{}}$ | $V_{max}=\vert{}V^+\vert{}(1+\vert{}\Gamma\vert{})$, $V_{min}=\vert{}V^+\vert{}(1-\vert{}\Gamma\vert{})$ |
| Công suất | $P_{tới}=\dfrac{\vert{}V^+\vert{}^2}{2Z_0}$, $\;P_{px}=\vert{}\Gamma_L\vert{}^2P_{tới}$, $\;P_L=P_{tới}(1-\vert{}\Gamma_L\vert{}^2)$ | Dây không tổn hao: $P_{in}=P_L$ |

**Các trường hợp đặc biệt** (dây không tổn hao):

| Dây | Kết quả | Vì sao |
|---|---|---|
| Phối hợp $Z_L=Z_0$ | $\Gamma_L=0$, $Z_{in}=Z_0$, VSWR = 1 | Sóng tới tự thỏa tải, không có sóng về |
| Ngắn mạch $Z_L=0$ | $\Gamma_L=-1$, $Z_{in}=jZ_0\tan\beta l$ | Ở tải $V=0$ nên sóng về triệt sóng tới. Dây ngắn ($l<\lambda/4$) có tính cảm |
| Hở mạch $Z_L=\infty$ | $\Gamma_L=+1$, $Z_{in}=-jZ_0\cot\beta l$ | Ở tải $I=0$. Dây ngắn có tính dung (dùng làm **stub hở** ở file 02) |
| $l=\lambda/4$ | $Z_{in}=Z_0^2/Z_L$ | Đi một chiều quay 90°, $\Gamma$ quay 180° nên $\Gamma_{in}=-\Gamma_L$: lớn hóa nhỏ, hở hóa ngắn |
| $l=\lambda/2$ | $Z_{in}=Z_L$, nhưng $V_{in}=-V_L$ | $\Gamma$ quay đúng 360°, trong khi điện áp quay 180° |

## 3. Sóng đứng: đầu dò dọc dây thấy gì?

![Biên độ |V| dọc dây khi phối hợp, ngắn mạch, hở mạch](hinh/bien-do-doc-day.png)

*Slide thầy Hiếu Ch1, tr. PDF 29.*

- Hai sóng chạy ngược chiều. Ở chỗ chúng cùng pha, biên độ lớn nhất (**bụng**, $V_{max}$). Ở chỗ ngược pha, biên độ nhỏ nhất (**nút**, $V_{min}$).
- Hai bụng liền nhau cách $\lambda/2$, từ bụng đến nút cách $\lambda/4$.
- **Vị trí bụng:** tại bụng, $\Gamma(d)$ có góc $0^\circ$. Với $\Gamma_L=|\Gamma_L|\angle\theta_L$:
$$\boxed{d_{max}=\frac{\theta_L}{720^\circ}\lambda + n\frac{\lambda}2,\qquad d_{min}=d_{max}\pm\frac{\lambda}{4}}$$
- **Bài ngược** (HK241): đề cho $V_{max}$, $V_{min}$ và $d_{max}$. Tính $|\Gamma_L|=\frac{S-1}{S+1}$, rồi $\theta_L=720^\circ\cdot d_{max}/\lambda$, cuối cùng $Z_L=Z_0\frac{1+\Gamma_L}{1-\Gamma_L}$. **Chỉ biết VSWR thì chưa đủ**: vị trí bụng/nút cho ta pha.

## 4. Các bước giải dạng "nguồn – dây – tải"

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Vẽ mạch, đánh dấu $V_i$ (đầu vào), $V_L$ (tải), chiều dòng về tải | Biết rõ mình tính ở mặt cắt nào |
| 2 | Tính $\beta l = 360^\circ\cdot l/\lambda$ (bỏ bớt bội của $\lambda$ nếu muốn) | Mọi công thức dùng góc này |
| 3 | Tính $\Gamma_L$ và $Z_{in}$ | Thay dây + tải bằng một trở kháng |
| 4 | Giải mạch nguồn nối tiếp: $I_i=\dfrac{V_g}{Z_g+Z_{in}}$, $\;V_i=I_iZ_{in}$ | Lúc này nguồn chỉ còn thấy $Z_{in}$ |
| 5 | Tìm sóng tới tại tải: $V^+=\dfrac{V_i}{e^{j\beta l}+\Gamma_Le^{-j\beta l}}$ | Là công thức $V(d)$ đặt tại $d=l$ |
| 6 | $V_L=V^+(1+\Gamma_L)$, $\;I_L=\dfrac{V^+(1-\Gamma_L)}{Z_0}$ | Công thức $V(d)$, $I(d)$ đặt tại $d=0$ |
| 7 | Công suất $P=\tfrac12\mathrm{Re}\{VI^*\}$ ở từng mặt cắt | Kiểm tra: $P_{in}=P_L$, $P_g=P_{Z_g}+P_{in}$ |

**Hai lối tắt hay dùng:**
- **Khi $Z_g=Z_0$**, sóng rời nguồn luôn có $|V^+|=V_g/2$, không phụ thuộc chiều dài dây. Pha tại tải: $V^+=\frac{V_g}{2}e^{-j\beta l}$. HK243 và HK241 đều có $Z_S=Z_0=50$ Ω.
- **Khi dây dài $\lambda/4$:** $V_L=-jZ_0I_i$. Thay $\beta l=90^\circ$ vào bước 5–6 sẽ ra kết quả này: điện áp ở tải chỉ phụ thuộc **dòng** vào dây.

## 5. Bài mẫu: Ex1.4 (Review HK261, tr. PDF 2)

$V_g=300$ V, $Z_g=50$ Ω, dây 50 Ω không tổn hao dài $0{,}15\lambda$, $Z_L=75$ Ω.

![Mạch Ex1.4](hinh/ex14-mach.png)

**(a)** $\beta l = 0{,}15\times360^\circ = 54^\circ$, $\tan 54^\circ = 1{,}3764$.
$$Z_{in}=50\,\frac{75+j50(1{,}3764)}{50+j75(1{,}3764)}=50\,\frac{75+j68{,}82}{50+j103{,}23}=\mathbf{41{,}25-j16{,}35\ \Omega}$$

**(b)** $I_i=\dfrac{300}{50+41{,}25-j16{,}35}=\mathbf{3{,}236\angle 10{,}16^\circ\ A}$. $\;V_i=I_iZ_{in}=\mathbf{143{,}6\angle{-11{,}46^\circ}\ V}$.

**(c)** $P_{in}=\tfrac12\mathrm{Re}\{V_iI_i^*\}=\tfrac12|I_i|^2\,\mathrm{Re}\{Z_{in}\}=\tfrac12(3{,}236)^2(41{,}25)=\mathbf{216\ W}$.

**(d)** $\Gamma_L=\frac{75-50}{125}=0{,}2$.
$V^+=\dfrac{143{,}6\angle{-11{,}46^\circ}}{e^{j54^\circ}+0{,}2e^{-j54^\circ}}=150\angle{-54^\circ}$ V.
- $V_L=150\angle{-54^\circ}\times1{,}2=\mathbf{180\angle{-54^\circ}\ V}$
- $I_L=150\angle{-54^\circ}\times0{,}8/50=\mathbf{2{,}4\angle{-54^\circ}\ A}$
- $P_L=\tfrac12(180)(2{,}4)=\mathbf{216\ W}=P_{in}$. Dây không tổn hao nên không mất công suất dọc đường.

**(e)** $P_g=\tfrac12\mathrm{Re}\{V_gI_i^*\}=\mathbf{477{,}8\ W}$. $\;P_{Z_g}=\tfrac12|I_i|^2(50)=\mathbf{261{,}8\ W}$.
Kiểm tra: $261{,}8+216=477{,}8$, bảo toàn công suất.

**Kiểm bằng lối tắt:** $Z_g=Z_0$ nên $|V^+|=300/2=150$ V. Ta có $P_{tới}=150^2/100=225$ W, $P_{px}=0{,}04\times225=9$ W, $P_L=216$ W.

![Biên độ điện áp dọc dây của Ex1.4](hinh/ex14-song-dung.png)

Hình cho thấy tải nằm đúng **bụng**, vì $\Gamma_L$ dương thực nên hai sóng cùng pha tại tải. Đầu vào ở $0{,}15\lambda$ đã trượt xuống 143,6 V. Nút 120 V nằm ở $\lambda/4$, ngoài đoạn dây. VSWR $=180/120=1{,}5$.

## 6. Dạng có nhánh rẽ / nhiều đoạn dây (Question 2, HK231, HK242)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Bắt đầu **từ tải xa nhất**, đi dần về nguồn | Chỉ biết trở kháng phía sau thì mới biến đổi qua dây được |
| 2 | Qua mỗi đoạn dây, dùng $Z_{in}$ (hoặc lối tắt $\lambda/4$, $\lambda/2$) | Mỗi đoạn biến đổi trở kháng phía sau nó |
| 3 | Tại nút có nhánh rẽ: **cộng dẫn nạp** $Y=1/Z_{in}+1/Z_{nhánh}$ | Các nhánh song song có cùng điện áp nên dòng cộng lại |
| 4 | Tới nguồn: giải mạch nối tiếp, tìm điện áp nút đầu tiên | Giống bước 4 ở mục 4 |
| 5 | **Đi ngược ra tải**: từ điện áp nút, dùng bước 5–6 cho từng đoạn | Mỗi đoạn có $V^+$ và $\Gamma_L$ **riêng** |

**Bẫy:** $Z_{in}$ nhìn vào dây **chưa phải** trở kháng nguồn thấy. Nguồn thấy $Z_{in}$ **song song** với nhánh rẽ tại nút đó.

**Chưa hình dung được?** Đọc [01b-nhanh-re.md](01b-nhanh-re.md). Bài đó giảng từng bước bằng hình trên một mạch giống Question 2, kèm dạng hai đoạn dây của HK231.

## 7. Phần bổ sung theo đề cương (mức B/C)

**Mô hình RLGC (L.O.1.1–1.2, mức B).** Mỗi mét dây gồm $R'$, $L'$ nối tiếp và $G'$, $C'$ song song.

![Mô hình RLGC của một đoạn dây ngắn](hinh/mach-rlgc.png)

*Slide thầy Hiếu Ch1, tr. PDF 7.*

$$\gamma=\alpha+j\beta=\sqrt{(R'+j\omega L')(G'+j\omega C')},\qquad Z_0=\sqrt{\frac{R'+j\omega L'}{G'+j\omega C'}}$$
- **Không tổn hao** ($R'=G'=0$): $Z_0=\sqrt{L'/C'}$, $\beta=\omega\sqrt{L'C'}$, $v_p=1/\sqrt{L'C'}$.
- **Tổn hao nhỏ:** $\alpha\approx\frac{R'}{2Z_0}+\frac{G'Z_0}{2}$ (Np/m). Sóng đi $l$ mét thì biên độ nhân $e^{-\alpha l}$.
- Dây có tổn hao: $\Gamma(d)=\Gamma_Le^{-2\alpha d}e^{-j2\beta d}$. Trên Smith, quỹ đạo xoắn dần vào tâm.

**Nối hai dây khác $Z_0$ (mức B).** Tại chỗ nối: $\Gamma=\frac{Z_{02}-Z_{01}}{Z_{02}+Z_{01}}$, hệ số truyền điện áp $T=1+\Gamma$. *Slide thầy Hiếu Ch1, tr. PDF 36–37.*

**Return loss / insertion loss (mức B).** $RL=-20\log|\Gamma|$, $\;IL=-20\log|S_{21}|$. *Slide thầy Hiếu Ch1, tr. PDF 38–42.*

**Quá độ, bật nguồn bước (mức B).** Sóng đầu tiên $V_1^+=V_g\frac{Z_0}{Z_g+Z_0}$. Tới tải sau $\tau=l/v_p$, phản xạ theo $\Gamma_L$. Về nguồn sau $2\tau$, phản xạ theo $\Gamma_g$. Cứ thế cộng dồn đến xác lập $V_L(\infty)=V_g\frac{Z_L}{Z_g+Z_L}$. *Demo miền thời gian: slide thầy Hiếu Ch1, tr. PDF 44.*

**Microstrip, CPW (mức C, đánh giá bằng project).** Hình học (bề rộng dải, độ dày đế, $\varepsilon_r$) quyết định $Z_0$ và $\varepsilon_{eff}$. Dải rộng hơn thì $Z_0$ nhỏ hơn. Dùng LineCalc (ADS) để ra kích thước. *Slide thầy Hiếu Ch1, tr. PDF 6–18.*

## 8. Câu hỏi hiểu (không cần tính)

1. Ở Ex1.4, nếu đổi chiều dài dây thành $0{,}3\lambda$ thì $P_L$ có đổi không? Vì sao? (Gợi ý: xem lối tắt $Z_g=Z_0$.)
2. Dây $\lambda/2$ "trong suốt" về trở kháng, vậy vì sao $V_L$ lại ngược dấu với $V_{in}$?
3. Chỉ đo được VSWR = 3 thì có tìm được $Z_L$ không? Còn thiếu số liệu gì?
4. Ở Question 2, vì sao không được coi 16,67 Ω là toàn bộ tải mà nguồn thấy?

## 9. Tự làm (đáp số để đối chiếu)

**Bài 1. Question 2, Review tr. PDF 5.**

![Mạch Question 2](hinh/tr05-question-2-mach.png)

<details><summary>Đáp số</summary>

- (a) $\Gamma_L=0{,}5$
- (b) $Z_{in}=50^2/150=16{,}67$ Ω
- (c) Tại A: $16{,}67\,\|\,100=14{,}29$ Ω. $V_A=2{,}667\angle0^\circ$ V. Dây $\lambda/4$ nên $V_B=8\angle{-90^\circ}$ V.
- (d) $P_{100}=35{,}6$ mW, $P_{150}=213{,}3$ mW (bằng công suất vào dây tại A).
- (e) Tụ làm $Y_B=\frac1{150}+j\omega C$, nên $Z_{in}=Z_0^2Y_B=16{,}67+jX$ với $X=2500\,\omega C>0$. Thevenin nhìn từ A về nguồn: 8 V, 33,3 Ω. Suy ra $I_A=\frac{8}{50+jX}$ và $|V_B|=Z_0|I_A|=\frac{400}{\sqrt{2500+X^2}}<8$ V. Vậy $|V_B|$ **giảm**, pha **trễ thêm**, và $P_{150}$ **giảm**. Đề không cho tần số. Nếu tự giả sử $f=1$ GHz: $X=31{,}4$ Ω, $V_B=6{,}77\angle{-122^\circ}$ V, $P_{150}=153$ mW.
</details>

**Bài 2. HK243 Câu 1(a–b)** (`test/HK243_1.jpg`). Coi $V_S=1$ V là biên độ đỉnh.

<details><summary>Đáp số</summary>

$\Gamma_L=-1/3$. $\;V^+=0{,}5\angle{-126^\circ}$ V, suy ra $V_L=0{,}333\angle{-126^\circ}$ V. $\;P_{tới}=2{,}5$ mW, $P_{px}=0{,}278$ mW, $P_L=2{,}222$ mW.
</details>

**Bài 3. HK231 Câu 1** (`test/HK231.pdf`, tr. 1). Coi $V_S=1$ V là biên độ đỉnh. Gợi ý: $L_2=0{,}5\lambda$ nên nhìn vào $L_2$ thấy đúng $Z_L$. Lời giải đầy đủ: [chua-de/HK231-C1.md](chua-de/HK231-C1.md).

<details><summary>Đáp số</summary>

- Tại nút $Z_1$: $25\,\|\,(75+j50)=20+j2{,}5$ Ω. $Z_{in}=93{,}86+j48{,}26$ Ω.
- (a) $V_{in}=0{,}696\angle8{,}67^\circ$ V, $I_{in}=6{,}59\angle{-18{,}55^\circ}$ mA.
- (b) $V_{Z_1}=0{,}288\angle{-66{,}92^\circ}$ V. Dòng tổng tới nút: $14{,}3\angle{-74{,}05^\circ}$ mA, gồm $11{,}5\angle{-66{,}9^\circ}$ mA qua $Z_1$ và $3{,}19\angle{-100{,}6^\circ}$ mA vào $L_2$.
- (c) Trên $L_2$: $\Gamma_L=0{,}415\angle41{,}6^\circ$. $P_{tới}=0{,}462$ mW $=-3{,}36$ dBm, $P_{px}=0{,}080$ mW $=-10{,}99$ dBm, $P_L=0{,}382$ mW $=-4{,}18$ dBm.
</details>

**Bài 4. Biến thể (tự đặt):** Ex1.4 nhưng $Z_g=25$ Ω và $l=\lambda/4$. Tìm $Z_{in}$, $I_i$, $V_i$, $V_L$, $P_L$. Dùng lối tắt $\lambda/4$.

<details><summary>Đáp số</summary>

$Z_{in}=33{,}33$ Ω, $I_i=5{,}143$ A, $V_i=171{,}4$ V. $V_L=-jZ_0I_i=257{,}1\angle{-90^\circ}$ V. $P_L=P_{in}=440{,}8$ W. Lần này $Z_g\neq Z_0$ nên công suất **có** phụ thuộc chiều dài dây.
</details>

**Bài 5. HK241 Câu 1(a)** (`test/HK241.pdf`, tr. 1): $V_{max}=8$ V, $V_{min}=2$ V, bụng gần tải nhất cách tải $0{,}08\lambda$, $Z_0=50$ Ω.

<details><summary>Đáp số</summary>

$S=4$, $|\Gamma_L|=0{,}6$, $\theta_L=720^\circ\times0{,}08=57{,}6^\circ$, suy ra $Z_L=44{,}6+j70{,}7$ Ω.
</details>

## 10. Lỗi hay gặp

- Máy tính để chế độ radian trong khi nhập $\tan 54$.
- Lấy nhầm $V^+$ ở đầu vào làm $V^+$ ở tải. Hai giá trị lệch pha $e^{j\beta l}$.
- Coi $Z_{in}$ của dây là toàn bộ tải nguồn thấy, quên nhánh song song.
- Tính công suất tải phức bằng $|V|^2/2|Z|$. Phải dùng $\tfrac12|I|^2\mathrm{Re}\{Z\}$ hoặc $\tfrac12\mathrm{Re}\{VI^*\}$.
- Quên rằng qua đoạn $\lambda/2$ điện áp đổi dấu.

## 11. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 2.1 | Tính $\Gamma_L$, $\Gamma(d)$ và chỉ ra chiều quay của $\Gamma$ khi đi về nguồn | [ ] |
| 2.2 | Tính $Z_{in}$, $Y_{in}$ của tải phức; ghép nhánh rẽ bằng dẫn nạp | [ ] |
| 2.3 | Tính VSWR, vị trí bụng/nút; suy ngược $Z_L$ từ số đo sóng đứng | [ ] |
| 2.4 | Tính V, I tại tải và đầu vào; $P_{tới}$, $P_{px}$, $P_L$ (W và dBm) | [ ] |
| 1.1–1.2 | Từ $R',L',G',C'$ tính $Z_0$, $\gamma$, $v_p$, $\lambda$ | [ ] |

**Nguồn:** Review HK261 tr. PDF 2 (Ex1.4) và 5 (Question 2). Slide thầy Hiếu Ch1 (`lectures/Chapter 1_...pdf`): tr. PDF 7 (RLGC), 20–24 (V, I, Γ), 25–26 (vì sao có phản xạ), 27–28 (công suất, phối hợp), 29–31 (VSWR), 32 ($Z_{in}$), 33–35 (dây ngắn mạch, hở mạch), 43 (quan hệ công suất). Slide đầy đủ Ch1 (`lectures/common`): tr. PDF 38–39 (dây $\lambda/4$), 45–47 (Quiz 3, cùng dạng Ex1.4), 49–51 (công suất), 53–55 (sóng đứng). Đề cương tr. PDF 3–5 (L.O.).
