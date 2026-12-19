# 03d · Mạch chia công suất

> **Dùng để:** (1) trả lời ý giải thích: vì sao phối hợp, vì sao cách ly, ứng dụng; (2) tìm thông số (R, trở kháng dây) để mạch có [S] cho trước.
> Đề cho sẵn [S] thì giải như 03c.

## 0. Đề thi hỏi gì?

| Mạch | Đề | Hỏi gì |
|---|---|---|
| Chia điện trở | HK241 C2(a), HK211 C2(a) | Tìm R để có [S] cho trước |
| Wilkinson | Review tr. 8, HK242 C2 | [S] cho sẵn; vì sao P2, P3 cách ly |
| T-junction | Bảng dặn ôn HK261 (chưa ra đề) | Trở kháng dây ra, Γ ngõ ra, [S] |
| Hybrid 90° | HK243 C2 | Vì sao ngõ vào phối hợp, $S_{41}=j\Gamma$ |

## 1. Từng mạch

### 1a. Chia điện trở

Hình: [s-hk241-c2.png](hinh/s-hk241-c2.png) (a).

- $[S]=\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$. Hình Δ: $R=Z_0$. Hình Y: $R=Z_0/3$.
- **Tìm R** (hình Δ): $S_{11}=0$ ⇒ $Z_{in1}=Z_0$. P2, P3 cùng áp nên điện trở giữa chúng không có dòng, bỏ đi: $Z_{in1}=\frac{R+Z_0}{2}=Z_0$ ⇒ $R=Z_0$. Kiểm: $S_{21}=\frac{V_2}{V_1}=\frac{Z_0}{R+Z_0}=\frac12$.
- **Ứng dụng:** chia, ghép công suất (có tổn hao), bộ suy giảm. Mọi cổng phối hợp, nhưng mỗi ngõ ra −6 dB và hai ngõ ra không cách ly ($S_{23}=\frac12$).

### 1b. Wilkinson

![Wilkinson](hinh/s-3-wilkinson.png)

- Cấu tạo: hai dây λ/4 trở kháng $\sqrt2Z_0$ từ P1 tới P2, P3; điện trở $2Z_0$ nối P2–P3.
- $[S]=\frac{-j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}$: chia đều, cùng pha, mọi cổng phối hợp, P2–P3 cách ly.
- **Vì sao không tổn hao khi chia từ P1:** P2, P3 cùng áp, không có dòng qua điện trở.
- **Vì sao P1 phối hợp:** mỗi dây λ/4 biến $Z_0$ thành $\frac{(\sqrt2Z_0)^2}{Z_0}=2Z_0$; hai nhánh song song cho $Z_0$.
- **Vì sao P2, P3 cách ly:** sóng vào P2 gồm nửa cùng pha (chẵn) và nửa ngược pha (lẻ) giữa P2, P3. Phần chẵn ra P1, phần lẻ vào điện trở, không phần nào ra P3.

### 1c. T-junction (không phải Ex3.1)

![Ex3.1 và T-junction](hinh/s-3-chu-T.png)

- Ex3.1 là bộ suy hao 2 cổng gồm 3 điện trở. T-junction là 3 đoạn dây gặp nhau tại một điểm, 3 cổng, không tổn hao.
- Cùng điện áp $V_0$ tại điểm gặp, nên công suất vào dây k là $\frac{V_0^2}{2Z_k}$: $P_{Z_1}:P_{Z_2}=Z_2:Z_1$.
- Ngõ vào phối hợp: $\frac1{Z_1}+\frac1{Z_2}=\frac1{Z_0}$.
- Ngõ ra k thấy hai dây kia song song, khác $Z_k$: không phối hợp, không cách ly.
- $[S]$ (mỗi cổng chuẩn theo trở kháng dây của nó, $Y_k=1/Z_k$, $Y_T=Y_0+Y_1+Y_2$): $S_{ii}=\frac{2Y_i-Y_T}{Y_T}$, $S_{ij}=\frac{2\sqrt{Y_iY_j}}{Y_T}$. Ba dây cùng $Z_0$: $[S]=\frac13\begin{bmatrix}-1&2&2\\2&-1&2\\2&2&-1\end{bmatrix}$.

### 1d. Hybrid 90° (HK243)

- $[S]=-\frac{1}{\sqrt2}\begin{bmatrix}0&j&1&0\\j&0&0&1\\1&0&0&j\\0&1&j&0\end{bmatrix}$: vào cổng 1, ra cổng 2 và 3 (lệch 90°), cổng 4 cách ly.
- Hai tải giống nhau ở cổng 2, 3: hai sóng dội triệt nhau ở cổng 1 (ngõ vào luôn phối hợp) và cộng nhau ở cổng 4 ($S_{41}=j\Gamma$). Lời giải: [chua-de/HK243-C2.md](chua-de/HK243-C2.md).

## 2. Bài mẫu: T-junction chia 1 : 2 (Pozar Ex 7.1, tr. PDF 346)

T-junction không tổn hao, dây vào 50 Ω. Tìm trở kháng hai dây ra để công suất ra theo tỉ số 1 : 2 và Γ nhìn vào từng ngõ ra.

1. $P_{Z_1}:P_{Z_2}=1:2$ ⇒ $Z_1=2Z_2$.
2. $\frac1{2Z_2}+\frac1{Z_2}=\frac1{50}$ ⇒ $Z_2=$ **75 Ω**, $Z_1=$ **150 Ω**.
3. Ngõ ra 150 Ω thấy 50 ∥ 75 = 30 Ω: $\Gamma=\frac{30-150}{30+150}=$ **−0,667**.
4. Ngõ ra 75 Ω thấy 50 ∥ 150 = 37,5 Ω: $\Gamma=\frac{37{,}5-75}{37{,}5+75}=$ **−0,333**.

## 3. Câu hỏi hiểu

1. Bỏ điện trở của Wilkinson thì hỏng ở đâu?
2. T-junction không có điện trở. Vì sao vẫn không phối hợp được cả 3 cổng?

<details><summary>Đáp án</summary>

1. P2, P3 không còn phối hợp và không cách ly ($\vert S_{22}\vert=\vert S_{23}\vert=0{,}5$).
2. Mạng 3 cửa không tổn hao, thuận nghịch thì không phối hợp được cả 3 cổng (Pozar tr. PDF 338).
</details>

## 4. Tự làm

**Bài 1 [Ưu tiên] HK241 C2(a)**: ba điện trở R nối giữa từng cặp cổng, $R_0=50$ Ω. Tìm R để $[S]=\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$.

**Bài 2 [Ưu tiên] T-junction**: ba dây 50 Ω gặp nhau, cả 3 cổng chuẩn 50 Ω. Tìm [S]. Sóng 9 mW tới P1, P2 và P3 gắn 50 Ω: công suất về P1, ra P2, ra P3?

**Bài 3. Biến thể**: mạch Bài 2, nối dây 50 Ω dài λ/4 vào P2 và P3. Tìm [S'] (dùng 03c).

<details><summary>Đáp số</summary>

- Bài 1: **R = R0 = 50 Ω**. Lời giải: [chua-de/HK241-C2.md](chua-de/HK241-C2.md).
- Bài 2: $[S]=\frac13\begin{bmatrix}-1&2&2\\2&-1&2\\2&2&-1\end{bmatrix}$. Về P1 **1 mW**, P2 và P3 mỗi cổng **4 mW**.
- Bài 3: $[S']=\frac13\begin{bmatrix}-1&-2j&-2j\\-2j&1&-2\\-2j&-2&1\end{bmatrix}$.
</details>

## 5. Lỗi hay gặp

- Wilkinson: dây $\sqrt2Z_0$, điện trở $2Z_0$ (đừng nhầm $Z_0/\sqrt2$ của hybrid).
- Hình Δ dùng $R=Z_0$, hình Y dùng $R=Z_0/3$.
- T-junction: dây trở kháng **thấp** lấy nhiều công suất hơn.

## 6. Tự kiểm

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 6.1 | Tìm R của mạch chia điện trở cho [S] cho trước | [ ] |
| 6.2 | Giải thích Wilkinson: không tổn hao khi chia, P1 phối hợp, P2–P3 cách ly | [ ] |
| 6.1 | T-junction: tìm trở kháng dây ra, Γ ngõ ra, [S] | [ ] |

**Nguồn:** Pozar chương 7: định lý 3 cửa tr. PDF 338; T-junction tr. 344–346; chia điện trở tr. 346–347; Wilkinson tr. 348–352; hybrid tr. 363–366. Review tr. 8. Đề HK241 tr. 1, HK243 (`test/HK243_2.jpg`); đáp án HK211 (`test/HK211_Ans.pdf`). Bảng dặn ôn lớp khác (18/12). Số kiểm bằng `hinh/src/check_03d.py`.
