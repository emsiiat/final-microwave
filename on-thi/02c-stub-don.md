# 02c · Phối hợp bằng một dây chêm (single stub)

> **Mục tiêu:** tìm vị trí d và chiều dài l của một dây chêm hở hoặc ngắn mạch, mắc song song, để phối hợp tải với dây. Dạng này có ở Câu 1 và ở Net_D của Câu 3.
> **Cần trước:** 02a (quay, thang WTG, đối xứng qua tâm), 02b (đi trên vòng g).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| HK241 C1(b–c) | Stub hở song song để công suất tải lớn nhất; công suất trước và sau |
| HK243 C1(d) | Stub hở để Γ nhìn về tải là 0,5∠−30°; chọn stub ngắn nhất |
| Review Q3(c), Câu 3 các đề | Net_D: đoạn dây + stub hở ở ngõ ra transistor |

## 1. Hiểu bằng hình

![Dây chêm trên Smith và ý tưởng phối hợp](hinh/stub-0-y-tuong.png)

- **Stub** (dây chêm): đoạn dây có cuối hở mạch (open) hoặc ngắn mạch (short), mắc **song song** vào dây chính. Song song nên làm việc với **y**.
- Dẫn nạp nhìn vào stub thuần ảo, $y=jb$, nên nằm trên **vòng ngoài** (hình a).
  - Stub hở: cuối stub y = 0, ở **mút trái** (WTG 0).
  - Stub ngắn: cuối stub y = ∞, ở **mút phải** (WTG 0,25).
  - Stub dài thêm l thì quay thêm l theo chiều kim đồng hồ, giống đi dọc dây ở 02a.
- **Ý tưởng** (hình b): stub chỉ cộng jb, không đổi g. Vậy trước hết đi dọc dây từ tải một đoạn d tới chỗ **g = 1**, tức $y=1+jb$. Tại đó mắc stub cho $-jb$. Tổng y = 1: phối hợp.
- Vòng SWR cắt vòng g = 1 tại 2 điểm, nên có **2 nghiệm**.

## 2. Công thức

| Việc | Công thức | Trên giấy |
|---|---|---|
| Điểm trên vòng g = 1 | $y_d=1\pm j\dfrac{2\vert\Gamma\vert}{\sqrt{1-\vert\Gamma\vert^2}}$ | Giao vòng SWR với vòng r = 1 (đọc là g) |
| Vị trí stub | $d=\mathrm{WTG}(y_d)-\mathrm{WTG}(y_L)$, âm thì cộng 0,5 | Đọc thang WTG |
| Stub hở | $y=j\tan\beta l$, $\;l=\dfrac{\arctan b}{360^\circ}\lambda$ (âm thì cộng 0,5λ) | l = WTG(điểm $jb$) − 0 |
| Stub ngắn | $y=-j\cot\beta l$, $\;l=\dfrac{\arctan(-1/b)}{360^\circ}\lambda$ (âm thì cộng 0,5λ) | l = WTG(điểm $jb$) − 0,25 |
| Kiểm d | $y(d)=\dfrac{y_L+jt}{1+jy_Lt}$, $\;t=\tan\beta d$ | Công thức $Z_{in}$ của file 01, thay z bằng y |

Điều kiện: dây và stub không tổn hao, cùng $Z_0$. Khác $Z_0$: xem câu hỏi hiểu 3.

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì trên giấy | Vì sao |
|---|---|---|
| 1 | Chuẩn hóa, chấm $z_L$, vẽ vòng SWR. Đối xứng qua tâm được $y_L$; đọc WTG | Stub mắc song song nên làm với y |
| 2 | Tô vòng g = 1 (vòng r = 1, đọc là g) | Đích của bước đi dọc dây |
| 3 | Từ $y_L$ quay theo chiều kim đồng hồ tới 2 giao điểm với vòng g = 1. Đọc $y_d=1\pm jb$ và WTG | Đi về nguồn là chiều kim đồng hồ |
| 4 | $d$ = WTG($y_d$) − WTG($y_L$) | Thang WTG đo sẵn quãng đường |
| 5 | Stub cần $b_{stub}=-b$. Chấm điểm $jb_{stub}$ trên vòng ngoài, đọc WTG | Tổng $1+jb-jb=1$ |
| 6 | Stub hở: l = WTG − 0. Stub ngắn: l = WTG − 0,25. Âm thì cộng 0,5 | Hai loại xuất phát ở hai mút khác nhau |
| 7 | Chọn nghiệm theo đề. Kiểm d, l bằng công thức | Đọc giấy lệch ±0,005λ là bình thường |

## 4. Bài mẫu: Example 9–10 (slide chung tr. PDF 64–68)

Dây 50 Ω, $Z_L=25-j50$ Ω, f = 100 MHz. Phối hợp bằng một phần tử song song: stub ngắn, stub hở, hoặc L/C tập trung.

![Bài mẫu stub đơn, hai nghiệm](hinh/stub-1-bai-mau.png)

| Điểm | Nghiệm 1 | Nghiệm 2 | Vì sao |
|---|---|---|---|
| ① $z_L$ | $0{,}5-j1$ | như trái | Chuẩn hóa |
| ② $y_L$ | $0{,}4+j0{,}8$ (WTG 0,115) | như trái | Đối xứng qua tâm; $\vert\Gamma\vert=0{,}620$ |
| ③ $y_d$ | $1+j1{,}581$ (WTG 0,178) | $1-j1{,}581$ (WTG 0,322) | Quay về nguồn tới vòng g = 1 |
| d | 0,178 − 0,115 = **0,063λ** | 0,322 − 0,115 = **0,207λ** | |
| $b_{stub}$ | −1,581 (WTG 0,340) | +1,581 (WTG 0,160) | Triệt phần ảo |
| Stub ngắn | 0,340 − 0,25 = **0,090λ** | 0,160 − 0,25 + 0,5 = **0,410λ** | Từ WTG 0,25 |
| Stub hở | **0,340λ** | **0,160λ** | Từ WTG 0 |
| L, C ở 100 MHz | $B=-0{,}0316$ S: **L = 50,3 nH** | **C = 50,3 pF** | Như 02b: $B=b/Z_0$ |

Kiểm: $b=\frac{2\cdot0{,}620}{\sqrt{1-0{,}620^2}}=1{,}581$. Slide ghi 0,063λ với 50 nH, 0,207λ với 50 pF, stub ngắn 0,09λ và 0,410λ. Khớp.

## 5. Câu hỏi hiểu

1. Vì sao phải dừng ở vòng g = 1 rồi mới mắc stub?
2. Stub hở dài λ/4 có y bằng bao nhiêu? Stub ngắn dài λ/4?
3. Slide chung tr. 76–79 dùng stub $Z_{0s}=100$ Ω trên dây 50 Ω. Bước nào đổi?
4. Đề không nói chọn nghiệm nào. Chọn sao?

<details><summary>Đáp án</summary>

1. Stub chỉ cộng jb, không đổi g. Muốn tổng y = 1 thì g phải bằng 1 từ trước.
2. Hở λ/4: $y=j\tan90^\circ=\infty$, như ngắn mạch. Ngắn λ/4: y = 0, như hở mạch. Trên vòng ngoài, λ/4 là nửa vòng.
3. Bước 1–4 giữ nguyên (chuẩn hóa theo 50 Ω). Stub cần $B=b/50$. Chuẩn hóa theo stub: $b'=B\cdot100=2b$. Tìm l với b'. Slide: b = 2,732 thành b' = 5,464, stub ngắn 0,471λ (slide đọc được 0,469λ).
4. Thường chọn d nhỏ nhất: stub gần tải thì dải thông rộng hơn, đoạn dây có sóng đứng ngắn hơn (Pozar mục 5.2). Đề hỏi "stub ngắn nhất" thì so l.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK241 C1(b–c)** (`test/HK241.pdf`): dây 50 Ω dài 0,71λ; nguồn 50 Ω, hở mạch 5 V; $Z_L$ lấy từ câu (a) (file 01, Bài 5). (b) Stub hở để công suất tải lớn nhất. (c) Công suất tải trước và sau phối hợp.

**Bài 2 [Ưu tiên] HK243 C1(d)** (`test/HK243_1.jpg`): $Z_L=25$ Ω, $Z_0=50$ Ω. Stub hở "nối giữa đường truyền chính và tải" sao cho Γ ở cuối đường truyền chính nhìn về tải là 0,5∠−30°. Chọn stub ngắn nhất. *Đề có vấn đề; thử tự phát hiện.*

<details><summary>Đáp số bài 1–2</summary>

- HK241: $z_L=0{,}893+j1{,}413$; $y_L=0{,}320-j0{,}506$ (WTG 0,42). Nghiệm 1: d = 0,256λ, stub hở 0,344λ. Nghiệm 2: d = 0,404λ, stub hở 0,156λ. (c) Trước 40 mW, sau 62,5 mW. Số 8 V/2 V của đề không khớp với nguồn 5 V. Lời giải đầy đủ: [chua-de/HK241-C1.md](chua-de/HK241-C1.md).
- HK243(d): cách làm chuẩn (đoạn dây rồi stub) không ra, vì trên vòng SWR của tải g chỉ từ 0,5 đến 2, còn đích cần g = 0,354. Giả thiết stub tại tải rồi thêm đoạn dây: stub hở 0,145λ, đoạn dây 0,332λ. Lời giải đầy đủ: [chua-de/HK243-C1.md](chua-de/HK243-C1.md).
</details>

**Bài 3** (slide chung tr. PDF 99, Bài 4): nguồn $R_s=50$ Ω, $V_s=2$ V hiệu dụng, dây 50 Ω dài 2,2λ, $Z_L=30-j20$ Ω. (a) Thiết kế stub hở giữa tải và dây để công suất tải lớn nhất. (b) Tính công suất đó.

**Bài 4. Biến thể: tìm lỗi thiết kế** (slide chung tr. PDF 94–96): dây 50 Ω, $Z_L=30-j40$ Ω, stub ngắn dài 0,1136λ đặt cách tải 0,2083λ. (a) $\Gamma_L$, SWR. (b) $y_L$ trên Smith. (c) Vị trí $V_{max}$, $V_{min}$. (d) y tại chỗ đặt stub. (e) y của stub. (f) y tổng và SWR phía nguồn. (g) Sai ở đâu, sửa thế nào?

<details><summary>Đáp số bài 3–4</summary>

![Đáp số bài 3 và 4](hinh/stub-2-tl.png)

| Điểm | Bài 3 | Bài 4 |
|---|---|---|
| ① $z_L$ | $0{,}6-j0{,}4$ | $0{,}6-j0{,}8$: $\Gamma_L=0{,}5\angle{-90^\circ}$, SWR = 3 |
| ② $y_L$ | $1{,}154+j0{,}769$ (WTG 0,168) | $0{,}6+j0{,}8$ (WTG 0,125) |
| ③ $y_d$ | $1-j0{,}730$ (WTG 0,347): d = 0,179λ | tại 0,2083λ: $1-j1{,}155$ (WTG 0,333) |
| Stub | cần $+j0{,}730$: stub hở **0,100λ** | stub 0,1136λ cho $-j1{,}155$ |
| Kết quả | Nghiệm 2: d = 0,485λ, stub hở 0,400λ | ④ tổng $1-j2{,}309$: SWR 7,19 |

- Bài 3 (b): $P_{max}=\frac{V_s^2}{4R_s}=$ **20 mW**. Trước phối hợp chỉ có $20(1-0{,}343^2)=17{,}6$ mW.
- Bài 4 (c): $d_{min}=0{,}125\lambda$, $d_{max}=0{,}375\lambda$, cộng thêm bội 0,5λ.
- Bài 4 (g): thiết kế lấy d của nghiệm 2 ghép với l của nghiệm 1, nên stub cộng **cùng dấu** thay vì triệt. Sửa: giữ d = 0,2083λ, stub ngắn **0,3864λ**; hoặc giữ stub 0,1136λ, dời về **d = 0,0417λ**.
</details>

Luyện thêm: Example 13 (slide chung tr. PDF 80) có lời giải trên slide. Kiểm bằng Python: d = 0,104λ với stub ngắn 0,173λ; hoặc d = 0,314λ với stub ngắn 0,327λ.

## 7. Lỗi hay gặp

- Làm stub với z. Stub mắc song song, phải dùng y.
- Đo chiều dài stub ngắn từ WTG 0, hoặc stub hở từ 0,25.
- Lấy $b_{stub}=+b$ (cùng dấu). Đây chính là lỗi của Bài 4.
- Quay ngược chiều khi tìm d. Về nguồn là chiều kim đồng hồ.
- Được l âm mà quên cộng 0,5λ.
- Máy tính để radian khi bấm arctan rồi chia 360°.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 5.2 | Tìm d, l cho stub hở và stub ngắn, đủ 2 nghiệm | [ ] |
| 5.2 | Đọc chiều dài stub trên vòng ngoài từ đúng điểm xuất phát | [ ] |
| 5.2 | Kiểm một thiết kế có sẵn: y tổng, SWR sau stub | [ ] |
| 4.2, 5.2 | Tính công suất tải trước và sau phối hợp | [ ] |

**Nguồn:** Slide chung Ch2 (`lectures/common`): tr. PDF 64–68 (Example 9, 10), 76–81 (stub 100 Ω, Example 13, Summary 3), 94–96, 99. Slide thầy Hiếu Ch2 không có phần stub. Pozar mục 5.2: Ex 5.2 tr. PDF 255–256, công thức tr. 261. Đề HK241 (`test/HK241.pdf` tr. 1), HK243 (`test/HK243_1.jpg`). Đề cương tr. PDF 3–5. Hình tự vẽ; mọi số tính lại bằng Python.
