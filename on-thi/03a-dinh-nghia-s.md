# 03a · Sóng a, b và định nghĩa ma trận S

> **Mục tiêu:** hiểu $S_{ij}$ là gì, đo thế nào, đọc được ý nghĩa vật lý của từng phần tử; đổi $|S|$ sang tỉ số công suất và dB. Đây là nền của mọi ý trong Câu 2.
> **Cần trước:** file 01 (sóng tới $V^+$, sóng phản xạ $V^-$, Γ, công suất $\frac{|V|^2}{2Z_0}$), file 00 (số phức, dB).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| HK241 C2(b) (1đ) | Giải thích ý nghĩa $S_{ij}$ khi i = j và khi i ≠ j; nêu ứng dụng của mạng 3 cửa |
| HK241, HK242, HK243 C2, review Wilkinson | Đề cho sẵn [S]; phải đọc từng phần tử để tính công suất ra tải |
| HK242, HK243 C3 | File .s2p của transistor: đọc $S_{21}$ ra độ lợi (dB) |

## 1. Hiểu bằng hình

![Sóng a, b ở các cổng, cách đo S11 và S21, công suất](hinh/s-0-song-ab.png)

- **Cổng** (port): chỗ nối mạng với bên ngoài, gồm một đường dây $Z_0$. Ở mỗi cổng có **2 sóng**: sóng đi vào mạng $a$ (xanh) và sóng đi ra $b$ (cam).
- Đó chính là sóng tới $V^+$ và sóng phản xạ $V^-$ của file 01, chỉ chia thêm $\sqrt{Z_0}$. Chia như vậy để $\frac12|a|^2$ đúng bằng công suất sóng tới, tính bằng W.
- **Mặt phẳng tham chiếu** (reference plane, nét xám đứt): vị trí trên dây cổng nơi ta đo a, b. Dời nó đi thì pha của a, b đổi (file 03c).
- **Ma trận S** (scattering matrix, ma trận tán xạ) nối sóng ra với sóng vào: $b=S\,a$. Với 2 cổng:
  - $b_1=S_{11}a_1+S_{12}a_2$
  - $b_2=S_{21}a_1+S_{22}a_2$
- Đọc chỉ số: $S_{ij}$ là **ra ở i, vào ở j**. Hàng là cổng ra, cột là cổng vào. $S_{21}$: vào cổng 1, ra cổng 2.
- **Cách đo** (hình b): đưa sóng vào cổng j. Mọi cổng khác gắn **tải phối hợp $Z_0$**, để chúng nuốt hết sóng ra và không gửi gì ngược lại ($a_k=0$). Khi đó $S_{ij}=b_i/a_j$. Máy VNA (vector network analyzer) đo đúng như vậy.
- **Vì sao không dùng Z, Y như môn Mạch?** Muốn đo Z, Y phải hở mạch hoặc ngắn mạch các cổng. Ở siêu cao tần khó tạo hở/ngắn mạch thật (luôn có L, C ký sinh). Hở/ngắn mạch còn gây sóng đứng, có thể làm transistor dao động và hỏng. S chỉ cần tải $Z_0$, nên đo được.
- Hình (c): công suất tới cổng 1 tách thành 3 phần: phản xạ về ($|S_{11}|^2$), truyền ra cổng 2 ($|S_{21}|^2$), mất trong mạng (phần còn lại).

## 2. Công thức

| Đại lượng | Công thức | Ghi chú |
|---|---|---|
| Sóng chuẩn hóa | $a=\dfrac{V^+}{\sqrt{Z_0}}$, $\;b=\dfrac{V^-}{\sqrt{Z_0}}$ | đơn vị $\sqrt{\text{W}}$ |
| Từ V, I ở cổng | $a=\dfrac{V+Z_0I}{2\sqrt{Z_0}}$, $\;b=\dfrac{V-Z_0I}{2\sqrt{Z_0}}$ | I là dòng **đi vào** cổng |
| Định nghĩa | $S_{ij}=\left.\dfrac{b_i}{a_j}\right\vert_{a_k=0,\ k\neq j}$ | các cổng khác gắn $Z_0$ |
| Công suất thực vào cổng | $P=\tfrac12\left(\vert a\vert^2-\vert b\vert^2\right)$ | a, b là biên độ đỉnh |
| Tỉ số công suất | $\vert S_{ii}\vert^2=\dfrac{P_{\text{phản xạ ở }i}}{P_{\text{tới }i}}$, $\;\vert S_{ij}\vert^2=\dfrac{P_{\text{ra ở }i}}{P_{\text{tới }j}}$ | các cổng khác phối hợp |
| Đổi dB | $\vert S\vert_{\text{dB}}=20\log_{10}\vert S\vert$ | 20, vì $\vert S\vert$ là tỉ số biên độ |
| Return loss | $RL=-20\log\vert S_{ii}\vert$ | số dương; lớn là phối hợp tốt |
| Insertion loss | $IL=-20\log\vert S_{ij}\vert$ | số dương; nhỏ là truyền tốt |
| Nguồn nội trở $Z_0$ | $V_1^+=\dfrac{V_s}{2}$, $\;P_{\text{tới}}=\dfrac{\vert V_s\vert^2}{8Z_0}$ | như file 01 mục 4 |

- Kiểm công thức từ V, I: $V=V^++V^-$, $Z_0I=V^+-V^-$. Cộng lại: $V+Z_0I=2V^+$.
- Điều kiện: mọi cổng cùng trở kháng chuẩn $Z_0$ (đề thường cho 50 Ω hoặc 75 Ω). Biên độ đỉnh như file 00; nếu dùng hiệu dụng thì bỏ thừa số ½ trong công suất.
- $S_{ij}$ là số phức: mô-đun cho biết **bao nhiêu**, pha cho biết sóng ra **trễ hay sớm** bao nhiêu so với sóng vào.

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Ghi $Z_0$ của các cổng. Ở mỗi cổng vẽ hai mũi tên: a vào, b ra | S chỉ có nghĩa khi đã chọn $Z_0$ và mặt phẳng tham chiếu |
| 2 | Đọc $S_{ij}$ theo cột: cột j là các sóng ra khi chỉ cổng j được kích | Đúng định nghĩa: $a_j=1$, các a khác bằng 0 |
| 3 | $S_{ii}$: hệ số phản xạ ở cổng i khi các cổng khác phối hợp. $S_{ij}$ (i ≠ j): hệ số truyền từ j sang i | Sóng ra ở chính cổng vào là phản xạ; ra ở cổng khác là truyền |
| 4 | Đổi sang công suất: bình phương mô-đun | Công suất tỉ lệ với $\vert a\vert^2$, $\vert b\vert^2$ |
| 5 | Đổi sang dB: $20\log\vert S\vert$ | Bình phương đã nằm trong số 20 |
| 6 | Kiểm thụ động: tổng mỗi cột $\sum_i\vert S_{ij}\vert^2\le1$ | Mạng không có nguồn thì không thể ra nhiều hơn vào |
| 7 | Có nguồn cụ thể: $P_{\text{tới}}=\vert V_s\vert^2/(8Z_0)$, rồi nhân với các tỉ số ở bước 4 | Nguồn nội trở $Z_0$ luôn phát sóng tới $V_s/2$ |

## 4. Bài mẫu: Example 4 (slide chung tr. PDF 17) có thêm nguồn

Mạng 2 cửa, $Z_0=50$ Ω:
$$[S]=\begin{bmatrix}0{,}15\angle0^\circ & 0{,}85\angle{-45^\circ}\\ 0{,}85\angle45^\circ & 0{,}2\angle0^\circ\end{bmatrix}$$
Cổng 2 gắn tải 50 Ω. Thêm số tự đặt để tính được công suất: cổng 1 nối nguồn $V_s=2$ V (đỉnh), nội trở 50 Ω. Tìm sóng, điện áp, công suất ở hai cổng; RL, IL.

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Sóng tới cổng 1 | $V_1^+=V_s/2=1\angle0^\circ$ V | Nguồn nội trở $Z_0$ (file 01 mục 4) |
| 2 | Cổng 2 gắn 50 Ω | $a_2=0$ | Tải phối hợp nuốt hết sóng ra, không dội lại |
| 3 | Sóng phản xạ ở cổng 1 | $V_1^-=S_{11}V_1^+=0{,}15\angle0^\circ$ V | $b_1=S_{11}a_1+S_{12}\cdot0$ |
| 4 | Điện áp cổng 1 | $V_1=V_1^++V_1^-=1{,}15\angle0^\circ$ V | Điện áp là tổng hai sóng, như file 01 |
| 5 | Sóng ra cổng 2 | $V_2=V_2^-=S_{21}V_1^+=0{,}85\angle45^\circ$ V | $a_2=0$ nên điện áp cổng 2 chỉ gồm sóng ra |
| 6 | Công suất tới | $P_{\text{tới}}=\frac{1^2}{2\cdot50}=10$ mW | $\frac12\vert a_1\vert^2=\frac{\vert V_1^+\vert^2}{2Z_0}$ |
| 7 | Phản xạ về nguồn | $10\cdot0{,}15^2=0{,}225$ mW (2,25 %) | $\vert S_{11}\vert^2$ |
| 8 | Ra tải ở cổng 2 | $10\cdot0{,}85^2=7{,}225$ mW (72,25 %) | $\vert S_{21}\vert^2$ |
| 9 | Mất trong mạng | $10-0{,}225-7{,}225=2{,}55$ mW (25,5 %) | Phần còn lại thành nhiệt |
| 10 | RL, IL | $RL=-20\log0{,}15=16{,}48$ dB; $IL=-20\log0{,}85=1{,}41$ dB | Định nghĩa |

- Kiểm: công suất thực vào cổng 1 là $\frac12\mathrm{Re}(V_1I_1^*)=9{,}775$ mW $=10-0{,}225$. Bằng 7,225 (ra tải) + 2,55 (mất).
- Nhận xét: $S_{12}=0{,}85\angle{-45^\circ}$ khác $S_{21}=0{,}85\angle45^\circ$ (khác pha), nên mạng **không thuận nghịch**. Tổng cột 1 là 0,745 < 1: **có tổn hao**. Hai tính chất này học ở 03b.

## 5. Câu hỏi hiểu

1. Vì sao phải gắn tải $Z_0$ ở cổng 2 khi đo $S_{11}$? Gắn tải khác thì đo được gì?
2. "$S_{11}$ là hệ số phản xạ ở cổng 1." Câu này đúng trong điều kiện nào?
3. Đề HK242 C3 cho JFET có $\vert S_{21}\vert=3{,}998$. Lớn hơn 1 có vô lý không?
4. Vì sao dB của S dùng 20 log, còn tỉ số công suất dùng 10 log? Hai cách có cho cùng số không?
5. Cùng một linh kiện, đo trong hệ 50 Ω và hệ 75 Ω có cùng S không?

<details><summary>Đáp án</summary>

1. Tải khác sẽ dội một phần $b_2$ thành $a_2\ne0$. Sóng này đi ngược qua mạng ($S_{12}$) và cộng vào $b_1$. Khi đó đo được $\Gamma_{in}$ (file 03c), không còn là $S_{11}$.
2. Chỉ khi mọi cổng khác gắn tải phối hợp. $S_{11}$ là tính chất riêng của mạng; $\Gamma_{in}$ phụ thuộc cả tải.
3. Không. Transistor có nguồn nuôi, nên sóng ra lớn hơn sóng vào: độ lợi $20\log3{,}998=+12{,}04$ dB. Chỉ mạng thụ động mới có $\vert S_{ij}\vert\le1$.
4. $10\log\vert S\vert^2=20\log\vert S\vert$. Cùng một số; chỉ cần nhớ $\vert S\vert$ là biên độ, $\vert S\vert^2$ là công suất.
5. Không. S định nghĩa theo $Z_0$: đổi $Z_0$ thì "tải phối hợp" đổi, sóng a, b đổi. Vì vậy file .s2p luôn ghi $Z_0$ (dòng `# GHz S MA R 50`).
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK241 C2(b)** (1đ, `test/HK241.pdf` tr. 1): mạng 3 cửa, $R_0=50$ Ω ở cả 3 cổng, có
$$[S]=\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$$
Giải thích ý nghĩa của $S_{ij}$ khi i = j và khi i ≠ j. Trình bày một số ứng dụng của mạng này.

**Bài 2** (Exercise 4 (b, c), slide chung tr. PDF 27): mạng 4 cửa
$$[S]=\begin{bmatrix}0{,}178\angle90^\circ&0{,}6\angle45^\circ&0{,}4\angle45^\circ&0\\0{,}6\angle45^\circ&0&0&0{,}3\angle{-45^\circ}\\0{,}4\angle45^\circ&0&0&0{,}5\angle{-45^\circ}\\0&0{,}3\angle{-45^\circ}&0{,}5\angle{-45^\circ}&0\end{bmatrix}$$
(b) Return loss ở cổng 1 khi các cổng khác gắn tải phối hợp. (c) Insertion loss và độ trễ pha từ cổng 2 sang cổng 4. Ý (a) làm ở 03b, ý (d) ở 03c.

**Bài 3. Biến thể: một cửa, tính từ mạch** (slide thầy Hiếu tr. PDF 30, ví dụ ADS): cổng $Z_0=50$ Ω nối điện trở 10 Ω nối tiếp cuộn cảm 47 µH; sau đó là tụ 50 nF xuống đất song song với điện trở 180 Ω xuống đất. f = 10 kHz. Tính $Z_{in}$, $S_{11}$ (mô-đun và pha), VSWR. Mạng một cửa thì S chỉ có một phần tử, chính là Γ của file 01.

**Bài 4. Đổi dB** (đọc nhanh trong phòng thi): đổi $\vert S\vert$ = 0,85; 0,15; 0,7071; 0,5; 3,998 sang dB. Ngược lại: RL = 10 dB thì $\vert S_{11}\vert$ bằng bao nhiêu, phản xạ bao nhiêu phần trăm công suất?

<details><summary>Đáp số</summary>

- Bài 1:
  - $S_{ii}=0$: nhìn vào cổng i (hai cổng kia gắn 50 Ω) thấy đúng 50 Ω. Phối hợp, không phản xạ.
  - $S_{ij}=\frac12$ (i ≠ j): sóng ra ở i bằng nửa sóng vào ở j, cùng pha. Công suất $\frac14$, tức −6,02 dB mỗi ngõ ra.
  - Tổng mỗi cột $0+\frac14+\frac14=\frac12$: một nửa công suất vào bị điện trở đốt. S đối xứng: thuận nghịch, vào cổng nào cũng như nhau.
  - Ứng dụng: chia một tín hiệu ra hai ngõ (hoặc gộp hai thành một), ví dụ trích mẫu tín hiệu đưa vào máy đo, cấp cho hai máy thu. Ưu: rộng băng, phối hợp cả 3 cổng. Nhược: mất 6 dB mỗi ngõ, hai ngõ ra không cách ly ($S_{23}=\frac12$). Lời giải đủ: [chua-de/HK241-C2.md](chua-de/HK241-C2.md).
- Bài 2: (b) RL = −20 log 0,178 = **14,99 dB**. (c) $\vert S_{42}\vert=0{,}3$: IL = **10,46 dB**; $S_{42}=0{,}3\angle{-45^\circ}$ nên sóng ra **trễ 45°**.
- Bài 3: $Z_{in}=146{,}39-j74{,}17$ Ω; $S_{11}=0{,}5544-j0{,}1683=$ **0,579∠−16,9°**; VSWR = **3,755**. Khớp bảng ADS trên slide (0,554 − j0,168; 3,755).
- Bài 4: −1,41 dB; −16,48 dB; −3,01 dB; −6,02 dB; +12,04 dB. RL = 10 dB: $\vert S_{11}\vert=10^{-10/20}=0{,}316$, phản xạ 10 % công suất.
</details>

## 7. Lỗi hay gặp

- Đọc ngược chỉ số: viết $S_{12}$ cho "từ 1 sang 2". Đúng là $S_{21}$: số đầu là cổng **ra**.
- Nói "$S_{11}$ là hệ số phản xạ" mà quên điều kiện các cổng khác phối hợp.
- Dùng $10\log\vert S\vert$ thay cho $20\log\vert S\vert$.
- Cho RL hoặc IL là số âm. Theo định nghĩa trên chúng dương; "$S_{21}=-3$ dB" và "IL = 3 dB" là cùng một ý.
- Quên ½ trong công suất khi dùng biên độ đỉnh, hoặc lẫn đỉnh với hiệu dụng.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 6.1 | Viết định nghĩa $S_{ij}$ và nói rõ điều kiện đo (các cổng khác gắn $Z_0$) | [ ] |
| 6.2 | Giải thích ý nghĩa vật lý của $S_{ii}$, $S_{ij}$; đổi sang tỉ số công suất, dB, RL, IL | [ ] |
| 6.2 | Giải thích vì sao ở siêu cao tần dùng S thay cho Z, Y | [ ] |
| 6.3 | Có nguồn $V_s$, nội trở $Z_0$ và S, tính được sóng, điện áp, công suất ra tải phối hợp | [ ] |

**Nguồn:** Slide chung Ch3 (`lectures/common/Chapter 3-Scattering Matrix.pdf`): tr. PDF 6 (vì sao dùng S), 7–8 (VNA), 9–11 (định nghĩa), 17 (Example 4), 18–19 (công suất), 27 (Exercise 4). Slide thầy Hiếu Ch3 (`lectures/Chapter 3_The Scattering Matrix.pdf`): tr. PDF 15–16 (vì sao dùng S), 18–24 (sóng a, b, định nghĩa), 25–29 (đo, VNA, a/b từ V, I), 30 (ví dụ ADS), 31 (công suất). Pozar mục 4.3, tr. PDF 198–200. Đề HK241 tr. 1, HK242 (`test/HK242_2.jpg`, bảng .s2p). Mọi số tính lại bằng Python: `hinh/src/check_03a.py`.
