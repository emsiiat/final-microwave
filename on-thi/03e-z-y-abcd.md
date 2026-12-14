# 03e · Z, Y, ABCD và đổi sang S (mức B)

> **Mục tiêu (mức B):** biết Z, Y, ABCD là gì; viết được ABCD của các phần tử cơ bản; nối xâu chuỗi bằng nhân ABCD, nối song song bằng cộng Y; đổi qua lại với S. Chưa thấy đề gần đây hỏi riêng phần này, nhưng nó là cách tính S nhanh cho mạch ghép nhiều tầng.
> **Cần trước:** 03b (S của mạng cơ bản), môn Mạch điện (ma trận Z, Y).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| HK221 C2(c) (1đ, đề cũ) | S khi nối xâu chuỗi và khi nối song song hai bộ suy hao 3 dB |
| Review Ex3.1 | Làm lại được bằng ABCD (cách thứ hai, để kiểm) |
| Đề cương mục 3.8 | Quan hệ giữa S và Z, Y, ABCD |

## 1. Hiểu bằng hình

![Nối xâu chuỗi, mạng T tách thành ba tầng, nối song song](hinh/s-4-abcd.png)

- **Z, Y** nối điện áp với dòng ở các cổng: $V=ZI$, $I=YV$, $Y=Z^{-1}$. Đo $Z_{ij}$ phải **hở mạch** các cổng khác, đo $Y_{ij}$ phải **ngắn mạch**. Ở siêu cao tần khó làm (03a), nên người ta đo S rồi đổi ra.
- **ABCD** nối (V, I) ở cổng 1 với (V, I) ở cổng 2. Dòng $I_2$ quy ước **chảy ra** khỏi cổng 2. Nhờ vậy dòng ra khỏi tầng trước chính là dòng vào tầng sau, và nối xâu chuỗi chỉ cần **nhân ma trận** theo thứ tự (hình a).
- S của hai tầng nối nhau **không** phải tích $S_AS_B$, vì sóng dội qua lại giữa hai tầng. Muốn nối tầng: nhân ABCD rồi đổi sang S, hoặc dùng công thức nối tầng.
- Hình b: mạng T của Ex3.1 là ba tầng: nối tiếp, song song, nối tiếp.
- Hình c: nối song song (cùng áp ở mỗi cổng, dòng cộng lại) thì **cộng Y**. Nối nối tiếp (cùng dòng, áp cộng lại) thì cộng Z.

## 2. Công thức

**Định nghĩa ABCD:** $\begin{bmatrix}V_1\\I_1\end{bmatrix}=\begin{bmatrix}A&B\\C&D\end{bmatrix}\begin{bmatrix}V_2\\I_2\end{bmatrix}$, $I_2$ chảy ra khỏi cổng 2.

**ABCD của phần tử cơ bản** (Pozar Bảng 4.1; slide thầy Hiếu tr. 11):

| Mạng | A | B | C | D |
|---|---|---|---|---|
| Nối tiếp Z | 1 | Z | 0 | 1 |
| Song song Y | 1 | 0 | Y | 1 |
| Đoạn dây $Z_c$, $\theta=\beta l$ | $\cos\theta$ | $jZ_c\sin\theta$ | $j\sin\theta/Z_c$ | $\cos\theta$ |
| Biến áp lý tưởng 1:N ($V_2=NV_1$) | $1/N$ | 0 | 0 | N |
| Mạng T: $Z_1$, Y, $Z_2$ | $1+Z_1Y$ | $Z_1+Z_2+Z_1Z_2Y$ | Y | $1+Z_2Y$ |

- Mạng thuận nghịch: $AD-BC=1$. Mạng đối xứng: $A=D$.
- Dây λ/2: ABCD $=-I$ (dùng ở 03d). Dây λ/4: $A=D=0$, $B=jZ_c$, $C=j/Z_c$.
- Biến áp: slide thầy Hiếu (tr. 12) vẽ 1:N nên ra $\begin{bmatrix}1/N&0\\0&N\end{bmatrix}$. Pozar Bảng 4.1 vẽ N:1 nên ghi $A=N$, $D=1/N$. Cùng một thứ, chỉ khác chỗ đặt N. Đi thi chép theo hình của đề.

**Đổi ABCD ↔ S** (hai cổng cùng $Z_0$; Pozar Bảng 4.2), đặt $\Delta=A+\frac{B}{Z_0}+CZ_0+D$:

| S theo ABCD | ABCD theo S |
|---|---|
| $S_{11}=\dfrac{A+B/Z_0-CZ_0-D}{\Delta}$ | $A=\dfrac{(1+S_{11})(1-S_{22})+S_{12}S_{21}}{2S_{21}}$ |
| $S_{12}=\dfrac{2(AD-BC)}{\Delta}$ | $B=Z_0\dfrac{(1+S_{11})(1+S_{22})-S_{12}S_{21}}{2S_{21}}$ |
| $S_{21}=\dfrac{2}{\Delta}$ | $C=\dfrac{1}{Z_0}\dfrac{(1-S_{11})(1-S_{22})-S_{12}S_{21}}{2S_{21}}$ |
| $S_{22}=\dfrac{-A+B/Z_0-CZ_0+D}{\Delta}$ | $D=\dfrac{(1-S_{11})(1+S_{22})+S_{12}S_{21}}{2S_{21}}$ |

**Đổi Z, Y ↔ S** (E là ma trận đơn vị): $S=(Z-Z_0E)(Z+Z_0E)^{-1}$, $\;Z=Z_0(E+S)(E-S)^{-1}$, $\;S=(E-Z_0Y)(E+Z_0Y)^{-1}$.

**Công thức nối tầng** (slide thầy Hiếu tr. 41; A trước, B sau; $\Delta_A=S_{11A}S_{22A}-S_{12A}S_{21A}$, $\Delta_B$ tương tự):
$$S=\frac{1}{1-S_{11B}S_{22A}}\begin{bmatrix}S_{11A}-S_{11B}\Delta_A & S_{12A}S_{12B}\\ S_{21A}S_{21B} & S_{22B}-S_{22A}\Delta_B\end{bmatrix}$$
Mẫu số $1-S_{11B}S_{22A}$ chính là vòng dội qua lại giữa hai tầng (giống $1-S_{22}\Gamma_L$ ở 03c). Hai tầng đều phối hợp thì $S_{21}=S_{21A}S_{21B}$: cộng dB.

**Ba chỗ slide in sai** (đã kiểm bằng Python và đối chiếu Pozar):
- Slide thầy Hiếu tr. PDF 38, công thức D: in "$-S_{12}S_{21}$", đúng là $+S_{12}S_{21}$ (Pozar Bảng 4.2). Dùng bản in sai thì đổi ngược ABCD → S → ABCD không ra lại ma trận cũ.
- Slide chung Ch3 tr. PDF 23: in $\Delta S=S_{11}S_{12}-S_{12}S_{21}$, đúng là $S_{11}S_{22}-S_{12}S_{21}$.
- Slide thầy Hiếu tr. PDF 13, dòng cuối: in $C=jY_c\cos(\beta l)$, đúng là $jY_c\sin(\beta l)$ (tr. 11 của chính slide ghi đúng).

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Tách mạch thành các tầng nối xâu chuỗi: nối tiếp, song song, đoạn dây, biến áp | Mỗi tầng có ABCD sẵn trong bảng |
| 2 | Nhân ABCD theo đúng thứ tự từ cổng 1 sang cổng 2 | Ma trận không giao hoán |
| 3 | Kiểm $AD-BC=1$; mạng đối xứng thì $A=D$ | Bắt lỗi nhân |
| 4 | Đổi sang S bằng bảng; tính Δ một lần, dùng cho cả 4 phần tử | Ít bấm máy |
| 5 | Mạng nối song song: đổi từng mạng sang Y, cộng lại, rồi đổi sang S | Cùng áp, dòng cộng |
| 6 | Kiểm lại một phần tử bằng mẹo nguồn $Z_0$ – tải $Z_0$ của 03b | Hai cách phải trùng |

## 4. Bài mẫu: Ex3.1 làm lại bằng ABCD

$R_1=R_2=R=8{,}579$ Ω, $R_3=141{,}42$ Ω, $Z_0=50$ Ω (kết quả 03b).

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Tách | nối tiếp R · song song $1/R_3$ · nối tiếp R | Hình b |
| 2 | Nhân | $A=D=1+\frac{R}{R_3}=1{,}0607$; $B=2R+\frac{R^2}{R_3}=17{,}678$ Ω; $C=\frac{1}{R_3}=0{,}007071$ S | Công thức mạng T, $Z_1=Z_2=R$ |
| 3 | Kiểm | $AD-BC=1{,}1251-0{,}1250=1$; $A=D$ | Thuận nghịch, đối xứng |
| 4 | Δ | $1{,}0607+0{,}3536+0{,}3536+1{,}0607=2{,}8284$ | $B/Z_0=CZ_0=0{,}3536$ |
| 5 | S | $S_{21}=S_{12}=\frac{2}{2{,}8284}=0{,}7071$; $S_{11}=S_{22}=\frac{0{,}3536-0{,}3536}{\Delta}=0$ | Khớp 03b |

- Để ý: $S_{11}=0$ đúng khi $B/Z_0=CZ_0$ và $A=D$. Đó là điều kiện phối hợp viết bằng ABCD.
- Cách thứ ba, qua Z: $Z=\begin{bmatrix}R_1+R_3&R_3\\R_3&R_2+R_3\end{bmatrix}=\begin{bmatrix}150&141{,}42\\141{,}42&150\end{bmatrix}$ Ω; $S=(Z-50E)(Z+50E)^{-1}$ cũng ra $S_{11}=0$, $S_{21}=0{,}7071$.

## 5. Câu hỏi hiểu

1. Vì sao ABCD quy ước $I_2$ chảy **ra** khỏi cổng 2?
2. Hai bộ suy hao 3 dB nối xâu chuỗi cho bao nhiêu dB? Khi nào được cộng dB như vậy?
3. Ex3.1 có $A=D$. Điều này nói gì về mạch?
4. Mạng không tổn hao (chỉ L, C, dây) thì A, B, C, D là số thực hay ảo?

<details><summary>Đáp án</summary>

1. Để dòng ra khỏi tầng trước đúng bằng dòng vào tầng sau. Khi đó cột $[V_2, I_2]$ của tầng trước là cột $[V_1, I_1]$ của tầng sau, và chỉ cần nhân.
2. 6 dB. Được cộng dB khi giữa hai tầng không có sóng dội qua lại, tức $S_{22A}S_{11B}=0$ (ở đây cả hai tầng phối hợp).
3. Mạch đối xứng trái–phải: $S_{11}=S_{22}$.
4. A, D thực; B, C thuần ảo. Từng phần tử đã có dạng này: nối tiếp $jX$ cho $B=jX$; song song $jB$ cho $C=jB$; đoạn dây có $\cos\theta$ thực, $jZ_c\sin\theta$ ảo; biến áp có A, D thực, B = C = 0. Nhân hai ma trận dạng $\begin{bmatrix}\text{thực}&\text{ảo}\\\text{ảo}&\text{thực}\end{bmatrix}$ vẫn ra dạng đó, nên cả mạng nối xâu chuỗi cũng vậy.
</details>

## 6. Tự làm

**Bài 1 (đề cũ) HK221 C2(c)** (1đ, `test/HK221.jpg`): hai bộ suy hao 3 dB hình T, $R_0=75$ Ω (03b Bài 6). Tìm S khi (i) nối xâu chuỗi hai bộ; (ii) nối song song hai bộ (hai cổng 1 nối chung, hai cổng 2 nối chung).

**Bài 2** (slide thầy Hiếu tr. PDF 12, Ex 1): tìm ABCD của biến áp lý tưởng 1:N ($V_2=NV_1$, $V_2I_2=V_1I_1$). Với N = 2, $Z_0=50$ Ω: tìm S. Mạng có không tổn hao không?

**Bài 3** (slide thầy Hiếu tr. PDF 14, Ex 2): tìm ABCD của mạng $Z_1$ nối tiếp – Y song song – $Z_2$ nối tiếp. Gợi ý: coi mỗi phần tử là một mạng 2 cửa.

**Bài 4. Biến thể: dây khác $Z_0$** (slide thầy Hiếu tr. PDF 11–13): chứng minh ABCD của đoạn dây (công thức 4.2c). Dùng nó tìm S của dây $Z_c=100$ Ω dài λ/4 đặt trong hệ $Z_0=50$ Ω. So với 03c: vì sao lần này $S_{11}\neq0$?

<details><summary>Đáp số</summary>

- Bài 1: (i) Mỗi bộ phối hợp nên không có dội qua lại: $S=\begin{bmatrix}0&0{,}5\\0{,}5&0\end{bmatrix}$, **−6,02 dB**. (ii) $y=Y\cdot R_0$ của một bộ là $\begin{bmatrix}3&-2{,}828\\-2{,}828&3\end{bmatrix}$; cộng hai bộ: $\begin{bmatrix}6&-5{,}657\\-5{,}657&6\end{bmatrix}$. Đổi sang S: $S_{11}=S_{22}=-\frac{3}{17}=$ **−0,176**, $S_{21}=S_{12}=$ **0,666** (−3,54 dB, RL 15,07 dB). Hai bộ song song không còn phối hợp; mạch tương đương một bộ T có điện trở bằng nửa (6,43 Ω và 106,1 Ω), vốn thiết kế cho 37,5 Ω, đặt trong hệ 75 Ω.
- Bài 2: $\begin{bmatrix}1/N&0\\0&N\end{bmatrix}$. N = 2: $\Delta=0{,}5+2=2{,}5$; $S_{11}=\frac{0{,}5-2}{2{,}5}=$ **−0,6**, $S_{21}=S_{12}=$ **0,8**, $S_{22}=$ **+0,6**. Kiểm: nhìn vào cổng 1 thấy $Z_0/N^2=12{,}5$ Ω, Γ = −0,6. Không tổn hao: $0{,}36+0{,}64=1$ và $(-0{,}6)(0{,}8)+(0{,}8)(0{,}6)=0$.
- Bài 3: $\begin{bmatrix}1&Z_1\\0&1\end{bmatrix}\begin{bmatrix}1&0\\Y&1\end{bmatrix}\begin{bmatrix}1&Z_2\\0&1\end{bmatrix}=\begin{bmatrix}1+Z_1Y&Z_1+Z_2+Z_1Z_2Y\\Y&1+Z_2Y\end{bmatrix}$.
- Bài 4: θ = 90°: $A=D=0$, $B=j100$, $C=j0{,}01$. $\Delta=j2+j0{,}5=j2{,}5$. $S_{11}=S_{22}=\frac{j2-j0{,}5}{j2{,}5}=$ **0,6**; $S_{21}=S_{12}=\frac{2}{j2{,}5}=$ **0,8∠−90°**. Kiểm: dây λ/4 100 Ω biến tải 50 Ω thành $100^2/50=200$ Ω, Γ = 0,6. $S_{11}\ne0$ vì dây khác $Z_0$ dội sóng ở chỗ nối; công thức dịch mặt phẳng của 03c không dùng được.
</details>

## 7. Lỗi hay gặp

- Nhân ABCD sai thứ tự.
- Lấy $I_2$ chảy vào cổng 2 nên sai dấu B, D.
- Chép công thức từ chỗ slide in sai (mục 2).
- Nối song song mà cộng S (phải cộng Y); nối tầng mà nhân S (chỉ đúng khi không có dội qua lại).

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 6.1 | Viết ABCD của phần tử nối tiếp, song song, đoạn dây, biến áp; chứng minh được một cái | [ ] |
| 6.1 | Nhân ABCD cho mạng nối xâu chuỗi rồi đổi sang S | [ ] |
| 6.1 | Đổi Z, Y sang S; cộng Y cho mạng nối song song | [ ] |
| 6.2 | Giải thích vì sao S của hai tầng nối nhau không phải $S_AS_B$ | [ ] |

**Nguồn:** Slide thầy Hiếu Ch3 (`lectures/Chapter 3_The Scattering Matrix.pdf`): tr. PDF 5–8 (tham số mạng), 9–11 (ABCD, 4.2a–c), 12 (Ex 1), 13 (chứng minh 4.2c), 14 (Ex 2), 33 (Z↔S), 38 (ABCD↔S), 41 (nối tầng). Slide chung Ch3: tr. PDF 3–5 (Z, Y, ABCD), 23 (S↔ABCD). Pozar: Z↔S (4.44)–(4.45) tr. PDF 201; ABCD mục 4.4 tr. PDF 208–213 (Bảng 4.1 tr. 210, Bảng 4.2 tr. 212). Đề HK221 (`test/HK221.jpg`). Mọi số tính lại bằng Python: `hinh/src/check_03e.py`.
