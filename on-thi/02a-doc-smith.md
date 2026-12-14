# 02a · Đọc giấy Smith: Γ, z, y, Zin, VSWR, bụng/nút

> **Mục tiêu:** chấm, đọc mọi điểm trên giấy Smith; đi dọc dây bằng cách quay; tìm $Z_{in}$, VSWR, bụng/nút. Nền cho 02b, 02c, 02d và Câu 3.
> **Chuẩn bị:** in `refs/SmithChart.pdf`, thước, compa, bút chì. Vẽ lại mọi hình trên giấy thật theo bảng tọa độ.

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi | Điểm |
|---|---|---|
| HK243 C1(c) | Dùng Smith đếm số bụng, nút trên dây 1,35λ; khoảng cách từ tải tới cực trị gần nhất | trong 4đ của C1 |
| Review Ex2.1 | Cho Γ, đọc z trên Smith | |
| Câu 3 mọi đề | Chấm $\Gamma_{MS}$, $\Gamma_{ML}$ lên Smith rồi thiết kế mạch phối hợp (02b, 02c) | 4đ |

## 1. Hiểu bằng hình

![Giải phẫu giấy Smith và cách đi dọc dây](hinh/smith-0-doc-giay.png)

- Giấy Smith là **mặt phẳng Γ** ($|\Gamma|\le1$). Mỗi điểm vừa là một Γ (bán kính, góc), vừa là một $z=\frac{1+\Gamma}{1-\Gamma}$ (đọc bằng vòng r, cung x).
- Tâm $z=1$: phối hợp. Mút trái $z=0$: ngắn mạch. Mút phải $z=\infty$: hở mạch. Nửa trên $x>0$ (cảm), nửa dưới $x<0$ (dung).
- **Đi dọc dây không tổn hao:** $\Gamma(d)=\Gamma_Le^{-j2\beta d}$. Độ lớn giữ nguyên, nên điểm chạy trên **vòng tròn tâm O** (vòng SWR). Góc giảm $2\beta d=720^\circ\cdot d/\lambda$, nên **về nguồn là quay theo chiều kim đồng hồ**, về tải là quay ngược lại. Đi λ/2 là đủ một vòng.
- **Thang WTG** (vòng ngoài cùng, *wavelengths toward generator*) đổi sẵn góc ra λ: về nguồn d thì **cộng d vào số WTG**, về tải thì trừ d.
- **y = 1/z nằm ở điểm đối xứng qua tâm.** Lý do: đi λ/4 là quay 180°, và dây λ/4 biến z thành 1/z (file 01). Khi đọc y trên cùng tờ giấy, vòng r đọc thành g, cung x đọc thành b. Nửa trên lúc đó là $b>0$, tức tính **dung**.

## 2. Công thức cần nhớ

| Đại lượng | Công thức | Trên giấy Smith |
|---|---|---|
| Chuẩn hóa | $z=Z/Z_0$, $\;y=1/z=Y Z_0$ | Chỉ chấm số chuẩn hóa, đọc xong đổi lại |
| Γ ↔ z | $\Gamma=\dfrac{z-1}{z+1}$, $\;z=\dfrac{1+\Gamma}{1-\Gamma}$ | Trên giấy **không tính**: chấm z rồi đọc Γ (bước 3, mục 3). Công thức chỉ để kiểm |
| Góc ↔ WTG | $\mathrm{WTG}=0{,}25-\theta/720^\circ$, lấy trong $[0;\,0{,}5)$ | Trục thực bên phải: 0,25. Bên trái: 0 |
| Đi dọc dây | góc quay $=720^\circ\cdot d/\lambda$ | WTG mới = WTG cũ + d (về nguồn) |
| VSWR | $S=\dfrac{1+\vert\Gamma\vert}{1-\vert\Gamma\vert}$ | = số r nơi vòng SWR cắt trục thực **bên phải tâm** |
| Bụng, nút | bụng: Γ thực dương (WTG 0,25). Nút: Γ thực âm (WTG 0) | $d_{max}=(0{,}25-\mathrm{WTG}_L)$ mod 0,5; $\;d_{min}=d_{max}\pm0{,}25$ |

Điều kiện: dây không tổn hao (có tổn hao thì quỹ đạo xoắn vào tâm).

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì trên giấy | Vì sao |
|---|---|---|
| 1 | Chuẩn hóa $z_L$, chấm tại giao vòng r và cung x | Giấy chỉ có số chuẩn hóa |
| 2 | Quay compa tâm O qua $z_L$: được vòng SWR | Dây không tổn hao giữ nguyên $\vert\Gamma\vert$ |
| 3 | **Đọc Γ.** Độ lớn: giữ nguyên độ mở compa (tâm tới điểm), đặt lên thước *REFL. COEFF. E or I* dưới đáy giấy, đọc số (hoặc đo bằng thước kẻ rồi chia cho bán kính vòng ngoài). Góc: kẻ tia từ tâm qua điểm ra vòng *ANGLE OF REFLECTION COEFFICIENT IN DEGREES* | Giấy Smith là mặt phẳng Γ: khoảng cách tới tâm là $\vert\Gamma\vert$, góc của tia là góc Γ |
| 4 | Kẻ tia từ tâm qua $z_L$ ra thang WTG, đọc $\mathrm{WTG}_L$ | Để đo quãng đường bằng λ |
| 5 | Về nguồn d: kẻ tia ở $\mathrm{WTG}_L+d$ (bỏ bội của 0,5), cắt vòng SWR được $z(d)$. Đọc $\Gamma(d)$ như bước 3: độ lớn giữ nguyên, góc giảm $720^\circ\cdot d/\lambda$ | Quay theo chiều kim đồng hồ $720^\circ\cdot d/\lambda$ |
| 6 | VSWR = số r nơi vòng SWR cắt trục thực bên phải | Ở đó Γ thực dương, là bụng điện áp |
| 7 | Từ $\mathrm{WTG}_L$ đi tới 0,25 được $d_{max}$, tới 0,5 được $d_{min}$ | Quãng WTG đã đi = khoảng cách tính từ tải |
| 8 | Cần y: lấy điểm đối xứng qua tâm (thước qua tâm, cùng bán kính) | Quay λ/4 = 180° đảo z thành 1/z |
| 9 | Đếm bụng, nút trên dây dài L: liệt kê $d_{max}+n\cdot0{,}5\le L$ và $d_{min}+n\cdot0{,}5\le L$ | Mỗi λ/2 có đúng 1 bụng và 1 nút |

**Chiều ngược (cho Γ, tìm z):** lấy $\vert\Gamma\vert$ trên thước *REFL. COEFF.* làm độ mở compa, vẽ cung quanh tâm; kẻ tia ở góc của Γ trên vòng góc; giao điểm là điểm cần tìm, đọc nhãn r, x ra z.

## 4. Bài mẫu: Example 8 (slide chung Ch2, tr. PDF 49–51)

Dây 50 Ω không tổn hao dài 3,3λ, $Z_L=25+j50$ Ω. Tìm $\Gamma_L$, VSWR, $d_{max}$, $d_{min}$, $Z_{in}$, $Y_{in}$.

![Quỹ đạo bài mẫu 02a](hinh/smith-1-bai-mau.png)

Mọi điểm nằm trên vòng SWR $|\Gamma|=0{,}620$.

| Bước | Nhãn đọc | Góc Γ | WTG | Di chuyển, vì sao |
|---|---|---|---|---|
| ① tải | $z=0{,}5+j1$ | 82,9° | 0,135 | Chấm giao r = 0,5 và x = 1 |
| ② bụng | $z=4{,}27$ | 0° | 0,250 | Về nguồn 0,250 − 0,135 = 0,115λ, quay 82,9° |
| ③ nút | $z=0{,}234$ | 180° | 0,500 | Thêm 0,25λ, quay thêm 180° |
| ④ đầu vào | $z=0{,}276-j0{,}406$ | −133,1° | 0,435 | 3,3λ = 6 × 0,5λ + 0,3λ. Bỏ 6 vòng đủ, quay 0,3 × 720° = 216° |
| ⑤ $y_{in}$ | $y=1{,}147+j1{,}687$ | 46,9° | 0,185 | Đối xứng ④ qua tâm |

- **(a)** $z_L=0{,}5+j1$, $\;\Gamma_L=\frac{-0{,}5+j1}{1{,}5+j1}=\mathbf{0{,}620\angle82{,}9^\circ}$.
- **(b)** VSWR $=\frac{1{,}62}{0{,}38}=\mathbf{4{,}27}$, đúng số r tại ②.
- **(c)** $d_{max}=\mathbf{0{,}115\lambda}$, $d_{min}=\mathbf{0{,}365\lambda}$. Trên đoạn 3,3λ có 7 bụng (0,115λ; 0,615λ; …; 3,115λ) và 6 nút (0,365λ; …; 2,865λ).
- **(d)** $z_{in}=0{,}276-j0{,}406$, nên $\mathbf{Z_{in}=13{,}78-j20{,}28}$ **Ω**. Kiểm bằng công thức $Z_{in}$ của file 01 với $\beta l=1188^\circ\equiv108^\circ$.
- **(e)** $y_{in}=1{,}147+j1{,}687$, nên $\mathbf{Y_{in}=y_{in}/Z_0=0{,}02293+j0{,}03373}$ **S**.

## 5. Câu hỏi hiểu

1. Vì sao đi về nguồn lại quay **theo** chiều kim đồng hồ?
2. Điểm z và điểm y của cùng một tải luôn nằm trên cùng vòng SWR. Vì sao?
3. Tải thuần trở $R<Z_0$ thì tại tải là bụng hay nút điện áp? Còn $R>Z_0$?
4. Dây 0,7λ và dây 0,2λ (cùng tải) cho cùng $Z_{in}$. Số bụng trên hai dây có bằng nhau không?

<details><summary>Đáp án</summary>

1. $\Gamma(d)=\Gamma_Le^{-j2\beta d}$: d tăng thì góc giảm, mà góc giảm là quay theo chiều kim đồng hồ.
2. $\left\vert\frac{y-1}{y+1}\right\vert=\left\vert\frac{1-z}{1+z}\right\vert=\vert\Gamma\vert$. Hai điểm cách tâm như nhau.
3. $R<Z_0$: $\Gamma_L$ thực âm, tải là nút. $R>Z_0$: $\Gamma_L$ thực dương, tải là bụng.
4. Không. Smith bỏ được 0,5λ vì $Z_{in}$ lặp lại, nhưng 0,5λ đó chứa thêm 1 bụng và 1 nút.
</details>

## 6. Tự làm (đáp số để đối chiếu)

Nhãn [Ưu tiên]: bài của thầy hoặc đề thật, làm trước.

**Bài 1 [Ưu tiên] Ex2.1** (Review tr. PDF 3). Chấm Γ rồi đọc z: (a) 0,5; (b) 0,5∠60°; (c) −1; (d) 0,3∠−30°; (e) 0; (f) j.

**Bài 2 [Ưu tiên] HK243 C1(c)** (`test/HK243_1.jpg`): $Z_L=25$ Ω, $Z_0=50$ Ω, dây 1,35λ. Đếm số bụng, nút; tính khoảng cách từ tải tới cực trị gần nhất.

<details><summary>Đáp số bài 1–2</summary>

![Đáp số Ex2.1 và HK243 C1(c)](hinh/smith-1-tl-ex21-hk243.png)

- Ex2.1: (a) $z=3$; (b) $z=1+j1{,}155$ (WTG 0,167); (c) $z=0$; (d) $z=1{,}595-j0{,}526$ (WTG 0,292); (e) $z=1$; (f) $z=j1$ (WTG 0,125).
- HK243: $\Gamma_L=-1/3$ (WTG 0), nên **tải là nút**. VSWR = 2. Bụng ở 0,25λ; 0,75λ; 1,25λ: **3 bụng**. Nút ở 0 (tải); 0,5λ; 1,0λ: **3 nút**, kể cả nút tại tải. Cực trị gần tải nhất là chính tải (d = 0); bụng gần nhất cách tải 0,25λ. Với $V_S=1$ V đỉnh: $V_{max}=0{,}667$ V, $V_{min}=0{,}333$ V.
</details>

**Bài 3. Exercise 3** (slide chung tr. PDF 40–41): $Z_L=150+j75$ Ω, **$Z_0=75$ Ω**, d = 0,05λ. Tìm Γ(d), Z(d), $d_{max}$, $d_{min}$, VSWR.

**Bài 4. Biến thể, đi ngược về tải: Exercise 9 (a–c)** (slide chung tr. PDF 91): dây 15 m, 50 Ω, $\varepsilon_r=2{,}3$, 220 MHz. Máy đo ở đầu dây thấy $Z_{in}=75-j35$ Ω. Tìm VSWR, $Z_L$ (kèm mạch tương đương R, L hoặc C) và $Y_L$.

<details><summary>Đáp số bài 3–4</summary>

![Đáp số Exercise 3 và Exercise 9](hinh/smith-1-tl-ex3-ex9.png)

- Ex3: $z_L=2+j1$ (WTG 0,213). Về nguồn 0,05λ, quay 36°, tới WTG 0,263: $\Gamma(d)=0{,}441-j0{,}073$, $z(d)=2{,}518-j0{,}462$, nên $\mathbf{Z(d)=188{,}9-j34{,}6}$ **Ω** (nhân 75, không phải 50). VSWR = 2,62, $d_{max}=0{,}037\lambda$, $d_{min}=0{,}287\lambda$. Slide ghi 187,5 − j37,5 Ω vì đọc bằng mắt.
- **Ex9, giải chi tiết** (xem nửa phải của hình):

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Bước sóng trên dây: $\lambda=\frac{c}{f\sqrt{\varepsilon_r}}=\frac{3\cdot10^8}{220\cdot10^6\sqrt{2{,}3}}$ | λ = 0,899 m | Sóng trong điện môi chậm hơn $\sqrt{\varepsilon_r}$ lần |
| 2 | Đổi chiều dài ra λ: 15/0,899 = 16,682λ. Bỏ 33 lần 0,5λ | còn 0,182λ | Cứ 0,5λ là đủ 1 vòng, z lặp lại |
| 3 | Chuẩn hóa số đo: $z_{in}=(75-j35)/50$ | $1{,}5-j0{,}7$ | Giấy chỉ có số chuẩn hóa |
| 4 | Chấm $z_{in}$ (giao r = 1,5 và x = −0,7). Kẻ tia ra thang WTG | WTG 0,304 | Điểm xuất phát nằm ở **đầu nguồn**, không phải ở tải |
| 5 | Quay compa tâm O qua $z_{in}$: vòng SWR. Đọc Γ (bước 3, mục 3) | $\Gamma_{in}=0{,}331\angle{-38{,}8^\circ}$ | Dây không tổn hao giữ $\vert\Gamma\vert$ |
| 6 | Vòng SWR cắt trục thực bên phải tại r ≈ 1,99 | **VSWR = 1,99** | Ở đó Γ thực dương (bụng) |
| 7 | Đi **về tải** 0,182λ: WTG = 0,304 − 0,182 = 0,122. Kẻ tia ở 0,122, cắt vòng SWR | quay **ngược** chiều kim đồng hồ 0,182 × 720° = 131° | Máy đo ở đầu dây, tải ở phía bên kia: về tải là WTG giảm |
| 8 | Đọc nhãn điểm vừa tìm | $z_L=0{,}782+j0{,}582$; $\Gamma_L=0{,}331\angle92{,}5^\circ$ (−38,8° + 131,3°) | |
| 9 | Bỏ chuẩn hóa: nhân 50 | $\mathbf{Z_L=39{,}1+j29{,}1}$ **Ω** | |
| 10 | Mạch tương đương: phần ảo dương là cuộn cảm nối tiếp. $L=\frac{X}{2\pi f}=\frac{29{,}1}{2\pi\cdot220\cdot10^6}$ | R = 39,1 Ω nối tiếp **L = 21,0 nH** | Chỉ đúng ở 220 MHz |
| 11 | Đối xứng $z_L$ qua tâm, đọc nhãn là y | $y_L=0{,}823-j0{,}612$ (WTG 0,372) | Quay λ/4 = 180° biến z thành 1/z |
| 12 | Bỏ chuẩn hóa: chia 50 | $\mathbf{Y_L=0{,}0165-j0{,}0122}$ **S** | $Y=y/Z_0$ |

Kiểm bằng công thức $Z_{in}$ của file 01: từ $z_L=0{,}782+j0{,}582$ đi 0,182λ về nguồn ra đúng $1{,}5-j0{,}7$.
</details>

**Bài 5. Nhánh rẽ trên Smith: Example 11** (slide chung tr. PDF 52–54): dây 50 Ω dài 0,6λ, $Z_L=50+j25$ Ω, điện trở 30 Ω mắc song song cách tải 0,3λ. Tìm $Z_{in}$. Đây là bài dạng file 01b, giờ giải bằng hình.

<details><summary>Đáp số bài 5</summary>

![Đáp số Example 11](hinh/smith-1-tl-ex11.png)

| Bước | Nhãn đọc | WTG | Việc, vì sao |
|---|---|---|---|
| ① | $z_L=1+j0{,}5$ | 0,144 | Chấm tải |
| ② | $z_A=0{,}658-j0{,}218$ | 0,444 | Về nguồn 0,3λ, quay 216° |
| ③ | $y_A=1{,}370+j0{,}453$ | 0,194 | Đối xứng qua tâm (song song thì cộng y) |
| ④ | $y_B=3{,}037+j0{,}453$ | 0,242 | Cộng g = 1,667, đi dọc cung b = 0,453 |
| ⑤ | $z_B=0{,}322-j0{,}048$ | 0,491 | Đối xứng qua tâm, về lại z |
| ⑥ | $z_{in}=1{,}974-j1{,}372$ | 0,291 | Về nguồn 0,3λ trên vòng SWR mới |

$\mathbf{Z_{in}=98{,}7-j68{,}6}$ **Ω**. Slide đọc được ≈ 95 − j70 Ω.
</details>

## 7. Lỗi hay gặp

- Quay sai chiều. Về nguồn thì WTG tăng, theo chiều kim đồng hồ.
- Lấy điểm cắt trục thực **bên trái** tâm làm VSWR. Số đó là 1/VSWR.
- Chuẩn hóa bằng 50 Ω khi đề cho $Z_0=75$ Ω.
- Đổi góc ra λ bằng cách chia 360° thay vì 720°.
- Đã đổi sang y nhưng vẫn coi nửa trên là cảm. Với y, nửa trên là $b>0$, tức dung.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 4.1 | Chấm z, đọc Γ (độ lớn, góc) và ngược lại; tìm y bằng đối xứng qua tâm | [ ] |
| 4.2 | Từ $Z_L$ và d tìm $Z(d)$ bằng thang WTG; từ $Z_{in}$ tìm ngược $Z_L$ | [ ] |
| 4.2 | Đọc VSWR, $d_{max}$, $d_{min}$; đếm bụng, nút trên dây dài L | [ ] |
| 4.1, 4.2 | Ghép nhánh rẽ trên Smith: z → y, cộng, y → z | [ ] |

**Nguồn:** Slide chung Ch2 (`lectures/common`): tr. PDF 5–9 (vòng r, x), 14 (quay 2βd), 15–17 (thang đo), 24–35 (ứng dụng A–D), 40–41 (Exercise 3), 42–45 (y), 49–51 (Example 8), 52–54 (Example 11), 91 (Exercise 9). Slide thầy Hiếu Ch2: tr. PDF 7, 11–14, 17–23, 27–30. Review HK261 tr. PDF 3. Đề HK243 (`test/HK243_1.jpg`). Đề cương tr. PDF 3–5. Hình tự vẽ; mọi số tính lại bằng Python.
