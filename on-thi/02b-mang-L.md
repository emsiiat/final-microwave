# 02b · Mạng L: phối hợp bằng hai linh kiện L, C

> **Mục tiêu:** dùng Smith tìm 1 phần tử nối tiếp và 1 phần tử song song để biến $Z_L$ thành $Z_0$ (hoặc thành $Z_s^*$). Đây là Net_G của Câu 3.
> **Cần trước:** 02a (chấm z, lấy y bằng đối xứng qua tâm).

## 0. Đề thi hỏi gì?

| Nguồn | Ý hỏi |
|---|---|
| Review Q3(c) (tr. PDF 7) | Net_G: mạng L tập trung ở ngõ vào transistor |
| Slide chung tr. 83, Câu 1(e) | Mạng L/C gắn ngay trước anten 75 Ω |
| Slide chung tr. 102, Câu 2(b) | $Z_L=40+j40$ Ω, mạng L, C "kiểu Γ" |
| Slide chung tr. 100, Bài 5 | Phối hợp nguồn phức bằng phần tử tập trung |

## 1. Hiểu bằng hình

![Quy tắc đi trên Smith cho phần tử nối tiếp, song song và vùng cấm](hinh/mangL-0-quy-tac.png)

- Mỗi linh kiện L, C chỉ thêm **phần ảo**. Phần thực giữ nguyên.
- **Nối tiếp** cộng $jx$ vào z, nên đi trên **vòng r**. **Song song** cộng $jb$ vào y, nên đi trên **vòng g**.
- Giấy của mình chỉ có lưới Z. Muốn mắc song song: nhảy sang điểm y (đối xứng qua tâm), đọc lưới như g, b, đi xong thì nhảy về z.
- **Chiều đi:** phần ảo của nhãn đang đọc tăng thì đi theo chiều kim đồng hồ. L nối tiếp và C song song làm phần ảo tăng. C nối tiếp và L song song làm phần ảo giảm.
- **Vòng ảnh** (nét đứt): vòng qua tâm, tiếp xúc mút trái. Tâm $(-0{,}5;0)$, bán kính 0,5. Đây là đích của phần tử thứ nhất: từ đó, phần tử thứ hai đi thẳng về tâm được.
- **Hai kiểu** (vẽ từ nguồn bên trái sang tải bên phải). **Kiểu Γ**: song song phía nguồn, nối tiếp sát tải. **Kiểu ⅂**: nối tiếp phía nguồn, song song sát tải.
- **Vùng cấm** (hình c): $r_L>1$ thì không dùng được kiểu Γ. $g_L>1$ thì không dùng được kiểu ⅂.

## 2. Công thức

| Việc | Công thức | Ghi chú |
|---|---|---|
| Nối tiếp | $z'=z+jx_1$. L: $x=\omega L/Z_0$. C: $x=-1/(\omega CZ_0)$ | $x_1>0$ là L |
| Song song | $y'=y+jb_2$. C: $b=\omega CZ_0$. L: $b=-Z_0/(\omega L)$ | $b_2>0$ là C |
| Kiểu ⅂ | $B=\pm\sqrt{g_L(1-g_L)}$, $\;b_2=B-b_L$, $\;x_1=B/g_L$ | cần $g_L\le1$ |
| Kiểu Γ | $X=\pm\sqrt{r_L(1-r_L)}$, $\;x_1=X-x_L$, $\;b_2=X/r_L$ | cần $r_L\le1$ |
| Ra linh kiện | Nối tiếp: L = X/ω, C = 1/(ω\|X\|). Song song: C = B/ω, L = 1/(ω\|B\|) | $X=x\,Z_0$, $\;B=b/Z_0$, $\;\omega=2\pi f$ |

Ký hiệu như slide: $x_1$ là phần tử nối tiếp, $b_2$ là phần tử song song (số 1, 2 chỉ là tên). Dấu ± cho 2 nghiệm. Dùng công thức để kiểm số đọc trên giấy.

## 3. Các bước giải (kiểu ⅂)

| # | Làm gì trên giấy | Vì sao |
|---|---|---|
| 1 | Chuẩn hóa, chấm $z_L$. Xem hình (c) để chọn kiểu | Kiểu ⅂ cần $g_L\le1$ |
| 2 | Vẽ vòng ảnh bằng compa | Đích của phần tử thứ nhất |
| 3 | Đối xứng $z_L$ qua tâm được $y_L$ | Phần tử sát tải mắc song song, song song thì cộng y |
| 4 | Đi trên vòng $g=g_L$ tới vòng ảnh được $y_t$. Hai giao điểm là hai nghiệm. $b_2=b_t-b_L$ | Song song giữ g, chỉ đổi b |
| 5 | Đối xứng $y_t$ qua tâm được $z_t$, nằm đúng trên vòng r = 1 | Phần tử kế tiếp nối tiếp, phải về z |
| 6 | Đi trên vòng r = 1 về tâm: $x_1=-x_t$ | Triệt phần ảo còn lại thì z = 1 |
| 7 | Đổi ra L, C; vẽ sơ đồ | Đề hỏi giá trị linh kiện |

**Kiểu Γ:** bước 3–6 thành: đi trên vòng $r=r_L$ tới vòng ảnh được $z_t$ ($x_1=x_t-x_L$). Đối xứng qua tâm được $y_t$ trên vòng g = 1. Đi vòng g = 1 về tâm ($b_2=-b_t$).
Dùng giấy ZY (thầy Hiếu tr. PDF 14) thì không cần nhảy qua tâm. Kết quả như nhau.

## 4. Bài mẫu (slide chung tr. PDF 73–75; thầy Hiếu tr. PDF 39–41)

$Z_L=10-j40$ Ω, $Z_0=50$ Ω, $\omega=10^9$ rad/s. Thiết kế mạng L có phần tử song song sát tải (kiểu ⅂).

![Bài mẫu mạng L kiểu ⅂, hai nghiệm](hinh/mangL-1-bai-mau.png)

| Điểm | Nghiệm 1 | Nghiệm 2 | Việc, vì sao |
|---|---|---|---|
| ① | $z=0{,}2-j0{,}8$ | như nghiệm 1 | Chuẩn hóa 10/50, −40/50 |
| ② | $y=0{,}294+j1{,}176$ | như nghiệm 1 | Đối xứng qua tâm. $g_L=0{,}294\le1$ nên kiểu ⅂ được |
| ③ | $y=0{,}294+j0{,}456$ | $y=0{,}294-j0{,}456$ | Đi vòng g = 0,294, b giảm (ngược chiều kim đồng hồ) tới vòng ảnh |
| ④ | $z=1-j1{,}549$ | $z=1+j1{,}549$ | Đối xứng qua tâm, rơi trên vòng r = 1 |
| ⑤ | tâm | tâm | Nghiệm 1: x tăng (L). Nghiệm 2: x giảm (C) |

- **Nghiệm 1:** $b_2=0{,}456-1{,}176=-0{,}721$, $B=-0{,}01442$ S: **L song song 69,4 nH**. $x_1=+1{,}549$, X = 77,5 Ω: **L nối tiếp 77,5 nH**.
- **Nghiệm 2:** $b_2=-0{,}456-1{,}176=-1{,}632$: **L song song 30,6 nH**. $x_1=-1{,}549$, X = −77,5 Ω: **C nối tiếp 12,9 pF**.
- Kiểm: $B=\pm\sqrt{0{,}294\cdot0{,}706}=\pm0{,}456$. Tính lại $z_{in}$ của cả mạch: đúng bằng 1 cho cả hai nghiệm.

```
dây 50 Ω ──[nối tiếp]──┬── ZL = 10 − j40 Ω
                       │
                  [song song]
                       │
                     mass
```

## 5. Câu hỏi hiểu

1. Vì sao phần tử song song đi trên vòng g, không phải vòng r?
2. $Z_L=75$ Ω trên dây 50 Ω. Vì sao kiểu Γ (nối tiếp sát tải) không làm được?
3. Hai nghiệm của bài mẫu đều đúng. Chọn nghiệm nào?
4. Thêm L song song: điểm y đi lên hay xuống? Điểm z thì sao?

<details><summary>Đáp án</summary>

1. Song song thì dẫn nạp cộng: $y'=y+jb$, g không đổi. Vòng g là các điểm cùng g.
2. Sau nối tiếp, $z=1{,}5+jx$ nên $g=\frac{1{,}5}{2{,}25+x^2}\le0{,}667$. Phần tử song song không đổi g, nên không bao giờ tới g = 1.
3. Cả hai cho $Z_{in}=50$ Ω ở tần số thiết kế. Chọn theo linh kiện dễ làm, dải thông (Pozar Ex 5.1 so sánh), có cần tụ nối tiếp chặn DC hay không.
4. $b=-Z_0/(\omega L)<0$: điểm y đi xuống. Điểm z đối xứng nên đi lên, tức cảm hơn. Thêm L thì trở kháng cảm hơn, hợp lý.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: làm trước.

**Bài 1 [Ưu tiên]** (slide chung tr. PDF 70–72): cùng $Z_L=10-j40$ Ω, $\omega=10^9$ rad/s, nhưng **nối tiếp sát tải** (kiểu Γ).

**Bài 2 [Ưu tiên]** (slide chung tr. PDF 102, Câu 2b): dây 50 Ω, $Z_L=40+j40$ Ω, kiểu Γ. Đề không cho f: ghi X, B và loại linh kiện.

<details><summary>Đáp số bài 1–2</summary>

![Đáp số bài 1 và 2](hinh/mangL-2-tl-12.png)

| Điểm | Bài 1 (a) | Bài 1 (b) | Bài 2 (a) | Bài 2 (b) |
|---|---|---|---|---|
| ① $z_L$ | $0{,}2-j0{,}8$ | | $0{,}8+j0{,}8$ | |
| ② $z_t$ (vòng $r_L$ cắt vòng ảnh) | $0{,}2-j0{,}4$ | $0{,}2+j0{,}4$ | $0{,}8+j0{,}4$ | $0{,}8-j0{,}4$ |
| ③ $y_t$ (đối xứng) | $1+j2$ | $1-j2$ | $1-j0{,}5$ | $1+j0{,}5$ |
| $x_1$ | +0,4: L 20 nH | +1,2: L 60 nH | −0,4: X = −20 Ω (C) | −1,2: X = −60 Ω (C) |
| $b_2$ | −2: L 25 nH | +2: C 40 pF | +0,5: B = +0,01 S (C) | −0,5: B = −0,01 S (L) |
</details>

**Bài 3** (slide chung tr. PDF 83, Câu 1e): anten $Z_A=75$ Ω, dây 50 Ω, 3 GHz. Mạng L/C gắn ngay trước anten. Tìm L, C, vẽ sơ đồ.

**Bài 4. Biến thể, đích không phải tâm** (slide chung tr. PDF 100, Bài 5): nguồn $v_s=5\sin\omega t$ V, $Z_s=15+j30$ Ω, 2,4 GHz, dây 75 Ω, tải 75 Ω. (a) Công suất trên tải (dBm). (b) Chèn mạng tập trung giữa nguồn và dây để công suất tải lớn nhất; tính lại công suất. *Gợi ý:* công suất lớn nhất khi nguồn nhìn vào thấy $Z_s^*$ (phối hợp liên hợp); khi đó $P=V_s^2/(8R_s)$, $V_s$ là biên độ đỉnh.

<details><summary>Đáp số bài 3–4</summary>

![Đáp số bài 3 và 4](hinh/mangL-3-tl-34.png)

- Bài 3: $z_A=1{,}5$ nằm trong vòng r = 1, **chỉ dùng được kiểu ⅂**. $y_A=0{,}667$; $y_t=0{,}667\pm j0{,}471$; $z_t=1\mp j0{,}707$.
  - (a) $b_2=+0{,}471$: **C song song 0,500 pF** sát anten; $x_1=+0{,}707$: **L nối tiếp 1,876 nH**.
  - (b) $b_2=-0{,}471$: **L song song 5,627 nH**; $x_1=-0{,}707$: **C nối tiếp 1,501 pF**.
- Bài 4 (a): $I=\frac{5}{90+j30}$, $P=\frac12\vert I\vert^2\cdot75=0{,}104$ W = **20,18 dBm**.
- Bài 4 (b): dây đã phối hợp nên đầu dây luôn là z = 1 (với $Z_0=75$). Đích $z_s^*=0{,}2-j0{,}4$, có $y=1+j2$: nằm sẵn trên vòng g = 1.
  - Nghiệm A (1 linh kiện): **C song song 1,768 pF** ngay ở đầu ra nguồn ($b=+2$).
  - Nghiệm B: **L song song 2,487 nH** phía dây ($b=-2$), rồi **C nối tiếp 1,105 pF** phía nguồn ($x=-0{,}8$).
  - $P=\frac{25}{8\cdot15}=0{,}208$ W = **23,19 dBm**, gấp đôi (+3 dB).
</details>

## 7. Lỗi hay gặp

- Cộng $jb$ vào z. Song song phải cộng vào y.
- Đi sai chiều. Kiểm lại: L nối tiếp, C song song thì phần ảo tăng.
- Bỏ chuẩn hóa sai: $X=x\,Z_0$ nhưng $B=b/Z_0$.
- Dùng f thay cho $\omega=2\pi f$. Bài mẫu cho sẵn ω.
- Chọn kiểu trong vùng cấm: đi mãi không cắt vòng ảnh.
- Vẽ sơ đồ ngược. Phần tử đi trước trên Smith nằm **sát tải**.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 5.1 | Chọn kiểu Γ hay ⅂ theo vị trí $z_L$ (vùng cấm) | [ ] |
| 5.1 | Đi đúng vòng, đúng chiều trên giấy chỉ có lưới Z | [ ] |
| 5.1 | Tìm đủ 2 nghiệm, đổi ra L, C, vẽ sơ đồ | [ ] |
| 5.1 | Phối hợp tới đích khác tâm ($Z_s^*$) | [ ] |

**Nguồn:** Slide chung Ch2 (`lectures/common`): tr. PDF 46–48 (Example 7), 64–66 (phần tử song song), 69–75 (mạng L), 83, 100, 102. Slide thầy Hiếu Ch2: tr. PDF 14 (giấy ZY), 24–25, 34–41. Pozar mục 5.1, Ex 5.1 (tr. PDF 251–252). Review HK261 tr. PDF 7. Đề cương tr. PDF 3–5. Hình tự vẽ; mọi số tính lại bằng Python.
