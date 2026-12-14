# 02d · Biến áp λ/4 và dây chêm đôi (double stub)

> **Mục tiêu:** phối hợp bằng một đoạn λ/4 (mức A) và bằng hai stub đặt ở vị trí cố định (mức B: hiểu cách vẽ và vùng cấm).
> **Cần trước:** 02a, 02c.

## 0. Đề thi hỏi gì?

| Nội dung | Mức (KE_HOACH 2c) | Ghi chú |
|---|---|---|
| Biến áp λ/4 | A | L.O. 5.2. Cũng là nền cho Wilkinson ở chặng 3 |
| Stub đôi | B | Slide chung tr. 98 có một bài. Học để hiểu, không ưu tiên |

## 1. Hiểu bằng hình

![Biến áp λ/4: đưa tải phức về trục thực rồi quay 180° trên dây Z1](hinh/lam4-1-bai-mau.png)

- Dây λ/4 có trở kháng đặc tính $Z_1$ biến tải R thành $Z_1^2/R$ (file 01). Chọn $Z_1=\sqrt{Z_0R}$ thì nhìn vào thấy đúng $Z_0$.
- Trên Smith (hình b): chuẩn hóa theo $Z_1$, đi λ/4 là quay 180°, z thành 1/z.
- Chỉ dùng thẳng được với tải **thuần trở**. Tải phức: đi trước một đoạn d tới bụng hoặc nút, ở đó trở kháng thuần trở (hình a).
- **Stub đôi:** hai stub đặt ở chỗ cố định (ví dụ stub 1 tại tải, stub 2 cách λ/8). Không phải tìm d như stub đơn, nên hợp để làm bộ chỉnh (tuner). Đổi lại có **vùng cấm**.

## 2. Công thức

| Việc | Công thức | Ghi chú |
|---|---|---|
| Biến áp λ/4 | $Z_1=\sqrt{Z_0R}$ | R thuần trở |
| Tải phức, cách 1 | đi $d_{max}$ tới bụng: $R=Z_0S$, $\;Z_1=Z_0\sqrt S$ | S là VSWR |
| Tải phức, cách 2 | đi $d_{min}$ tới nút: $R=Z_0/S$, $\;Z_1=Z_0/\sqrt S$ | |
| Stub đôi, khoảng cách d | $b_1=-b_L+\dfrac{1\pm\sqrt{(1+t^2)g_L-g_L^2t^2}}{t}$, $\;t=\tan\beta d$ | Pozar (5.22); $g_L+jb_L$ là y tại chỗ stub 1 |
| Vùng cấm | $g_L>\dfrac{1}{\sin^2\beta d}$. Với d = λ/8: $g_L>2$ | Pozar (5.21) |

## 3. Các bước giải

**Biến áp λ/4, tải phức**

| # | Làm gì trên giấy | Vì sao |
|---|---|---|
| 1 | Chấm $z_L$, vẽ vòng SWR, đọc WTG | |
| 2 | Quay về nguồn tới trục thực: bên phải (bụng, z = S) hoặc bên trái (nút, z = 1/S). Đọc d | Ở bụng, nút trở kháng thuần trở |
| 3 | $R=Z_0\,z$; $\;Z_1=\sqrt{Z_0R}$ | Để $Z_1^2/R=Z_0$ |
| 4 | Kiểm: chuẩn hóa R theo $Z_1$, quay 180°, phải ra $Z_0/Z_1$ | Hình b |

**Stub đôi** (stub 1 tại tải, stub 2 cách λ/8)

| # | Làm gì trên giấy | Vì sao |
|---|---|---|
| 1 | Chấm $z_L$, đối xứng qua tâm được $y_L$ | Stub mắc song song nên dùng y |
| 2 | Vẽ vòng g = 1 và **vòng g = 1 quay ngược chiều kim đồng hồ 90°**: tâm (0; 0,5), bán kính 0,5 | Sau stub 1, đi λ/8 về nguồn (quay 90° theo chiều kim đồng hồ) phải tới vòng g = 1. Đi ngược từ đích nên quay ngược chiều |
| 3 | Kiểm vùng cấm: $g_L>2$ thì vòng $g_L$ không cắt vòng quay. Phải chèn đoạn dây trước stub 1 | Stub 1 không đổi g |
| 4 | Từ $y_L$ đi trên vòng $g=g_L$ tới vòng quay: được $y_1$ (2 nghiệm). $b_1=b(y_1)-b_L$ | Stub 1 chỉ đổi b |
| 5 | Quay $y_1$ theo chiều kim đồng hồ 90° (0,125 trên thang WTG) được $y_2$ trên vòng g = 1 | Đoạn λ/8 giữa 2 stub: 720° × 1/8 = 90° |
| 6 | Stub 2: $b_2=-b(y_2)$. Chiều dài hai stub đọc như 02c | Triệt phần ảo |

## 4. Bài mẫu

### 4a. λ/4 cho tải phức (tải của Example 4, slide chung tr. PDF 33–34)

Dây 50 Ω, $Z_L=100+j50$ Ω. Phối hợp bằng biến áp λ/4.

| Điểm | Nhãn | WTG | Việc, vì sao |
|---|---|---|---|
| ① | $z_L=2+j1$ | 0,213 | $\vert\Gamma\vert=0{,}447$, S = 2,618 |
| ② bụng | $z=2{,}618$ | 0,250 | Về nguồn 0,037λ (quay 26,6°): R = 130,9 Ω |
| ②' nút | $z=0{,}382$ | 0,500 | Về nguồn 0,287λ (quay 206,6°): R = 19,1 Ω |
| ③ | theo $Z_1$: 1,618 thành 0,618 | | Chuẩn hóa theo $Z_1=80{,}9$ Ω, quay 180° |

- Cách 1: đoạn dây 0,037λ rồi đoạn λ/4 có $Z_1=\sqrt{50\cdot130{,}9}=$ **80,9 Ω**.
- Cách 2: đoạn dây 0,287λ rồi đoạn λ/4 có $Z_1=$ **30,9 Ω**.
- Kiểm: $80{,}9^2/130{,}9=50{,}0$ Ω; $30{,}9^2/19{,}1=50{,}0$ Ω.

### 4b. Stub đôi: Pozar Ex 5.4 (tr. PDF 263–264)

$Z_L=60-j80$ Ω, $Z_0=50$ Ω, hai stub hở, stub 1 tại tải, cách nhau λ/8.

![Stub đôi Pozar Ex 5.4, hai nghiệm](hinh/stubdoi-1-bai-mau.png)

| Điểm | Nghiệm 1 | Nghiệm 2 | Việc, vì sao |
|---|---|---|---|
| ① $z_L$ | $1{,}2-j1{,}6$ | như trái | |
| ② $y_L$ | $0{,}3+j0{,}4$ (WTG 0,065) | như trái | g = 0,3 < 2: ngoài vùng cấm |
| ③ $y_1$ | $0{,}3+j1{,}714$ (WTG 0,168) | $0{,}3+j0{,}286$ (WTG 0,048) | Đi vòng g = 0,3 tới vòng quay |
| $b_1$, stub hở | +1,314: **0,146λ** | −0,114: **0,482λ** | Đọc như 02c |
| ④ $y_2$ | $1-j3{,}381$ (WTG 0,293) | $1+j1{,}381$ (WTG 0,173) | Quay 90° về nguồn (WTG + 0,125) |
| $b_2$, stub hở | +3,381: **0,204λ** | −1,381: **0,350λ** | |

Kiểm: t = 1, $\sqrt{2\cdot0{,}3-0{,}09}=0{,}714$, $b_1=-0{,}4+1\pm0{,}714$. Pozar ra cùng số.

## 5. Câu hỏi hiểu

1. Vì sao không đặt λ/4 thẳng vào tải phức?
2. Bài 4a có hai cách với $Z_1$ khác nhau. Vì sao cả hai đều đúng?
3. Stub đôi: vì sao vòng phụ là vòng g = 1 quay **ngược** chiều kim đồng hồ?
4. Vì sao $g_L>2$ thì không làm được (khoảng cách λ/8)?

<details><summary>Đáp án</summary>

1. λ/4 biến Z thành $Z_1^2/Z$. Z phức thì $Z_1^2/Z$ cũng phức, không ra $Z_0$ thực.
2. Mỗi cách đưa tải về một R thuần khác nhau, rồi chọn $Z_1=\sqrt{Z_0R}$ riêng. Chọn cách có $Z_1$ dễ làm hoặc d ngắn.
3. Cần $y_2$ trên vòng g = 1, mà $y_2$ là $y_1$ quay 90° theo chiều kim đồng hồ. Lần ngược từ đích: $y_1$ nằm trên vòng g = 1 quay 90° ngược chiều.
4. Stub 1 giữ nguyên g. Vòng $g_L>2$ nằm trong vòng g = 2, mà vòng quay chỉ chạm vòng g = 2 tại một điểm. Không có $y_1$.
</details>

## 6. Tự làm

**Bài 1** (slide chung tr. PDF 63): tải 40 Ω trên dây 50 Ω. Tìm $Z_1$ của biến áp λ/4. Bài công thức, không cần Smith.

**Bài 2 [Ưu tiên] mức B** (slide chung tr. PDF 98, Bài 3): $Z_0=50$ Ω. Stub đôi cách λ/8: stub 1 hở đặt tại tải, stub 2 ngắn mạch. Tìm $l_1$, $l_2$. *Lời đề ghi $Z_L=100+j50$ Ω, hình vẽ ghi $100-j50$ Ω: làm cả hai.*

**Bài 3. Biến thể vùng cấm:** $Z_L=15+j10$ Ω, $Z_0=50$ Ω, stub đôi hở cách λ/8. (a) Chứng tỏ không đặt stub 1 ngay tại tải được. (b) Chèn đoạn dây 0,1λ giữa tải và stub 1, thiết kế lại.

<details><summary>Đáp số</summary>

- Bài 1: $Z_1=\sqrt{50\cdot40}=$ **44,7 Ω**.

![Đáp số bài 2 và 3](hinh/stubdoi-2-tl.png)

Bài 2, theo lời đề ($y_L=0{,}4-j0{,}2$, WTG 0,463):

| Điểm | Nghiệm a | Nghiệm b |
|---|---|---|
| ③ $y_1$ | $0{,}4+j0{,}2$ (WTG 0,037) | $0{,}4+j1{,}8$ (WTG 0,172) |
| $b_1$, stub hở | +0,4: **0,061λ** | +2: **0,176λ** |
| ④ $y_2$ | $1+j1$ (WTG 0,162) | $1-j3$ (WTG 0,297) |
| $b_2$, stub ngắn | −1: **0,125λ** | +3: **0,449λ** |

- Theo hình ($100-j50$): $y_L=0{,}4+j0{,}2$ nằm sẵn trên vòng quay. **Không cần stub 1**, stub 2 ngắn 0,125λ. Nghiệm còn lại: stub 1 hở 0,161λ, stub 2 ngắn 0,449λ.
- Bài 3 (a): $y_L=2{,}308-j1{,}538$, g = 2,31 > 2: trong vùng cấm.
- Bài 3 (b): đi 0,1λ về nguồn (quay 72°): $y=0{,}483-j0{,}766$ (WTG 0,384), g < 2.
  - Nghiệm a: $b_1=+0{,}910$ (hở 0,117λ), $y_1=0{,}483+j0{,}144$ (WTG 0,029), $y_2=1+j0{,}772$ (WTG 0,154), $b_2=-0{,}772$ (hở 0,395λ).
  - Nghiệm b: $b_1=+2{,}622$ (hở 0,192λ), $y_1=0{,}483+j1{,}856$, $y_2=1-j2{,}772$, $b_2=+2{,}772$ (hở 0,195λ).
</details>

## 7. Lỗi hay gặp

- Đặt λ/4 thẳng vào tải phức.
- Kiểm λ/4 trên Smith mà quên chuẩn hóa lại theo $Z_1$.
- Stub đôi: quay vòng phụ theo chiều kim đồng hồ. Vòng phụ quay về phía **tải**.
- Quay vòng phụ 45° thay vì 90°. Trên Smith góc quay là 2βd.
- Không kiểm vùng cấm trước khi vẽ.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 5.2 | Thiết kế λ/4 cho tải thuần trở và tải phức (cả 2 cách) | [ ] |
| 5.2 | (Mức B) Giải stub đôi λ/8 trên Smith, giải thích chiều quay vòng phụ | [ ] |
| 5.2 | (Mức B) Nhận ra vùng cấm và cách khắc phục | [ ] |

**Nguồn:** Slide chung Ch2 (`lectures/common`): tr. PDF 33–34 (Example 4), 63 (λ/4), 98 (Bài 3). Slide thầy Hiếu Ch2 không có phần stub. Pozar mục 5.3 (stub đôi, tr. PDF 261–265; Ex 5.4 tr. 263–264), mục 5.4 (λ/4, tr. 267–268). Đề cương tr. PDF 3–5. Hình tự vẽ; mọi số tính lại bằng Python.
