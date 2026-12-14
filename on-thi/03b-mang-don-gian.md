# 03b · Tính S của một mạch; thuận nghịch và không tổn hao

> **Mục tiêu:** tính S của một mạch cho sẵn (R, L, C, đoạn dây, nguồn phụ thuộc) bằng mẹo "nguồn $Z_0$, tải $Z_0$"; nhớ S của phần tử nối tiếp, song song, đoạn dây; kiểm một ma trận có thuận nghịch, có không tổn hao hay không.
> **Cần trước:** 03a (định nghĩa, điều kiện đo), file 01 ($Z_{in}$, Γ).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| Review Ex3.1 | Tìm S và các điện trở của bộ suy hao 3 dB hình T, $Z_0=50$ Ω |
| HK231 C2 (3đ) | Chứng minh S của FET đơn hướng từ mô hình tương đương |
| HK243 C3(a) | Tìm S của transistor từ mô hình tín hiệu nhỏ (chặng 04 dùng tiếp) |
| HK221 C2(a, b), HK222 C2 (đề cũ) | Bộ suy hao 3 dB hình T (75 Ω), 6 dB hình Π (50 Ω): S và các điện trở |
| HK241 C2(a) | Tìm R để mạng Δ có S cho sẵn (làm ở 03d) |

## 1. Hiểu bằng hình

![Cách tính S của một mạch và S của ba mạng cơ bản](hinh/s-1-cach-tinh.png)

- S định nghĩa bằng sóng, nhưng **tính** thì dùng mạch điện thường (hình a). Gắn nguồn $V_s$ nội trở $Z_0$ ở cổng 1, tải $Z_0$ ở cổng 2.
  - Nguồn nội trở $Z_0$ luôn phát sóng tới $V_1^+=V_s/2$.
  - Tải $Z_0$ không dội lại, nên ở cổng 2 chỉ có sóng ra: $V_2=V_2^-$.
  - Vậy $S_{21}=V_2^-/V_1^+=2V_2/V_s$. Còn $S_{11}$ là Γ của $Z_{in}$ nhìn vào cổng 1.
- Hình b, c, d là ba mạng cơ bản. Mạng T, Π, mạng thang đều ghép từ chúng.
  - Nối tiếp: dòng hai bên bằng nhau, nên $S_{21}=1-S_{11}$.
  - Song song: điện áp hai bên bằng nhau, nên $S_{21}=1+S_{11}$.
  - Đoạn dây $Z_0$: sóng đi qua không dội, chỉ trễ pha $\theta=\beta l$.
- Hai tính chất để kiểm đáp số:
  - **Thuận nghịch** (reciprocal): mạng chỉ gồm R, L, C, dây (không có transistor, ferrite) thì $S_{ij}=S_{ji}$. Đi từ i sang j giống đi từ j sang i.
  - **Không tổn hao** (lossless): không có điện trở thì công suất vào bằng công suất ra. Khi đó S là ma trận **unitary**.

## 2. Công thức

**S của các mạng cơ bản** (hai cổng cùng $Z_0$):

| Mạng | $S_{11}=S_{22}$ | $S_{21}=S_{12}$ | Ghi chú |
|---|---|---|---|
| Nối tiếp Z | $\dfrac{z}{z+2}$ | $\dfrac{2}{z+2}$ | $z=Z/Z_0$ |
| Song song Y | $\dfrac{-y}{y+2}$ | $\dfrac{2}{y+2}$ | $y=Y\cdot Z_0$ |
| Đoạn dây $Z_0$, dài l | 0 | $e^{-j\theta}$, $\theta=\beta l$ | λ/4: $-j$; λ/2: $-1$ |
| Suy hao T phối hợp, $S_{21}=k$ | 0 | k | $R_1=R_2=Z_0\dfrac{1-k}{1+k}$, $\;R_3=\dfrac{2Z_0k}{1-k^2}$ |
| Suy hao Π phối hợp, $S_{21}=k$ | 0 | k | $R_{ss}=Z_0\dfrac{1+k}{1-k}$ (hai nhánh song song), $\;R_{nt}=Z_0\dfrac{1-k^2}{2k}$ |

- Suy hao A dB thì $k=10^{-A/20}$. Ví dụ 3 dB: k = 0,708; 6 dB: k = 0,501. Nhiều sách lấy gọn $k=1/\sqrt2$ và $k=1/2$.

**Kiểm tính chất:**

| Tính chất | Điều kiện trên S | Cách kiểm nhanh |
|---|---|---|
| Thuận nghịch | $S=S^T$: $S_{ij}=S_{ji}$ | So từng cặp đối xứng qua đường chéo, **cả pha** |
| Không tổn hao | $S^HS=I$ ($S^H$: chuyển vị rồi lấy liên hợp) | (1) mỗi cột: $\sum_i\vert S_{ij}\vert^2=1$; (2) hai cột khác nhau: $\sum_k S_{ki}^*S_{kj}=0$ |
| Thụ động, có tổn hao | Có cột với $\sum_i\vert S_{ij}\vert^2<1$ | Phần thiếu là công suất bị đốt trong mạng |
| Đối xứng hình học | $S_{11}=S_{22}$ | Mạch giống nhau khi lật trái–phải |

- "Thuận nghịch" và "đối xứng hình học" là hai chuyện khác nhau. Mạng R–C không cân vẫn thuận nghịch.
- Không tổn hao cần **cả hai** điều kiện. Đủ (1) mà thiếu (2) thì chưa kết luận được.

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Gắn nguồn $V_s$ nội trở $Z_0$ ở cổng 1; tải $Z_0$ ở mọi cổng khác | Đúng điều kiện đo cột 1: sóng tới $V_s/2$, các $a_k=0$ |
| 2 | Tính $Z_{in}$ nhìn vào cổng 1 (đã có tải $Z_0$). $S_{11}=\frac{Z_{in}-Z_0}{Z_{in}+Z_0}$ | $b_1/a_1$ chính là Γ của trở kháng nhìn vào |
| 3 | Giải mạch tìm điện áp $V_k$ ở mỗi cổng còn lại. $S_{k1}=2V_k/V_s$ | Cổng k phối hợp nên $V_k$ chỉ là sóng ra; chia cho $V_s/2$ |
| 4 | Chuyển nguồn sang cổng 2, lặp lại để có cột 2 | Mỗi lần kích một cổng cho một cột |
| 5 | Bớt việc: mạch thụ động thì $S_{12}=S_{21}$; mạch đối xứng thì $S_{22}=S_{11}$ | Thuận nghịch và đối xứng |
| 6 | Kiểm: tổng cột ≤ 1; không có điện trở thì phải đúng 1 | Bắt lỗi đại số bằng định luật công suất |
| 7 | Mạch ghép từ nhiều phần tử: có thể nhân ABCD (03e) rồi đổi sang S | Nhân ma trận nhanh hơn giải mạch |

Bước 3 chỉ đúng khi mọi cổng cùng $Z_0$. Đề thi luôn như vậy.

## 4. Bài mẫu: Ex3.1 (review tr. 4) – bộ suy hao 3 dB hình T

Tìm S và các điện trở của bộ suy hao 3 dB hình T ($R_1$, $R_2$ nối tiếp, $R_3$ song song ở giữa), đặt trong đường truyền $Z_0=50$ Ω.

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Dịch "bộ suy hao 3 dB" ra điều kiện trên S | $S_{11}=S_{22}=0$; $\vert S_{21}\vert^2=\frac12$, nên $S_{21}=S_{12}=\frac{1}{\sqrt2}=0{,}7071$ | Bộ suy hao phải phối hợp hai đầu và chỉ làm yếu tín hiệu |
| 2 | Pha của $S_{21}$ | 0° | Mạch chỉ có điện trở, không trễ pha |
| 3 | Đối xứng | $R_1=R_2=R$ | Hai cổng như nhau |
| 4 | Truyền: khi $Z_{in}=Z_0$ thì $I_1=V_1/Z_0$, $V_m=V_1-RI_1$, $V_2=V_m\frac{Z_0}{R+Z_0}$ | $S_{21}=\dfrac{V_2}{V_1}=\dfrac{Z_0-R}{Z_0+R}=0{,}7071$ ⇒ **R = 8,58 Ω** | Cổng 1 phối hợp nên $V_1=V_1^+=V_s/2$ |
| 5 | Phối hợp: $R+R_3\parallel(R+Z_0)=Z_0$ | $R_3=\dfrac{Z_0^2-R^2}{2R}=$ **141,4 Ω** | $S_{11}=0$ |
| 6 | Viết S | $[S]=\begin{bmatrix}0&0{,}7071\\0{,}7071&0\end{bmatrix}$ | |
| 7 | Kiểm tính chất | Đối xứng: thuận nghịch. Tổng cột 0,5 < 1: có tổn hao | Một nửa công suất bị điện trở đốt, đúng "3 dB" |

**Kiểm bằng mạch** với $V_s=2$ V (đỉnh), nguồn 50 Ω, tải 50 Ω:

![Ex3.1 với số cụ thể: điện áp, dòng, công suất](hinh/s-1-ex31.png)

- $V_1=1$ V, $V_m=0{,}828$ V, $V_2=0{,}7071$ V. Vậy $S_{21}=2V_2/V_s=0{,}7071$.
- Dòng: 20 mA qua $R_1$; 5,86 mA qua $R_3$; 14,14 mA qua $R_2$ và tải.
- Công suất: $R_1$ 1,716 mW; $R_3$ 2,426 mW; $R_2$ 0,858 mW; tải 5,000 mW. Tổng 10,000 mW, đúng bằng công suất tới $\frac{1^2}{2\cdot50}$.

**"3 dB" có hai cách đọc.** Lấy $\vert S_{21}\vert^2=\frac12$ như trên: 8,58 Ω và 141,4 Ω. Lấy đúng −3,00 dB ($k=10^{-3/20}=0{,}708$): 8,55 Ω và 141,9 Ω. Slide chung Example 3 (tr. PDF 16) và Pozar Ex 4.4 ghi 8,56 Ω và 141,8 Ω; bộ này cho $S_{21}=0{,}7077$ (−3,003 dB). Cả ba đều chấp nhận được. Trong bài thi, ghi một dòng nói đã hiểu "3 dB" theo cách nào.

## 5. Câu hỏi hiểu

1. Vì sao $S_{21}$ của bộ suy hao T có pha 0°, còn của đoạn dây có pha $-\theta$?
2. Một mạng có $S_{12}=S_{21}$ nhưng $S_{11}\ne S_{22}$. Có thuận nghịch không? Có đối xứng không?
3. Mạng chỉ có L, C và dây (không điện trở) thì tổng $\vert S\vert^2$ của mỗi cột bằng bao nhiêu? Vì sao?
4. Vì sao mạng có transistor thường có $S_{12}\ne S_{21}$?

<details><summary>Đáp án</summary>

1. Điện trở không làm trễ pha. Sóng đi qua dây mất thời gian, nên trễ pha $\beta l$.
2. Thuận nghịch: có ($S_{12}=S_{21}$). Đối xứng: không. Ví dụ: điện trở nối tiếp rồi tụ song song.
3. Bằng 1. Không có gì đốt công suất, nên sóng vào cổng j phải ra hết ở các cổng (kể cả phản xạ về j).
4. Transistor có nguồn phụ thuộc: tín hiệu ở gate điều khiển drain, nhưng drain gần như không điều khiển gate. Đường đi không đối xứng, nên mạng không thuận nghịch.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK231 C2** (3đ, `test/HK231.pdf` tr. 1): mô hình tín hiệu nhỏ của FET. Gate–Source: $R_i$ nối tiếp $C_{gs}$ (điện áp trên $C_{gs}$ là $V_c$). $C_{gd}$ nối Gate–Drain. Drain–Source: nguồn dòng $g_mV_c$ chiều từ drain xuống source, song song $R_{ds}$ và $C_{ds}$. Giả sử linh kiện **đơn hướng** (unilateral). Chứng minh:
$$S_{11}=\frac{Z_{11}-Z_0}{Z_{11}+Z_0},\quad S_{12}=0,\quad S_{21}=\frac{2jZ_0g_m/\omega C_{gs}}{(Z_{11}+Z_0)(Z_{22}+Z_0)},\quad S_{22}=\frac{Z_{22}-Z_0}{Z_{22}+Z_0}$$
với $Z_{11}=R_i-j/\omega C_{gs}$, $Z_{22}=\dfrac{1}{1/R_{ds}+j\omega C_{ds}}$. *Có một chỗ in sai. Gợi ý: kiểm thứ nguyên của $S_{21}$.*

**Bài 2** (slide chung tr. PDF 15, Example 1): $S=\begin{bmatrix}0{,}1&j0{,}8\\j0{,}8&0{,}2\end{bmatrix}$. Thuận nghịch? Không tổn hao?

**Bài 3** (slide chung tr. PDF 17, Example 4(a); tr. 27, Exercise 4(a)): hai ma trận ở bài mẫu và Bài 2 của 03a. Mỗi mạng có thuận nghịch, có không tổn hao không?

**Bài 4** (slide chung tr. PDF 24, Exercise 1): tìm S của phần tử nối tiếp Z và phần tử song song Y (hai cổng $Z_0$). Chứng minh $S_{12}=1-S_{11}$ cho nối tiếp, $S_{12}=1+S_{11}$ cho song song.

**Bài 5** (slide chung tr. PDF 25, Exercise 2): mạng 3 cửa không tổn hao, thuận nghịch, có $S_{11}=\frac12$, $S_{31}=\frac{1}{\sqrt2}$, $S_{33}=0$; mọi phần tử S là số thực. Tìm 6 phần tử còn lại.

**Bài 6 (đề cũ)**: HK222 C2 (`test/HK222_1.jpg`): bộ suy hao 6 dB, 50 Ω, thuận nghịch, phối hợp hai cổng, không trễ pha. (a) S. (b) Vẽ mạch Π và tính các điện trở. HK221 C2(a, b) (`test/HK221.jpg`): bộ suy hao 3 dB hình T đối xứng, phối hợp, $R_0=75$ Ω: S và $R_1$, $R_2$, $R_3$.

**Bài 7. Biến thể: transistor có số** (HK243 C3(a), `test/HK243_2.jpg`): Port 1 nối $r_i=10$ Ω nối tiếp, rồi $C_i$ (−j20 Ω) xuống đất, điện áp trên $C_i$ là $V_\pi$. Nguồn dòng $g_mV_\pi$ ($g_m=0{,}5$ S, chiều xuống) song song $r_o=80$ Ω; sau đó $L_o$ (j20 Ω) nối tiếp tới Port 2. $Z_0=50$ Ω. Tìm S. Cùng cách làm với Bài 1 nhưng ra số.

<details><summary>Đáp số</summary>

![Mô hình FET HK231 và transistor HK243 C3](hinh/s-1-fet.png)

- Bài 1 (lời giải đủ: [chua-de/HK231-C2.md](chua-de/HK231-C2.md)):
  - Đơn hướng: bỏ $C_{gd}$. Kích ở cổng 2 không tạo ra $V_c$, nên không có sóng ra ở cổng 1: $S_{12}=0$.
  - Cổng 1 thấy $R_i$ nối tiếp $C_{gs}$, không phụ thuộc cổng 2: $S_{11}$ như đề. Cổng 2 (khi $V_c=0$, nguồn dòng hở) thấy $R_{ds}\parallel C_{ds}=Z_{22}$: $S_{22}$ như đề.
  - $I_1=\frac{V_s}{Z_{11}+Z_0}$, $V_c=\frac{I_1}{j\omega C_{gs}}$, $V_2=-g_mV_c\,(Z_{22}\parallel Z_0)$. Ra $S_{21}=\dfrac{2V_2}{V_s}=\dfrac{2jZ_0\,Z_{22}\,g_m/\omega C_{gs}}{(Z_{11}+Z_0)(Z_{22}+Z_0)}$.
  - **Đề thiếu thừa số $Z_{22}$ ở tử.** Công thức của đề có đơn vị 1/Ω, không phải số thuần. Pozar Problem 11.6 (tr. PDF 577) cũng in như đề. Kiểm bằng số điển hình của Pozar (tr. PDF 564: $R_i$ = 7 Ω, $C_{gs}$ = 0,3 pF, $g_m$ = 40 mS, $R_{ds}$ = 400 Ω, $C_{ds}$ = 0,12 pF), ở 2 GHz: giải mạch cho $S_{21}=3{,}468\angle164{,}0^\circ$, khớp công thức có $Z_{22}$.
- Bài 2: thuận nghịch ($S_{12}=S_{21}=j0{,}8$). Tổng cột 1: $0{,}01+0{,}64=0{,}65<1$: có tổn hao.
- Bài 3: Example 4: không thuận nghịch ($S_{12}$, $S_{21}$ khác pha), có tổn hao (cột 1: 0,745). Exercise 4: thuận nghịch (S đối xứng), có tổn hao (cột 1: 0,552).
- Bài 4: nối tiếp: $S_{11}=\frac{z}{z+2}$, $S_{21}=\frac{2}{z+2}$; dòng $I_1=I_2$ cho $V_1^+-V_1^-=V_2^-$, chia cho $V_1^+$: $S_{21}=1-S_{11}$. Song song: $S_{11}=\frac{-y}{y+2}$, $S_{21}=\frac{2}{y+2}$; $V_1=V_2$ cho $V_1^++V_1^-=V_2^-$: $S_{21}=1+S_{11}$.
- Bài 5: chuẩn cột 1 cho $S_{21}=\pm\frac12$; chuẩn cột 3 cho $S_{23}=\pm\frac{1}{\sqrt2}$; trực giao cột 1 và cột 3 buộc $S_{21}S_{23}=-\frac{1}{2\sqrt2}$. Hai nghiệm, cả hai có $S_{22}=+\frac12$:
  - $S_{12}=S_{21}=+\frac12$, $S_{23}=S_{32}=-\frac{1}{\sqrt2}$;
  - $S_{12}=S_{21}=-\frac12$, $S_{23}=S_{32}=+\frac{1}{\sqrt2}$.
  - Hai nghiệm chỉ khác nhau ở dấu của cổng 2 (đảo hai cực của cổng 2).
- Bài 6: HK222: $[S]=\begin{bmatrix}0&0{,}5\\0{,}5&0\end{bmatrix}$ (lấy $k=\frac12$); Π: hai điện trở song song **150 Ω**, điện trở nối tiếp **37,5 Ω**. Lấy đúng 6,00 dB: 150,5 Ω và 37,35 Ω. HK221: $S_{21}=0{,}7071$, $R_1=R_2=$ **12,87 Ω**, $R_3=$ **212,1 Ω** (đúng 3,00 dB: 12,83 Ω và 212,9 Ω). Ý (c) của HK221 ở 03e.
- Bài 7: $S_{11}=$ **0,707∠−135°**, $S_{12}=0$, $S_{21}=$ **9,62∠99,7°** (19,66 dB), $S_{22}=$ **0,274∠24,9°**. Cách tính: $Z_{in}=10-j20$; $Z_{out}=80+j20$; $S_{21}=2\cdot(-g_m)\cdot\frac{-j20}{60-j20}\cdot\frac{80\cdot50}{130+j20}$.
</details>

## 7. Lỗi hay gặp

- Tính $S_{21}=V_2/V_1$ khi cổng 1 không phối hợp. Đúng là $2V_2/V_s$; chỉ khi $S_{11}=0$ thì $V_1=V_s/2$ và hai cách mới trùng.
- Quên gắn tải $Z_0$ ở cổng 2 khi tính $Z_{in}$ cho $S_{11}$ (để hở cổng 2).
- Kết luận "không tổn hao" chỉ vì một cột có tổng bằng 1. Phải kiểm mọi cột và tính trực giao.
- Lẫn thuận nghịch với đối xứng.
- Nguồn phụ thuộc: sai chiều dòng $g_mV$ thì $S_{21}$ sai dấu (lệch 180°).

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 6.1 | Tính S của mạch R, L, C, dây bằng nguồn $Z_0$ – tải $Z_0$ | [ ] |
| 6.1 | Thiết kế bộ suy hao T, Π phối hợp cho trước số dB | [ ] |
| 6.1 | Chứng minh S của mô hình transistor (có nguồn phụ thuộc) | [ ] |
| 6.2 | Kiểm thuận nghịch, không tổn hao; giải thích bằng công suất | [ ] |

**Nguồn:** Slide chung Ch3 (`lectures/common`): tr. PDF 12–14 (thuận nghịch, không tổn hao), 15 (Example 1), 16 (Example 3: mạng T 8,56/141,8 Ω), 17 (Example 4), 24–25 (Exercise 1, 2), 27 (Exercise 4). Slide thầy Hiếu Ch3: tr. PDF 32 (S của đoạn dây), 34–37 (thuận nghịch ⇒ đối xứng, không tổn hao ⇒ unitary, có chứng minh). Pozar: Ex 4.4 tr. PDF 199–200, mục 4.3 tr. 201–203; mô hình FET Hình 11.21 tr. PDF 564, Problem 11.6 tr. PDF 577. Review tr. 4 (Ex3.1). Đề HK231 tr. 1, HK243 (`test/HK243_2.jpg`), HK221, HK222. Mọi số tính lại bằng Python: `hinh/src/check_03b.py`.
