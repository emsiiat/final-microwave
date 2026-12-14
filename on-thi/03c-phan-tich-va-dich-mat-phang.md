# 03c · Phân tích mạch bằng S; dịch mặt phẳng tham chiếu

> **Mục tiêu:** khi các cổng gắn tải bất kỳ, tính được Γ nhìn vào một cổng, sóng và công suất ra từng tải, công suất mất trong mạng. Tính S mới khi nối thêm dây vào các cổng. Đây là phần ăn điểm chính của Câu 2.
> **Cần trước:** 03a, 03b; file 01 ($\Gamma_L$, $\Gamma(d)=\Gamma_Le^{-j2\beta d}$).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| Review "S Matrix – Câu 1" | Wilkinson, tải $50\pm j25$ Ω: $\Gamma_2$, $\Gamma_3$, công suất phản xạ về P1. Thêm dây λ/2 ở P1: S mới, cách ly P2–P3 |
| HK242 C2 (3đ) | Wilkinson 75 Ω: điện áp, công suất trên hai tải. Thêm dây λ/2 ở P2, P3: S mới |
| HK241 C2(c) (1đ) | Thêm cáp λ/4 ở P1, P3 của mạng chia điện trở: S mới |
| HK243 C2 (2đ) | Hybrid 90° có hai tải $Z_L$: S của mạng 2 cửa; chọn $Z_L$ cho suy hao 3 dB; công suất trên tải 100 Ω |

## 1. Hiểu bằng hình

### 1a. Tải không phối hợp

![Gamma_in khi cổng 2 gắn tải bất kỳ, đồ thị dòng tín hiệu](hinh/s-2-gamma-in.png)

- Tải $Z_L\ne Z_0$ dội lại một phần sóng nó nhận: $a_2=\Gamma_Lb_2$. Đây là luật của **mọi** cổng gắn tải.
- Sóng $a_2$ đi ngược qua mạng ($S_{12}$) về cổng 1 và cộng vào phần phản xạ trực tiếp $S_{11}a_1$. Một phần lại dội ở cổng 2 ($S_{22}$), dội ở tải, rồi mới về. Cộng hết các đường (hình c) được $\Gamma_{in}$.
- Cách làm chung, không cần nhớ công thức: viết $b=Sa$; mỗi cổng có tải thêm một phương trình $a_k=\Gamma_kb_k$; giải hệ.
- Với mạng có nhiều số 0 trong S (Wilkinson, hybrid), đi theo **từng lượt sóng** là nhanh nhất: sóng ra, dội ở tải, đi qua mạng lần nữa, xem nó tới đâu.

### 1b. Dịch mặt phẳng tham chiếu

![Thêm dây vào các cổng: mặt phẳng cũ, mặt phẳng mới, hệ số nhân](hinh/s-2-dich-mat-phang.png)

- Nối thêm đoạn dây $Z_0$ dài $l_k$ vào cổng k. Dây cùng $Z_0$ nên không dội gì; sóng chỉ bị trễ pha $\theta_k=\beta l_k=360^\circ\cdot l_k/\lambda$ mỗi lần đi qua.
- Sóng vào ở cổng j, ra ở cổng i: qua dây j một lần lúc vào, qua dây i một lần lúc ra. Nhân $e^{-j(\theta_i+\theta_j)}$.
- Phản xạ ở cổng i: qua dây i hai lần. Nhân $e^{-j2\theta_i}$, giống hệt $\Gamma(d)=\Gamma_Le^{-j2\beta d}$ của file 01.
- Mô-đun không đổi: cổng phối hợp vẫn phối hợp, cặp cách ly vẫn cách ly. Chỉ có pha quay.

## 2. Công thức

| Việc | Công thức | Ghi chú |
|---|---|---|
| Tải ở cổng k | $a_k=\Gamma_kb_k$, $\;\Gamma_k=\dfrac{Z_k-Z_0}{Z_k+Z_0}$ | phối hợp: 0; ngắn mạch: −1; hở mạch: +1 |
| Γ nhìn vào cổng 1 | $\Gamma_{in}=S_{11}+\dfrac{S_{12}S_{21}\Gamma_L}{1-S_{22}\Gamma_L}$ | mạng 2 cửa, tải $\Gamma_L$ ở cổng 2 |
| Γ nhìn vào cổng 2 | $\Gamma_{out}=S_{22}+\dfrac{S_{12}S_{21}\Gamma_S}{1-S_{11}\Gamma_S}$ | chặng 04 dùng nhiều |
| Nhiều cổng, chỉ cổng k có tải | $\Gamma_1=S_{11}+\dfrac{S_{1k}S_{k1}\Gamma_k}{1-S_{kk}\Gamma_k}$ | các cổng còn lại phối hợp |
| Sóng từ nguồn | nguồn nội trở $Z_0$: $a_1=\dfrac{V_s}{2\sqrt{Z_0}}$; cho công suất tới P: $\vert a_1\vert=\sqrt{2P}$ | biên độ đỉnh |
| Cho điện áp $V_1$ tại cổng phối hợp | $a_1=V_1/\sqrt{Z_0}$ | $b_1=0$ nên $V_1=V_1^+$ |
| Công suất vào tải k | $P_k=\tfrac12\vert b_k\vert^2\left(1-\vert\Gamma_k\vert^2\right)$ | sóng tới tải trừ phần tải dội lại |
| Công suất mất trong mạng | $P_{\text{mất}}=\sum_k\tfrac12\left(\vert a_k\vert^2-\vert b_k\vert^2\right)$ | tổng công suất thực vào mọi cổng |
| Dịch mặt phẳng ra ngoài | $S'_{ij}=S_{ij}\,e^{-j(\theta_i+\theta_j)}$, $\;S'_{ii}=S_{ii}\,e^{-j2\theta_i}$ | cổng không thêm dây: θ = 0 |
| Dạng ma trận | $S'=D\,S\,D$, $\;D=\mathrm{diag}\left(e^{-j\theta_1},e^{-j\theta_2},\dots\right)$ | |

- Công thức dịch mặt phẳng chỉ đúng khi dây thêm vào có **cùng $Z_0$** và không tổn hao. Dây khác $Z_0$ thì dội sóng ở chỗ nối; khi đó phải nối tầng (03e).
- Thừa số hay gặp: λ/8 → $e^{-j45^\circ}$; λ/4 → $-j$; λ/2 → $-1$; λ → $+1$.

## 3. Các bước giải (chép lên tờ A4)

**Mạng có tải không phối hợp**

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Tính Γ của từng tải (cổng phối hợp: Γ = 0) | Tải chỉ làm một việc: dội sóng theo Γ |
| 2 | Viết sóng vào từ nguồn: $a_1$ theo bảng trên | Có sóng vào mới tính được sóng ra |
| 3 | Lượt 1: $b=S\,a$ với sóng từ nguồn | Sóng ra khi chưa có gì dội về |
| 4 | Tải dội: $a_k=\Gamma_kb_k$. Cho các sóng này đi qua S lần nữa | Mỗi lần đi qua mạng là một lần nhân S |
| 5 | Nếu sóng ở lượt 2 không quay lại tải nào nữa (các $S_{kk}$, $S_{kl}$ liên quan bằng 0) thì dừng. Nếu không, giải hệ hoặc dùng công thức $\Gamma_{in}$ | Wilkinson, hybrid thường dừng sau lượt 2 |
| 6 | Công suất: tải k nhận $\frac12\vert b_k\vert^2(1-\vert\Gamma_k\vert^2)$; nguồn nhận về $\frac12\vert b_1\vert^2$ | Bảo toàn ở từng cổng |
| 7 | Kiểm: công suất tới = về nguồn + các tải + mất trong mạng | Bắt lỗi |

**Dịch mặt phẳng tham chiếu**

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Ghi $\theta_k=360^\circ\cdot l_k/\lambda$ cho từng cổng; cổng không thêm dây ghi 0 | Mỗi cổng có dây riêng |
| 2 | Ô (i, j) nhân $e^{-j(\theta_i+\theta_j)}$; ô chéo (i, i) nhân $e^{-j2\theta_i}$ | Đếm số lần sóng đi qua mỗi dây |
| 3 | Đổi thừa số ra số gọn: −j, −1, +1… rồi nhân vào từng ô | Tránh sai dấu |
| 4 | Kiểm $\vert S'_{ij}\vert=\vert S_{ij}\vert$ ở mọi ô; S' vẫn đối xứng nếu S đối xứng | Dây chỉ quay pha |

## 4. Bài mẫu: Wilkinson, "S Matrix – Câu 1" (review tr. 8)

Mạch chia Wilkinson lý tưởng, $Z_0=50$ Ω ở mọi cổng:
$$[S]=\frac{-j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}$$
(a) P1 được kích bởi sóng tới có công suất 2 mW (nguồn phối hợp $Z_0$). P2, P3 nối tải $Z_{L2}=50+j25$ Ω và $Z_{L3}=50-j25$ Ω. Tính $\Gamma_2$, $\Gamma_3$ và công suất phản xạ trở lại P1.
(b) Giữ nguyên mạch, mắc thêm dây $Z_0=50$ Ω dài λ/2 nối tiếp vào P1. Tìm S mới của hệ 3 cửa. Cách ly giữa P2 và P3 có đổi không? Giải thích.

![Bài mẫu Wilkinson: đường đi công suất và dây λ/2 ở P1](hinh/s-2-wilkinson-bai-mau.png)

**(a)**

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Γ hai tải | $\Gamma_2=\frac{j25}{100+j25}=0{,}0588+j0{,}2353=0{,}2425\angle76{,}0^\circ$; $\;\Gamma_3=\Gamma_2^*=0{,}2425\angle{-76{,}0^\circ}$ | Hai tải liên hợp nên hai Γ liên hợp |
| 2 | Sóng tới P1 | $\frac12\vert a_1\vert^2=2$ mW; lấy pha $a_1$ bằng 0 | Nguồn phối hợp: đề cho thẳng công suất sóng tới |
| 3 | Lượt 1 (cột 1 của S) | $b_2=b_3=\frac{-j}{\sqrt2}a_1$: mỗi tải nhận sóng **1 mW** | $\vert S_{21}\vert^2=\vert S_{31}\vert^2=\frac12$ |
| 4 | Tải dội | $a_2=\Gamma_2b_2$, $a_3=\Gamma_3b_3$: mỗi sóng $1\cdot0{,}2425^2=0{,}0588$ mW | Luật tải |
| 5 | Lượt 2: $a_2$, $a_3$ đi qua S | $b_1=\frac{-j}{\sqrt2}(a_2+a_3)=-\frac{\Gamma_2+\Gamma_3}{2}a_1$; $\;b_2$, $b_3$ không nhận thêm gì | $S_{22}=S_{33}=S_{23}=0$: sóng dội về chỉ ra được P1. P1 phối hợp nên dừng |
| 6 | Số | $\Gamma_2+\Gamma_3=2\cdot0{,}0588$ ⇒ $\Gamma_{in}=b_1/a_1=-0{,}0588=0{,}0588\angle180^\circ$ | Phần ảo của hai Γ triệt nhau |
| 7 | Công suất về P1 | $2\cdot0{,}0588^2=$ **6,92 µW** (−21,6 dBm; RL = 24,6 dB) | $\vert\Gamma_{in}\vert^2\cdot P_{\text{tới}}$ |
| 8 | Phần còn lại | Mỗi tải nhận $1\cdot(1-0{,}0588)=0{,}941$ mW. Điện trở nhận $\frac14\vert a_2-a_3\vert^2=0{,}111$ mW | Hai sóng dội: phần giống nhau về P1, phần khác nhau nóng ở R (giải thích ở 03d) |
| 9 | Kiểm | 0,0069 + 0,941 + 0,941 + 0,111 = 2,000 mW | Bảo toàn công suất |

Kiểm thêm: giải mạch Wilkinson thật (hai dây λ/4 70,7 Ω, điện trở 100 Ω) với hai tải trên cho đúng các số này.

**(b)** Dây λ/2 ở P1: $\theta_1=180^\circ$, $\theta_2=\theta_3=0$.

| Ô | Thừa số | Kết quả |
|---|---|---|
| (1,1) | $e^{-j360^\circ}=1$ | $S'_{11}=0$ |
| (1,2), (1,3), (2,1), (3,1) | $e^{-j180^\circ}=-1$ | $S'=-S$ ở các ô này: $+\frac{j}{\sqrt2}$ |
| (2,2), (2,3), (3,2), (3,3) | 1 | giữ nguyên: 0 |

$$[S']=\frac{+j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}=-[S]$$

- Cách ly P2–P3: $\vert S'_{23}\vert=\vert S_{23}\vert=0$, **không đổi**. Dây nằm ở P1, không nằm trên đường P2–P3. Hơn nữa, thêm dây cùng $Z_0$ chỉ quay pha, không đổi mô-đun của ô nào.
- Giải mạch có thêm dây λ/2 cho đúng S'.

## 5. Câu hỏi hiểu

1. Trong bài mẫu, vì sao sóng dội từ tải P2 không đi sang P3?
2. Vì sao $\Gamma_{in}$ của bài mẫu là số thực âm, dù hai tải đều phức?
3. Thêm dây λ/4 vào cổng 1: $S_{11}$ đổi dấu, còn $S_{21}$ nhân $-j$. Vì sao khác nhau?
4. Có dịch mặt phẳng "vào trong" (θ < 0) được không? Khi nào cần?
5. Thêm vào cổng 1 một dây 100 Ω (hệ 50 Ω). Công thức $S'=DSD$ còn đúng không?

<details><summary>Đáp án</summary>

1. $S_{32}=0$: P2 và P3 cách ly. Phần sóng dội "khác nhau" giữa P2 và P3 bị điện trở hấp thụ, phần "giống nhau" về P1 (03d).
2. $\Gamma_3=\Gamma_2^*$, nên $\Gamma_2+\Gamma_3=2\,\mathrm{Re}\,\Gamma_2$ là số thực. Thừa số $(-j)^2=-1$ cho dấu âm.
3. Sóng phản xạ đi qua dây hai lần: $(-j)^2=-1$. Sóng truyền sang cổng 2 chỉ qua dây ở cổng 1 một lần: $-j$.
4. Được. Khi đo bằng VNA, máy đo ở đầu cáp; muốn có S của linh kiện thì dời mặt phẳng vào trong để bỏ đoạn cáp (de-embedding). Khi đó θ âm, pha được cộng thêm.
5. Không. Dây 100 Ω dội sóng ở chỗ nối với hệ 50 Ω, nên biên độ cũng đổi. Phải coi dây là một mạng 2 cửa ($S_{11}\ne0$) rồi nối tầng (03e).
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK242 C2** (3đ, `test/HK242_2.jpg`): Wilkinson có S như bài mẫu, $Z_0=75$ Ω.
- (a) (1,5đ) P1 nối nguồn, điện áp tại P1 là $V_1=2\angle0^\circ$ V (biên độ). P2 nối $R_{L2}=75$ Ω, P3 nối $R_{L3}=75$ Ω. Tìm điện áp và công suất tiêu thụ trên $R_{L2}$, $R_{L3}$.
- (b) (1,5đ) Mỗi cổng P2, P3 nối thêm một đoạn dây $Z_0=75$ Ω dài λ/2. Tìm S của mạng 3 cửa mới (cổng dời ra đầu kia của dây).

![HK242 C2: mạch và dây λ/2 ở P2, P3](hinh/s-hk242-c2.png)

**Bài 2 [Ưu tiên] HK241 C2(c)** (1đ, `test/HK241.pdf` tr. 1): mạng 3 cửa có $[S]=\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$, $R_0=50$ Ω. Nối thêm cáp đồng trục không tổn hao 50 Ω, dài λ/4 vào P1 và P3. Tìm S' của mạng mới (cổng P1', P2' = P2, P3').

![HK241 C2: mạng Δ và hai cáp λ/4](hinh/s-hk241-c2.png)

**Bài 3 [Ưu tiên] HK243 C2** (2đ, `test/HK243_1.jpg`, `HK243_2.jpg`): hybrid 90° có
$$[S]=-\frac{1}{\sqrt2}\begin{bmatrix}0&j&1&0\\j&0&0&1\\1&0&0&j\\0&1&j&0\end{bmatrix}$$
Cổng 2 và cổng 3 gắn hai tải $Z_L$ giống nhau. In ở cổng 1, Out ở cổng 4.
- (a) (L.O. 6.2) Tìm S (theo $Z_L$) của mạng 2 cửa (1, 4).
- (b) (L.O. 6.3) Cổng 1 nối nguồn $V_S=1$ V, $Z_S=50$ Ω; cổng 4 nối tải $Z_4=100$ Ω. Tìm $Z_L$ để có bộ suy hao 3 dB. Tính công suất trên $Z_4$.
- *Đề không ghi $Z_0$ của hybrid và không nói "3 dB" tính theo đại lượng nào. Nêu giả thiết.*

![HK243 C2: hybrid với hai tải Z_L](hinh/s-hk243-c2.png)

**Bài 4** (slide chung tr. PDF 17, Example 4(c)): mạng ở bài mẫu 03a, cổng 2 ngắn mạch. Return loss ở cổng 1?

**Bài 5** (slide chung tr. PDF 26, Exercise 3): $[S]=\begin{bmatrix}0&0{,}2&0{,}5\\0{,}5&0&0{,}2\\0{,}5&0{,}5&0\end{bmatrix}$. Cổng 2 gắn tải phối hợp, cổng 3 ngắn mạch. (a) Hệ số phản xạ ở cổng 1. (b) Hệ số truyền từ cổng 1 sang cổng 2.

**Bài 6** (slide chung tr. PDF 27, Exercise 4(d)): mạng 4 cửa ở Bài 2 của 03a. Ngắn mạch tại mặt phẳng tham chiếu của cổng 3, các cổng khác phối hợp. Hệ số phản xạ ở cổng 1?

**Bài 7. Biến thể của bài mẫu:** cùng Wilkinson 50 Ω, sóng tới P1 là 2 mW, nhưng P2 **ngắn mạch**, P3 gắn 50 Ω. Công suất về P1, ra P3, vào điện trở là bao nhiêu?

<details><summary>Đáp số</summary>

- Bài 1: (a) P1 phối hợp nên $V_1$ chính là sóng tới. $V_2=V_3=\frac{-j}{\sqrt2}\cdot2=$ **1,414∠−90° V**. Mỗi tải nhận $\frac{1{,}414^2}{2\cdot75}=$ **13,33 mW**; P1 cấp 26,67 mW. (b) Ô (1,2), (1,3), (2,1), (3,1) nhân −1; ô (2,3), (3,2) nhân $e^{-j360^\circ}=1$. $[S']=-[S]=\frac{+j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}$. Lời giải: [chua-de/HK242-C2.md](chua-de/HK242-C2.md).
- Bài 2: $[S']=\begin{bmatrix}0&-j/2&-1/2\\-j/2&0&-j/2\\-1/2&-j/2&0\end{bmatrix}$. Lời giải: [chua-de/HK241-C2.md](chua-de/HK241-C2.md).
- Bài 3: (a) $S_{11}=S_{44}=0$, $S_{41}=S_{14}=j\Gamma$ với $\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$, với mọi $Z_L$. (b) Lấy $Z_0=50$ Ω, "3 dB" là $\vert S_{41}\vert^2=\frac12$: $\vert\Gamma\vert=\frac{1}{\sqrt2}$, $Z_L$ thuần trở = **291,4 Ω** hoặc **8,58 Ω**. Với $Z_4=100$ Ω: $\Gamma_4=\frac13$, $P_{Z_4}=$ **1,11 mW** (0,46 dBm) khi $V_S$ là biên độ đỉnh. Cách hiểu khác và lời giải: [chua-de/HK243-C2.md](chua-de/HK243-C2.md).
- Bài 4: $\Gamma=S_{11}-\frac{S_{12}S_{21}}{1+S_{22}}=0{,}15-\frac{0{,}7225}{1{,}2}=-0{,}452$ ⇒ RL = **6,90 dB**. Khớp slide.
- Bài 5: ngắn mạch: $a_3=-b_3$. $b_3=0{,}5a_1$ ⇒ $a_3=-0{,}5a_1$. (a) $b_1=0{,}5a_3$ ⇒ $\Gamma_1=$ **−0,25**. (b) $b_2=0{,}5a_1+0{,}2a_3=$ **0,4**$\,a_1$.
- Bài 6: $\Gamma_1=S_{11}-\frac{S_{13}S_{31}}{1+S_{33}}=j0{,}178-(0{,}4\angle45^\circ)^2=j0{,}178-j0{,}16=$ **0,018∠90°**.
- Bài 7: $\Gamma_2=-1$, $\Gamma_3=0$. $b_1=S_{12}\Gamma_2S_{21}a_1=\frac12a_1$: về P1 **0,5 mW**. P3 vẫn nhận **1 mW** (không bị ảnh hưởng). Điện trở nhận $\frac14\vert a_2\vert^2$ = **0,5 mW**. Tổng 2 mW. Ngắn mạch một ngõ ra không làm hỏng ngõ kia: đó là ích lợi của cách ly.
</details>

## 7. Lỗi hay gặp

- Dùng $S_{11}$ làm $\Gamma_{in}$ khi cổng kia không phối hợp.
- Quên rằng sóng dội từ tải phải đi qua mạng thêm một lần (nhân S lần nữa).
- Tính công suất tải bằng $\frac12\vert b_k\vert^2$, quên trừ phần tải dội lại.
- Dịch mặt phẳng: nhân $e^{-j\theta}$ một lần cho $S_{ii}$ (đúng là hai lần); hoặc dùng dấu + (dời ra ngoài là trễ pha, dấu −).
- Áp công thức dịch mặt phẳng cho dây khác $Z_0$.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 6.3 | Tính $\Gamma_{in}$ của mạng 2 cửa có tải bất kỳ (công thức và đồ thị dòng tín hiệu) | [ ] |
| 6.3 | Tính sóng, điện áp, công suất ở từng tải và công suất mất trong mạng nhiều cửa | [ ] |
| 6.3 | Tính S mới khi thêm dây λ/4, λ/2 hoặc dài bất kỳ ở một hay nhiều cổng | [ ] |
| 6.2 | Giải thích vì sao dịch mặt phẳng không đổi tính phối hợp và cách ly | [ ] |

**Nguồn:** Slide chung Ch3 (`lectures/common`): tr. PDF 17 (Example 4(c)), 18–19 (công suất), 20 (dịch mặt phẳng), 21–22 (S tổng quát), 26–27 (Exercise 3, 4). Slide thầy Hiếu Ch3: tr. PDF 31 (công suất), 39–40 (dịch mặt phẳng). Pozar: dịch mặt phẳng tr. PDF 204–205, đồ thị dòng tín hiệu mục 4.5 tr. PDF 214–219, Wilkinson tr. PDF 348–352. Review tr. 8. Đề HK241 tr. 1, HK242 (`test/HK242_2.jpg`), HK243 (`test/HK243_1.jpg`, `HK243_2.jpg`). Mọi số tính lại bằng Python: `hinh/src/check_03c.py`.
