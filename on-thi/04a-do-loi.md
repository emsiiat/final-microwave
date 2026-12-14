# 04a · File .s2p; Γ nhìn vào transistor; độ lợi $G_T$

> **Mục tiêu:** đọc được bảng .s2p; tính Γ nhìn vào hai cực transistor khi gắn nguồn, tải bất kỳ; tính $G_T$ (và $G_P$, $G_A$, $G_{TU}$) cùng công suất ra tải. Đây là ý (a), (b) của Câu 3, khoảng 1,5 điểm.
> **Cần trước:** 03a (sóng a/b, $\vert S_{21}\vert^2$ là tỉ số công suất), 03c ($\Gamma_{in}$ khi cổng kia gắn tải), file 01 ($\Gamma=\frac{Z-Z_0}{Z+Z_0}$, công suất khả dụng).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| HK241 C3(a), HK242 C3(a) (0,5đ mỗi đề), Review Q3(a) | Ý nghĩa các thành phần trong bảng .s2p |
| HK241 C3(b), HK242 C3(b) (1đ mỗi đề), HK221 C3 | $G_T$ khi nguồn 50 Ω, tải 50 Ω |
| Review Q5(b), (c) | $\Gamma_L$, $\Gamma_{in}$ khi tải $100+j50$ Ω; $G_T$ (dB), so với $G_{TU}$ |
| HK243 C3(b) | $G_T$, với S tính từ mô hình transistor (03b Bài 7) |
| HK2 2020-2021 C3(a), HK191 C3(a) | $G_T$ và công suất trên tải (dBm) |

## 1. Hiểu bằng hình

![Sơ đồ khối bộ khuếch đại: bốn hệ số phản xạ, ba loại độ lợi](hinh/kd-0-so-do.png)

**Transistor là một mạng 2 cửa.**
- Có S như mọi mạng ở chặng 03. Khác mạng thụ động ở hai điểm: $\vert S_{21}\vert>1$ (khuếch đại) và $S_{12}$ nhỏ nhưng khác 0 (một phần tín hiệu ra lọt ngược về ngõ vào).
- Hai mạng phối hợp (lossless: chỉ có L, C, đoạn dây, stub) đặt hai bên để transistor "thấy" nguồn và tải như ý muốn.

**Bốn hệ số phản xạ**, đều tính với $Z_0=50$ Ω, đứng tại hai cực của transistor:
- $\Gamma_S$, $\Gamma_L$: nhìn từ cực transistor ra phía nguồn, phía tải. Do nguồn, tải và mạng phối hợp tạo ra. Người thiết kế **chọn** được.
- $\Gamma_{in}$, $\Gamma_{out}$: nhìn vào transistor. Do transistor tạo ra và **phụ thuộc đầu kia**: $\Gamma_{in}$ đổi khi $\Gamma_L$ đổi, vì sóng dội từ tải lọt ngược qua $S_{12}$ (đúng hình 03c mục 1a).

**Ba loại độ lợi** khác nhau ở chỗ "chia cho công suất nào":

| Độ lợi | Định nghĩa | Bỏ qua chỗ lệch nào | Phụ thuộc |
|---|---|---|---|
| $G_T$ (transducer gain, độ lợi chuyển đổi) | $P_L/P_{AVS}$: công suất tải nhận được chia công suất **lớn nhất** nguồn có thể cho | không bỏ qua gì | $\Gamma_S$ và $\Gamma_L$ |
| $G_P$ (power gain, độ lợi công suất) | $P_L/P_{in}$: chia công suất thật sự vào transistor | lệch ở ngõ vào | chỉ $\Gamma_L$ |
| $G_A$ (available gain, độ lợi khả dụng) | $P_{AVN}/P_{AVS}$: công suất transistor **có thể** cho ra | lệch ở ngõ ra | chỉ $\Gamma_S$ |

- $G_T$ là độ lợi "thật" của cả mạch, đề hỏi nhiều nhất. Luôn có $G_T\le G_P$, $G_T\le G_A$. Bằng nhau khi phía bị bỏ qua được phối hợp liên hợp.
- $G_T$ tách được thành ba thừa số $G_T=G_S\cdot G_0\cdot G_L$:
  - $G_0=\vert S_{21}\vert^2$: transistor tự nó, khi cả hai đầu là 50 Ω.
  - $G_S$: được hay mất do phối hợp ngõ vào. $G_L$: do ngõ ra.
  - Nguồn, tải đều 50 Ω: $G_S=G_L=1$ nên $G_T=\vert S_{21}\vert^2$. Vì vậy ý (b) của HK241, HK242 chỉ là một phép bình phương.

## 2. Công thức

**File .s2p (định dạng Touchstone)**

| Dòng | Ví dụ (HK241) | Nghĩa |
|---|---|---|
| `!` … | `! N-channel MOSFET`, `! Vds = 2.2 V Id = 12 mA` | Chú thích: loại linh kiện, điểm phân cực (bias) lúc đo. Máy đọc bỏ qua dòng bắt đầu bằng `!` |
| `#` (option line) | `# GHz S MA R 50` | `GHz`: đơn vị cột tần số. `S`: số liệu là tham số tán xạ. `MA`: mỗi số phức ghi **mô-đun** (magnitude) rồi **góc độ** (angle, độ). `R 50`: trở kháng chuẩn $Z_0=50$ Ω |
| Bảng S, 9 cột | `3.0 0.411 -165.5 3.736 22.7 0.119 23.1 0.240 -97.3` | f; $S_{11}$; $S_{21}$; $S_{12}$; $S_{22}$ (mỗi tham số 2 cột). **$S_{21}$ đứng trước $S_{12}$** |
| Bảng nhiễu, 5 cột | `3.0 0.500 0.339 143.3 0.047` | f; $F_{min}$ (dB); $\vert\Gamma_{opt}\vert$; $\angle\Gamma_{opt}$; $R_n/50$ (điện trở nhiễu chuẩn hóa $r_n$). Dùng ở 04e |

- Option line còn có thể là `DB` (mô-đun theo dB, góc) hoặc `RI` (phần thực, phần ảo). Thiếu chữ nào thì máy dùng mặc định: GHz, S, MA, R 50.
- Review Q3 in `# GHz S MAR 50`: thiếu dấu cách, đọc là `MA R 50`.

**Γ và độ lợi**

| Đại lượng | Công thức | Ghi chú |
|---|---|---|
| Γ của nguồn, tải nối thẳng | $\Gamma_S=\dfrac{Z_S-Z_0}{Z_S+Z_0}$, $\;\Gamma_L=\dfrac{Z_L-Z_0}{Z_L+Z_0}$ | 50 Ω thì Γ = 0 |
| Γ nhìn vào cực G | $\Gamma_{in}=S_{11}+\dfrac{S_{12}S_{21}\Gamma_L}{1-S_{22}\Gamma_L}$ | 03c. $\Gamma_L=0$ hoặc $S_{12}=0$ thì $\Gamma_{in}=S_{11}$ |
| Γ nhìn vào cực D | $\Gamma_{out}=S_{22}+\dfrac{S_{12}S_{21}\Gamma_S}{1-S_{11}\Gamma_S}$ | |
| Độ lợi chuyển đổi | $G_T=\underbrace{\dfrac{1-\vert\Gamma_S\vert^2}{\vert1-\Gamma_S\Gamma_{in}\vert^2}}_{G_S}\;\underbrace{\vert S_{21}\vert^2}_{G_0}\;\underbrace{\dfrac{1-\vert\Gamma_L\vert^2}{\vert1-S_{22}\Gamma_L\vert^2}}_{G_L}$ | dạng dễ dùng nhất |
| Đơn hướng ($S_{12}=0$) | $G_{TU}$: như $G_T$ nhưng thay $\Gamma_{in}$ bằng $S_{11}$ | dùng khi $S_{12}$ rất nhỏ |
| Độ lợi công suất | $G_P=\dfrac{\vert S_{21}\vert^2\left(1-\vert\Gamma_L\vert^2\right)}{\left(1-\vert\Gamma_{in}\vert^2\right)\vert1-S_{22}\Gamma_L\vert^2}$ | |
| Độ lợi khả dụng | $G_A=\dfrac{\vert S_{21}\vert^2\left(1-\vert\Gamma_S\vert^2\right)}{\vert1-S_{11}\Gamma_S\vert^2\left(1-\vert\Gamma_{out}\vert^2\right)}$ | dùng nhiều ở 04c, 04e |
| Công suất khả dụng của nguồn | $P_{AVS}=\dfrac{\vert V_s\vert^2}{8\,\mathrm{Re}\,Z_S}$ | $V_s$: biên độ đỉnh, hở mạch. Nếu là hiệu dụng: $\frac{V_{rms}^2}{4R_S}$ |
| Công suất ra tải | $P_L=G_T\,P_{AVS}$, $\;P_L\,(\text{dBm})=P_{AVS}\,(\text{dBm})+G_T\,(\text{dB})$ | dBm: so với 1 mW |
| Công suất vào transistor | $P_{in}=P_{AVS}\,\dfrac{\left(1-\vert\Gamma_S\vert^2\right)\left(1-\vert\Gamma_{in}\vert^2\right)}{\vert1-\Gamma_S\Gamma_{in}\vert^2}$ | $\Gamma_S=0$: $P_{in}=P_{AVS}\left(1-\vert\Gamma_{in}\vert^2\right)$ |

- Hai trường hợp đặc biệt hay ra thi:
  - $\Gamma_S=\Gamma_L=0$ (nguồn, tải 50 Ω, không có mạng phối hợp): $G_T=\vert S_{21}\vert^2$.
  - $\Gamma_S=0$, $\Gamma_L$ bất kỳ: $G_T=G_{TU}$ **đúng tuyệt đối**, dù $S_{12}\ne0$. Thừa số $G_S$ của cả hai bằng 1. $S_{12}$ vẫn làm $\Gamma_{in}\ne S_{11}$, nhưng sóng dội ở ngõ vào bị nguồn 50 Ω hấp thụ hết, không quay lại.
- Đổi dB: độ lợi là tỉ số công suất nên $G\,(\text{dB})=10\log_{10}G$. Riêng $\vert S_{21}\vert$ là tỉ số biên độ: $G_0\,(\text{dB})=20\log_{10}\vert S_{21}\vert$.

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Đọc đúng hàng tần số. Chép $S_{11}$, $S_{21}$, $S_{12}$, $S_{22}$, nhớ $S_{21}$ đứng trước $S_{12}$ | Lấy nhầm $S_{12}$ làm $S_{21}$ thì độ lợi sai cả nghìn lần |
| 2 | Tính $\Gamma_S$, $\Gamma_L$ (50 Ω cho Γ = 0) | Mọi công thức dùng Γ theo chuẩn 50 Ω của file .s2p |
| 3 | Nếu $\Gamma_L\ne0$: tính $\Gamma_{in}$ theo từng mảnh $S_{12}S_{21}\Gamma_L$, $1-S_{22}\Gamma_L$, thương, rồi cộng $S_{11}$ | Nhân chia ở dạng cực, cộng trừ ở dạng đại số: ít sai nhất |
| 4 | Tính $G_S$, $G_0$, $G_L$, nhân lại, đổi dB | Thấy ngay phần nào được lợi, phần nào mất |
| 5 | Đề hỏi công suất: $P_{AVS}=\frac{\vert V_s\vert^2}{8R_S}$, rồi $P_L=G_TP_{AVS}$ | $G_T$ định nghĩa theo $P_{AVS}$ |
| 6 | Kiểm: $G_T\le G_P$, $G_T\le G_A$; $\vert\Gamma_{in}\vert<1$ (nếu > 1: transistor có thể dao động, xem 04b) | Bắt lỗi tính |

## 4. Bài mẫu

### 4a. Review Question 5 (b), (c) (review tr. 6)

Tầng khuếch đại FET cực nguồn chung, f = 4,0 GHz, nối giữa nguồn 50 Ω và tải $Z_L=100+j50$ Ω. S (chuẩn 50 Ω): $S_{11}=0{,}60\angle{-130^\circ}$, $S_{21}=3{,}20\angle45^\circ$, $S_{12}=0{,}08\angle30^\circ$, $S_{22}=0{,}45\angle{-75^\circ}$.
(a) Tính K, $\vert\Delta\vert$; ổn định hay không (làm ở 04b). (b) Tính $\Gamma_L$ và $\Gamma_{in}$ nhìn vào cực G. (c) Tính $G_T$ (dB) với $Z_S=50$ Ω, $Z_L=100+j50$ Ω; so với độ lợi đơn hướng $G_{TU}$.

**(b)**

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | $\Gamma_L$ | $\frac{50+j50}{150+j50}=0{,}4+j0{,}2=0{,}447\angle26{,}57^\circ$ | |
| 2 | Tử: $S_{12}S_{21}\Gamma_L$ | $0{,}256\angle75^\circ\cdot0{,}447\angle26{,}57^\circ=0{,}1145\angle101{,}57^\circ$ | Nhân dạng cực: nhân mô-đun, cộng góc |
| 3 | Mẫu: $1-S_{22}\Gamma_L$ | $S_{22}\Gamma_L=0{,}2012\angle{-48{,}43^\circ}=0{,}1335-j0{,}1506$, nên $1-S_{22}\Gamma_L=0{,}8665+j0{,}1506=0{,}8795\angle9{,}86^\circ$ | Phép trừ phải làm ở dạng đại số |
| 4 | Thương | $0{,}1302\angle91{,}71^\circ=-0{,}0039+j0{,}1301$ | |
| 5 | Cộng $S_{11}=-0{,}3857-j0{,}4596$ | $\Gamma_{in}=-0{,}3896-j0{,}3295=$ **$0{,}510\angle{-139{,}8^\circ}$** ($Z_{in}=18{,}1-j16{,}2$ Ω) | Khác $S_{11}=0{,}600\angle{-130^\circ}$ vì sóng dội từ tải lọt ngược qua $S_{12}$ |

**(c)**

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | $G_S$ | $\Gamma_S=0$ nên $G_S=1$ (0 dB) | Nguồn 50 Ω |
| 2 | $G_0$ | $3{,}2^2=10{,}24$ (10,10 dB) | |
| 3 | $G_L$ | $\frac{1-0{,}2}{0{,}8795^2}=\frac{0{,}8}{0{,}7735}=1{,}034$ (+0,15 dB) | Tải này tình cờ gần $S_{22}^*$ hơn 50 Ω, nên được lợi chút ít |
| 4 | $G_T$ | $1\cdot10{,}24\cdot1{,}034=10{,}59$, tức **10,25 dB** | |
| 5 | $G_{TU}$ | Thay $\Gamma_{in}$ bằng $S_{11}$ trong $G_S$: vẫn bằng 1. $G_{TU}=G_T=$ **10,25 dB** | $\Gamma_S=0$ thì $G_S$ không chứa $\Gamma_{in}$ |
| 6 | Nhận xét | Bằng nhau **không** có nghĩa $S_{12}$ vô hại: $\Gamma_{in}$ vẫn đổi (0,600 → 0,510). Chỉ là nguồn 50 Ω hấp thụ hết sóng dội nên công suất ra tải không đổi | Khi $\Gamma_S\ne0$ hai số khác nhau (Bài 7) |

- Kiểm: $G_P=14{,}32$ (11,56 dB) ≥ $G_T$. Chênh 1,31 dB đúng bằng $-10\log\left(1-\vert\Gamma_{in}\vert^2\right)=-10\log0{,}740$: phần công suất dội về nguồn ở ngõ vào.
- Để so: nếu tải là $S_{22}^*$ thì $G_T=11{,}09$ dB; phối hợp liên hợp đồng thời cho tối đa 14,32 dB (04c, Bài 8).

### 4b. Review Question 3 (a) (review tr. 7)

Đề: giải thích dòng `# GHz S MAR 50` và từng cột của hai bảng.

| Phần | Trả lời |
|---|---|
| `#` | Dòng tùy chọn (option line) của file Touchstone, cho biết cách đọc các số bên dưới |
| `GHz` | Cột đầu là tần số, đơn vị GHz |
| `S` | Số liệu là tham số tán xạ (không phải Y, Z) |
| `MA` (đề in dính "MAR") | Mỗi tham số ghi bằng mô-đun và góc (độ) |
| `R 50` | Mọi tham số đo với trở kháng chuẩn $Z_0=50$ Ω |
| Bảng 1: f, S11, S21, S12, S22 | Tần số 3,0 GHz; $S_{11}=0{,}460\angle{-142^\circ}$: hệ số phản xạ ngõ vào khi ngõ ra gắn 50 Ω; $S_{21}=3{,}850\angle31{,}5^\circ$: hệ số truyền thuận (độ lợi áp, $\vert S_{21}\vert^2=11{,}71$ dB); $S_{12}=0{,}108\angle27^\circ$: truyền ngược (cách ly ngược); $S_{22}=0{,}275\angle{-86{,}5^\circ}$: phản xạ ngõ ra khi ngõ vào gắn 50 Ω |
| Bảng 2: f, Fmin, Gamma_opt, Rn/50 | $F_{min}=0{,}58$ dB: hệ số nhiễu nhỏ nhất đạt được; $\Gamma_{opt}=0{,}380\angle122^\circ$: hệ số phản xạ nguồn phải tạo để đạt $F_{min}$; $R_n/50=0{,}055$: điện trở nhiễu chuẩn hóa, cho biết NF tăng nhanh thế nào khi $\Gamma_S$ lệch khỏi $\Gamma_{opt}$ (04e) |

## 5. Câu hỏi hiểu

1. Vì sao $\Gamma_{in}\ne S_{11}$ khi tải không phải 50 Ω? Khi nào thì bằng?
2. Đề cho $G_T=12$ dB, $P_{AVS}=-20$ dBm. Công suất ra tải bao nhiêu? Công suất vào transistor có chắc là −20 dBm không?
3. Vì sao luôn có $G_T\le G_A$?
4. Một bạn tính $G_T$ của HK241 (50 Ω hai đầu) ra 5,72 dB. Bạn đó sai ở đâu?
5. Nối thẳng transistor vào nguồn, tải 50 Ω được $G_T=\vert S_{21}\vert^2$. Thêm mạng phối hợp thì $G_T$ có chắc tăng không?

<details><summary>Đáp án</summary>

1. $\Gamma_{in}$ là sóng dội về cực G chia sóng tới. Ngoài phần dội ngay ($S_{11}$) còn phần đi qua transistor ($S_{21}$), dội ở tải ($\Gamma_L$), lọt ngược về ($S_{12}$). Bằng $S_{11}$ khi $\Gamma_L=0$ hoặc $S_{12}=0$.
2. $P_L=-20+12=-8$ dBm. Không: $P_{in}=P_{AVS}$ chỉ khi ngõ vào phối hợp liên hợp ($\Gamma_S=\Gamma_{in}^*$). Nguồn 50 Ω thì $P_{in}=P_{AVS}\left(1-\vert\Gamma_{in}\vert^2\right)$.
3. $G_A$ tính như thể tải nhận được mọi công suất transistor có thể cho ($P_{AVN}$). Tải thật chỉ nhận $P_L\le P_{AVN}$.
4. Bạn đó lấy $10\log3{,}736=5{,}72$ dB, quên bình phương. Đúng: $10\log3{,}736^2=20\log3{,}736=11{,}45$ dB.
5. Không chắc. Mạng phối hợp đúng (04c) cho $G_S\ge1$; nhưng $G_L$ có thể < 1 khi transistor không đơn hướng (Review Q3: $G_L=-1{,}30$ dB mà $G_T$ vẫn lớn nhất). Mạng chọn sai thì $G_T$ giảm.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK241 C3(a), (b)** (`test/HK241.pdf` tr. 2): MOSFET cực S chung, file .s2p:
```
! N-channel MOSFET
! Vds = 2.2 V  Id = 12 mA
# GHz S MA R 50
!  f   S11           S21          S12          S22
  1.0  0.450 -140.5  3.998 33.9   0.101 26.8   0.265 -88.9
  2.0  0.425 -154.2  3.910 28.2   0.112 25.2   0.239 -91.6
  3.0  0.411 -165.5  3.736 22.7   0.119 23.1   0.240 -97.3
!  f   Fmin  Gammaopt     Rn/50
  1.0  0.450 0.372 124.5  0.058
  2.0  0.490 0.356 134.1  0.052
  3.0  0.500 0.339 143.3  0.047
```
(a) (0,5đ) Ý nghĩa các thành phần trong bảng. (b) (1đ) $G_T$ ở 3 GHz, nguồn nội trở 50 Ω, tải 50 Ω.

**Bài 2 [Ưu tiên] HK242 C3(a), (b)** (`test/HK242_3.jpg`): JFET, Vds = 2,5 V, Id = 15 mA, **cùng các con số** như Bài 1 nhưng ba hàng ghi 5,0 / 6,0 / 7,0 GHz. Hỏi $G_T$ ở **5 GHz**, nguồn và tải 50 Ω.

**Bài 3** (HK221 C3, `test/HK221.jpg`): cùng bảng, hàng thứ hai ghi 4 GHz ($S_{21}=3{,}910\angle28{,}2^\circ$). $G_T$ với nguồn, tải 50 Ω?

**Bài 4 [Ưu tiên] HK243 C3(b)** (`test/HK243_2.jpg`): transistor có S tính ở 03b Bài 7: $S_{11}=0{,}707\angle{-135^\circ}$, $S_{21}=9{,}62\angle99{,}7^\circ$, $S_{12}=0$, $S_{22}=0{,}274\angle24{,}9^\circ$. Nguồn 50 Ω, áp hở mạch 1 V; tải 50 Ω. Tính $G_T$ và công suất trên tải.

**Bài 5** (slide chung tr. PDF 21, Example 1 = Pozar Ex 12.1): BJT ở 1 GHz, $S_{11}=0{,}38\angle{-158^\circ}$, $S_{21}=3{,}5\angle80^\circ$, $S_{12}=0{,}11\angle54^\circ$, $S_{22}=0{,}40\angle{-43^\circ}$. $Z_S=25$ Ω, $Z_L=40$ Ω. Tính $G=G_P$, $G_A$, $G_T$.

**Bài 6** (HK2 2020-2021 C3(a)): GaN 10 GHz, $S_{11}=0{,}6\angle150^\circ$, $S_{12}=0{,}05\angle50^\circ$, $S_{21}=4{,}5\angle60^\circ$, $S_{22}=0{,}4\angle60^\circ$. Nối thẳng vào nguồn 50 Ω, biên độ áp hở mạch 10 mV; tải $Z_L=20-j30$ Ω. Tính $G_T$ và công suất trên tải.

**Bài 7. Biến thể của bài mẫu:** giữ nguyên Review Q5 nhưng nguồn có nội trở **25 Ω**. Tính $G_T$ và $G_{TU}$. Lần này có bằng nhau không? Vì sao?

**Bài 8** (HK191 C3(a)): SiGe HBT 6 GHz, $S_{11}=0{,}7\angle{-72^\circ}$, $S_{21}=4\angle130^\circ$, $S_{12}=0{,}08\angle54^\circ$, $S_{22}=0{,}75\angle{-45^\circ}$. Nguồn áp đỉnh 4 V, nội trở 50 Ω, nối thẳng; tải 50 Ω. Công suất vào transistor và trên tải (dBm)?

Ba bài sau là bài tập slide chung giao ở tr. PDF 39 ("Exercise: Pozar 12.1–12.4"), lấy từ phần Problems của Pozar (tr. PDF 622). Bài 12.4 nằm ở 04b.

**Bài 9** (Pozar Problem 12.1): nguồn 50 Ω, một bộ suy hao 3 dB phối hợp ($S_{11}=S_{22}=0$, $\vert S_{21}\vert=\vert S_{12}\vert=10^{-3/20}$), tải 50 Ω. (a) Tính $G_P$, $G_A$, $G_T$. (b) Đổi tải thành 25 Ω thì sao? (c) Đổi nội trở nguồn thành 25 Ω thì sao?

**Bài 10** (Pozar Problem 12.2): SiGe HBT BFP640F ở 1 GHz, $S_{11}=0{,}91\angle{-44^\circ}$, $S_{12}=0{,}06\angle68^\circ$, $S_{21}=3{,}92\angle149^\circ$, $S_{22}=0{,}93\angle{-17^\circ}$. Không có mạch phối hợp. (a) $G_P$, $G_A$, $G_T$ với $Z_S=Z_L=50$ Ω. (b) Giả sử đơn hướng ($S_{12}=0$): tìm $Z_S$, $Z_L$ cho từng độ lợi lớn nhất.

**Bài 11** (Pozar Problem 12.3): GaAs HBT, $S_{11}=0{,}61\angle{-170^\circ}$, $S_{12}=0{,}06\angle70^\circ$, $S_{21}=2{,}3\angle80^\circ$, $S_{22}=0{,}72\angle{-25^\circ}$. Nguồn $V_s=2$ V (đỉnh), $Z_S=25$ Ω; tải $Z_L=100$ Ω. (a) $G_P$, $G_A$, $G_T$, $G_{TU}$. (b) Công suất khả dụng của nguồn và công suất trên tải.

<details><summary>Đáp số</summary>

- Bài 1: (a) như bài mẫu 4b; thêm hai dòng chú thích: transistor kênh N, phân cực Vds = 2,2 V, Id = 12 mA (S chỉ đúng ở điểm phân cực này). (b) $\vert S_{21}\vert^2=3{,}736^2=13{,}96$, **$G_T=11{,}45$ dB**. Lời giải: [chua-de/HK241-C3.md](chua-de/HK241-C3.md).
- Bài 2: $3{,}998^2=15{,}98$, **12,04 dB**. Lời giải: [chua-de/HK242-C3.md](chua-de/HK242-C3.md).
- Bài 3: $3{,}910^2=15{,}29$, **11,84 dB**.
- Bài 4: $G_T=9{,}617^2=92{,}49$, **19,66 dB**. Lấy 1 V là biên độ đỉnh: $P_{AVS}=\frac{1^2}{8\cdot50}=2{,}5$ mW (3,98 dBm), $P_L=231{,}2$ mW (**23,64 dBm**). Lời giải: [chua-de/HK243-C3.md](chua-de/HK243-C3.md).
- Bài 5: $\Gamma_S=-0{,}333$, $\Gamma_L=-0{,}111$; $\Gamma_{in}=0{,}365\angle{-152{,}0^\circ}$, $\Gamma_{out}=0{,}545\angle{-43{,}0^\circ}$; $G=13{,}09$ (11,17 dB), $G_A=19{,}84$ (12,97 dB), $G_T=12{,}60$ (11,01 dB). Khớp Pozar. **Slide chung in sai** $G=6{,}53$, $G_A=27{,}52$, $G_T=12{,}36$: riêng $G=6{,}53<G_T$ đã vô lý, vì luôn có $G_T\le G_P$.
- Bài 6: $\Gamma_L=0{,}557\angle{-111{,}8^\circ}$, $\Gamma_{in}=0{,}465\angle144{,}9^\circ$; $G_T=18{,}04$ (**12,56 dB**). $P_{AVS}=\frac{0{,}01^2}{8\cdot50}=250$ nW (−36,02 dBm), $P_L=4{,}51$ µW (**−23,46 dBm**).
- Bài 7: $\Gamma_S=-\frac13$. $G_S$ thật $=\frac{1-1/9}{\vert1-\Gamma_S\Gamma_{in}\vert^2}=\frac{0{,}889}{0{,}769}=1{,}156$; đơn hướng $=\frac{0{,}889}{\vert1-\Gamma_SS_{11}\vert^2}=\frac{0{,}889}{0{,}783}=1{,}135$. $G_T=12{,}24$ (**10,88 dB**), $G_{TU}=12{,}03$ (**10,80 dB**): lệch 0,08 dB. Nguồn không còn hấp thụ hết sóng dội, nên $\Gamma_{in}$ (chứa $S_{12}$) đi vào kết quả.
- Bài 8: $P_{AVS}=\frac{4^2}{8\cdot50}=40$ mW (16,02 dBm). $P_{in}=40\left(1-0{,}7^2\right)=20{,}4$ mW (**13,10 dBm**). $P_L=4^2\cdot40=640$ mW (**28,06 dBm**). Câu (b) của đề này có bẫy ổn định: xem 04b Bài 6.
- Bài 9: $\vert S_{21}\vert^2=0{,}501$. (a) Mọi Γ bằng 0: $G_P=G_A=G_T=$ **−3,00 dB**. (b) $\Gamma_L=-\frac13$, $\Gamma_{in}=0{,}501\cdot(-\frac13)=-0{,}167$: $G_P=0{,}458$ (**−3,39 dB**), $G_A$ **giữ −3,00 dB** (không phụ thuộc tải), $G_T=0{,}446$ (**−3,51 dB**). (c) Hiểu là tải trở lại 50 Ω: $\Gamma_S=-\frac13$, $\Gamma_{out}=-0{,}167$: $G_P$ **giữ −3,00 dB** (không phụ thuộc nguồn), $G_A$ = −3,39 dB, $G_T$ = −3,51 dB. Nếu giữ cả hai 25 Ω: $G_P=G_A=-3{,}39$ dB, $G_T=-3{,}53$ dB. Bài này luyện ý: $G_P$ chỉ tùy tải, $G_A$ chỉ tùy nguồn.
- Bài 10: (a) $\Gamma_S=\Gamma_L=0$: $G_P=\frac{\vert S_{21}\vert^2}{1-\vert S_{11}\vert^2}=89{,}4$ (**19,51 dB**), $G_A=\frac{\vert S_{21}\vert^2}{1-\vert S_{22}\vert^2}=113{,}7$ (**20,56 dB**), $G_T=\vert S_{21}\vert^2=15{,}37$ (**11,87 dB**). (b) Đơn hướng: $G_P$ lớn nhất khi $\Gamma_L=S_{22}^*$ (nguồn tùy ý), $G_A$ lớn nhất khi $\Gamma_S=S_{11}^*$ (tải tùy ý), $G_T$ lớn nhất khi cả hai; cả ba cùng bằng $\frac{\vert S_{21}\vert^2}{(1-\vert S_{11}\vert^2)(1-\vert S_{22}\vert^2)}=661{,}7$ (**28,21 dB**), với $Z_S=16{,}6+j121{,}8$ Ω, $Z_L=78{,}4+j315{,}5$ Ω. **Nhưng** transistor này có K = 0,049 và U = 8,6: giả thiết đơn hướng sai hẳn. Tính với $S_{12}$ thật, $\Gamma_L=S_{22}^*$ cho $\vert\Gamma_{in}\vert=1{,}96>1$: mạch sẽ dao động (04b). Luôn kiểm ổn định trước khi tin con số.
- Bài 11: $\Gamma_S=-\frac13$, $\Gamma_L=+\frac13$; $\Gamma_{in}=0{,}651\angle{-173{,}8^\circ}$, $\Gamma_{out}=0{,}777\angle{-25{,}2^\circ}$. $G_P=13{,}10$ (**11,17 dB**), $G_A=18{,}55$ (**12,68 dB**), $G_T=10{,}90$ (**10,38 dB**), $G_{TU}=10{,}48$ (**10,20 dB**). $P_{AVS}=\frac{2^2}{8\cdot25}=20$ mW (**13,01 dBm**), $P_L=218{,}1$ mW (**23,39 dBm**). (K = 0,74 nhưng với nguồn, tải này $\vert\Gamma_{in}\vert$, $\vert\Gamma_{out}\vert<1$ nên mạch yên.)
</details>

## 7. Lỗi hay gặp

- Đọc nhầm cột: lấy $S_{12}$ (cột thứ tư, thứ năm của hàng) làm $S_{21}$.
- Quên bình phương $\vert S_{21}\vert$, hoặc lấy $20\log$ cho $G_T$ (đã là tỉ số công suất, phải $10\log$).
- Dùng $S_{11}$ thay $\Gamma_{in}$ khi cả $\Gamma_S$ và $\Gamma_L$ đều khác 0.
- Cộng hai số phức ở dạng cực (cộng mô-đun, cộng góc). Chỉ nhân chia mới làm ở dạng cực.
- $P_{AVS}$ dùng $\frac{V^2}{4R}$ khi đề cho biên độ đỉnh (đúng: $\frac{V^2}{8R}$). Đề không nói rõ thì ghi giả thiết.
- Viết dBm cho tỉ số, hoặc dB cho công suất.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 7.1 | Giải thích từng dòng, từng cột của file .s2p (cả bảng nhiễu) | [ ] |
| 7.1 | Tính $\Gamma_{in}$, $\Gamma_{out}$ khi gắn nguồn, tải bất kỳ | [ ] |
| 7.2 | Phân biệt $G_T$, $G_P$, $G_A$, $G_{TU}$; tính $G_T=G_SG_0G_L$ | [ ] |
| 7.2 | Tính công suất vào transistor và ra tải (mW, dBm) | [ ] |

**Nguồn:** Slide chung Ch4 (`lectures/common/Chapter 4-Microwave Amplifier.pdf`): tr. PDF 16 (bảng S điển hình), 17–20 (định nghĩa và công thức $G_P$, $G_A$, $G_T$, $G_{TU}$), 21 (Example 1). Slide thầy Hiếu Ch4 (`lectures/Chapter 4_Microwave Amplifier Design.pdf`): tr. PDF 15–16 (công suất khả dụng), 17–21 ($G_P$, $G_A$, $G_T$, sơ đồ phụ thuộc), 22 ($G_T$ đơn hướng $=G_s\,G_o\,G_L$). Pozar: tr. PDF 578–582 (mục 12.1, Ex 12.1), 622 (Problems 12.1–12.3, slide chung tr. PDF 39 giao). Review tr. 6, 7. Đề: HK241 tr. 2, HK242 (`test/HK242_3.jpg`), HK221 (`test/HK221.jpg`), HK243 (`test/HK243_2.jpg`), `test/HK2 - 2020-2021.pdf`, `test/HK191.pdf`. Mọi số tính lại bằng Python: `hinh/src/check_04a.py`.
