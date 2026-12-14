# 03d · Mạch chia công suất: điện trở, Wilkinson, hybrid 90°

> **Mục tiêu:** hiểu bên trong ba mạch hay ra thi; tính thông số (R, trở kháng dây) để có S cho trước; giải thích phối hợp, cách ly, tổn hao bằng hình sóng. Làm được biến thể dùng dây λ/2 với hai nguồn (HK242 C1).
> **Cần trước:** 03b (tính S từ mạch), 03c (tải, đi theo từng lượt sóng); file 01 (dây λ/4: $Z_{in}=Z_1^2/Z_L$; dây λ/2: $Z_{in}=Z_L$).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| HK241 C2(a) (1đ) | Mạng điện trở hình Δ: tìm R để $[S]=\frac12$(0 trên chéo, 1 ngoài chéo) |
| HK242 C1 (3đ), HK221 C1 | Hai cáp λ/2 với hai nguồn ngược pha: $Z_{in}$, điện áp, công suất, ứng dụng |
| HK242 C2, review Wilkinson | S của Wilkinson cho sẵn; vì sao P2, P3 cách ly |
| HK243 C2 | Hybrid 90° làm bộ suy hao: vì sao $S_{11}=0$, $S_{41}=j\Gamma$ |

## 1. Hiểu bằng hình

### 1a. Không có mạch 3 cửa hoàn hảo

- **Định lý** (Pozar tr. PDF 338): mạng 3 cửa không thể **cùng lúc** không tổn hao, thuận nghịch và phối hợp ở cả 3 cổng. Phải bỏ một điều:
  - bỏ "không tổn hao": mạch chia điện trở, Wilkinson (có điện trở);
  - bỏ "phối hợp mọi cổng": chia chữ T không tổn hao (ngõ ra không phối hợp);
  - bỏ "thuận nghịch": circulator (dùng ferrite).
- Mạng 4 cửa thì làm được cả ba điều: hybrid 90°.

### 1b. Mạch chia điện trở

![Mạch chia hình Y: điện áp và công suất](hinh/s-3-chia-dien-tro.png)

- Hình Y: ba điện trở $R=Z_0/3$ nối từ một điểm chung tới ba cổng. Nhìn vào một cổng: $R+\frac{R+Z_0}{2}=Z_0$, nên mọi cổng phối hợp.
- Hình Δ (HK241): ba điện trở nối giữa từng cặp cổng. Đổi Y sang Δ: $R_\Delta=3R_Y=Z_0$.
- Giá phải trả: mỗi ngõ ra −6 dB, một nửa công suất thành nhiệt, và hai ngõ ra **không cách ly** ($S_{23}=\frac12$). Bù lại: rộng băng, rẻ.

### 1c. Wilkinson

![Wilkinson: cấu tạo, chế độ chẵn, chế độ lẻ](hinh/s-3-wilkinson.png)

- Cấu tạo (hình a): hai nhánh dây λ/4 trở kháng $\sqrt2Z_0$ (70,7 Ω khi $Z_0=50$ Ω) đi từ P1 tới P2 và P3; điện trở $R=2Z_0$ nối giữa P2 và P3.
- **Vào ở P1:** mạch đối xứng nên P2, P3 có cùng điện áp. Hai đầu R bằng áp nên không có dòng qua R: **không mất gì**. Mỗi nhánh λ/4 biến tải $Z_0$ ở P2 thành $(\sqrt2Z_0)^2/Z_0=2Z_0$; hai nhánh song song cho $Z_0$: P1 phối hợp.
- **Sóng vào ở P2, P3** (hoặc sóng dội về từ hai tải): tách thành hai phần.
  - **Chẵn** (hình b): P2, P3 cùng pha. Trục đối xứng hở mạch, R không có dòng. Dây λ/4 biến $2Z_0$ (nửa của $Z_0$ ở P1) thành $Z_0$: phối hợp. Phần chẵn đi trọn ra P1.
  - **Lẻ** (hình c): P2, P3 ngược pha. Trục đối xứng là đất ảo; P1 nằm trên trục nên ngắn mạch. Dây λ/4 ngắn mạch nhìn từ P2 là hở mạch, nên P2 chỉ thấy $R/2=Z_0$: phối hợp. Phần lẻ nóng hết ở R.
- Sóng vào riêng P2 = ½ chẵn + ½ lẻ. Vậy một nửa ra P1, một nửa nóng ở R, P3 **không nhận gì**: $S_{32}=0$ (cách ly), $S_{22}=0$.
- Tổng quát: sóng về từ hai tải là $a_2$, $a_3$. Phần chẵn $\frac{a_2+a_3}{2}$ ra P1; phần lẻ $\frac{a_2-a_3}{2}$ vào R. Đó là lý do công suất trên R là $\frac14\vert a_2-a_3\vert^2$ ở bài mẫu 03c.

### 1d. Hybrid 90° (branch-line)

![Hybrid 90° kiểu branch-line và ma trận S](hinh/s-3-hybrid.png)

- Bốn dây λ/4 tạo hình vuông. Hai nhánh nối tiếp (1–2 và 4–3) trở kháng $Z_0/\sqrt2$ = 35,4 Ω; hai nhánh song song (1–4 và 2–3) trở kháng $Z_0$.
- Vào ở cổng 1: ra cổng 2 với pha −90°, ra cổng 3 với pha −180°, mỗi cổng nửa công suất. Cổng 4 không nhận gì (cách ly).
- Không tổn hao, thuận nghịch, phối hợp mọi cổng. Cặp cách ly: 1–4 và 2–3.
- Ứng dụng ở HK243: gắn hai tải giống nhau vào cổng 2 và 3. Hai sóng dội về gặp nhau ở cổng 4 **cùng pha** (cộng lại) và ở cổng 1 **ngược pha** (triệt nhau). Ngõ vào luôn phối hợp, còn ngõ ra nhận $j\Gamma$: đổi $Z_L$ là đổi được mức suy hao.
- Pozar chứng minh S của hybrid bằng chẵn/lẻ (tr. PDF 363–366). Đề chỉ cho sẵn S; cần nhớ ma trận và ý nghĩa, không cần chứng minh.

### 1e. Dây λ/2 (cho HK242 C1)

- Dây λ/2 không tổn hao có ABCD $=-I$ (03e): $Z_{in}=Z_L$ (trở kháng lặp lại), và điện áp đầu kia **đổi dấu**: $V_{\text{cuối}}=-V_{\text{đầu}}$.
- Cáp nối từ nút A tới nút B dài λ/2 ép $V_B=-V_A$. Dòng chảy vào cáp ở A bằng dòng chảy vào cáp ở B.

## 2. Công thức

| Mạch | Thông số | [S] | Ghi chú |
|---|---|---|---|
| Chia điện trở hình Y | $R=Z_0/3$ mỗi nhánh | $\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$ | mỗi ngõ −6 dB; mất 50 % |
| Chia điện trở hình Δ | $R=Z_0$ mỗi cạnh | như trên | $R_\Delta=3R_Y$ |
| Wilkinson chia đều | 2 dây λ/4, $\sqrt2Z_0$; $R=2Z_0$ | $\frac{-j}{\sqrt2}\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}$ | ra cùng pha; P2–P3 cách ly; $P_R=\frac14\vert a_2-a_3\vert^2$ |
| Hybrid 90° | nối tiếp $Z_0/\sqrt2$, song song $Z_0$, đều λ/4 | $-\frac{1}{\sqrt2}\begin{bmatrix}0&j&1&0\\j&0&0&1\\1&0&0&j\\0&1&j&0\end{bmatrix}$ | ra lệch 90°; 1–4 và 2–3 cách ly |
| Dây λ/4, trở kháng $Z_1$ | $Z_{in}=Z_1^2/Z_L$ | | biến áp λ/4 (file 02d) |
| Dây λ/2 | $Z_{in}=Z_L$; $V_{\text{cuối}}=-V_{\text{đầu}}$ | | ABCD $=-I$ |

Wilkinson và hybrid chỉ đúng ở tần số làm cho các dây dài đúng λ/4. Mạch chia điện trở không có dây nên dùng được ở mọi tần số.

## 3. Các bước giải (chép lên tờ A4)

**Tìm thông số để mạch có S cho trước** (HK241 C2(a), Ex3.1)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Đọc S: $S_{ii}=0$ cho điều kiện phối hợp; $\vert S_{ij}\vert$ cho điều kiện truyền | Dịch yêu cầu ra phương trình |
| 2 | Dùng đối xứng để các R bằng nhau; nhánh nối hai cổng cùng áp thì không có dòng | Bớt ẩn |
| 3 | Viết $Z_{in}$ nhìn vào một cổng (các cổng khác gắn $Z_0$), cho bằng $Z_0$ | $S_{ii}=0$ |
| 4 | Kiểm truyền: nguồn $V_s$ nội trở $Z_0$, tính $V_j$; $S_{ji}=2V_j/V_s$ | Định nghĩa |
| 5 | Kiểm công suất: tổng cột ≤ 1; phần thiếu nằm ở điện trở | Bắt lỗi |

**Mạch có dây λ/2 và nhiều nguồn** (HK242 C1)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Dây λ/2 có tải ở cuối: thay bằng $Z_{in}=Z_L$ | Dây λ/2 lặp lại trở kháng |
| 2 | Dây λ/2 nối hai nút: ghi ràng buộc $V_B=-V_A$, dòng vào ở A bằng dòng vào ở B | ABCD $=-I$ |
| 3 | Viết KCL ở các nút, giải ra điện áp nút | Phần còn lại là mạch thường |
| 4 | Công suất mỗi nguồn cấp vào nút: $\frac12\mathrm{Re}(VI^*)$; tải: $\frac{\vert V\vert^2}{2R}$ | Biên độ đỉnh |
| 5 | Kiểm: tổng công suất vào bằng công suất ra | Dây không tổn hao |

## 4. Bài mẫu: mạch chia điện trở hình Y (Pozar mục 7.2, tr. PDF 346–347)

Ba điện trở R nối từ một điểm chung tới 3 cổng, $Z_0=50$ Ω. Tìm R để cả 3 cổng phối hợp và tìm S. Với nguồn $V_s=2$ V (đỉnh), nội trở 50 Ω ở P1, tải 50 Ω ở P2, P3: tính điện áp và công suất.

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Đối xứng | 3 điện trở bằng nhau | Ba cổng như nhau |
| 2 | Nhìn vào P1 (P2, P3 gắn 50 Ω) | $Z_{in}=R+\frac{R+Z_0}{2}$ | Hai nhánh $R+Z_0$ song song, rồi nối tiếp R |
| 3 | Cho $Z_{in}=Z_0$ | $\frac{3R}{2}=\frac{Z_0}{2}$ ⇒ $R=\frac{Z_0}{3}=$ **16,67 Ω** | $S_{11}=0$ |
| 4 | Nguồn 2 V | $V_1=1$ V; $I_1=20$ mA; điểm giữa $1-16{,}67\cdot0{,}02=0{,}667$ V; $V_2=V_3=0{,}5$ V | P1 phối hợp nên $V_1=V_s/2$; mỗi nhánh ra 10 mA qua 50 Ω |
| 5 | S | $S_{21}=\frac{2V_2}{V_s}=0{,}5$; đối xứng nên $[S]=\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$ | Bước 4 của 03b |
| 6 | Công suất | Tới 10 mW; P2 = P3 = $\frac{0{,}5^2}{2\cdot50}=2{,}5$ mW; ba điện trở 5 mW | Tổng 10 mW |
| 7 | Nhận xét | Tổng cột $\frac12$: mất 50 %. $S_{23}=\frac12$: không cách ly | So với Wilkinson |

## 5. Câu hỏi hiểu

1. Vì sao Wilkinson không mất công suất khi chia từ P1, dù có điện trở?
2. Bỏ điện trở của Wilkinson thì mạch còn tốt ở điểm nào, hỏng ở điểm nào?
3. Mạch chia điện trở hơn Wilkinson ở điểm nào?
4. Hybrid 90° không tổn hao, thuận nghịch, phối hợp mọi cổng. Có trái với định lý ở mục 1a không?
5. Trong HK243, vì sao ngõ vào hybrid luôn phối hợp dù $Z_L$ bất kỳ?

<details><summary>Đáp án</summary>

1. Từ P1, hai ngõ ra cùng áp, nên không có dòng qua R. R chỉ làm việc khi P2, P3 khác nhau (sóng lẻ).
2. Vẫn chia đều, phối hợp ở P1. Nhưng P2, P3 không phối hợp ($S_{22}=S_{33}=0{,}5$) và không cách ly ($\vert S_{23}\vert=0{,}5$). Mạch khi đó không tổn hao, đúng như định lý cho phép.
3. Không có dây λ/4 nên rộng băng, nhỏ. Nhưng mất 6 dB mỗi ngõ và không cách ly.
4. Không. Định lý chỉ nói về mạng 3 cửa.
5. Hai sóng dội về cổng 1 đi hai đường lệch pha 180°, cường độ bằng nhau (hai tải giống nhau), nên triệt nhau.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK241 C2(a)** (1đ, `test/HK241.pdf` tr. 1, hình (a) của [s-hk241-c2.png](hinh/s-hk241-c2.png)): ba điện trở R nối giữa từng cặp cổng P1, P2, P3; $R_0=50$ Ω ở cả 3 cổng. Tìm R theo $R_0$ để $[S]=\frac12\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}$.

**Bài 2 [Ưu tiên] HK242 C1, biến thể cáp λ/2** (3đ, `test/HK242_1.jpg`): hai cáp đồng trục không tổn hao $l_1=l_2=\lambda/2$, trở kháng đặc tính $R_o$, vỏ nối đất. Nguồn V1 qua $2R_o$ tới Input1. Từ Input1: cáp $l_2$ đi tới Output có tải $R_o$; cáp $l_1$ uốn chữ U đi tới Input2. Nguồn V2 qua $2R_o$ tới Input2.
- (a) (1đ) $Z_{in1}$, $\Gamma_{in1}$ nhìn vào đầu cáp $l_2$.
- (b) (1,5đ) $V_1=5\angle180^\circ$ V, $V_2=5\angle0^\circ$ V: điện áp ở Input1, Input2, Output. So sánh công suất nguồn cấp vào Input1, Input2 với công suất ra tải Output.
- (c) (0,5đ) Nêu một ứng dụng.
- *Đề không cho số của $R_o$: ghi kết quả theo $R_o$.*

![HK242 C1: hai cáp λ/2, hai nguồn](hinh/s-3-cap-lambda2.png)

**Bài 3 (đề cũ) HK221 C1** (`test/HK221.jpg`): cùng mạch, $V_1=1\angle0^\circ$ V, $V_2=1\angle180^\circ$ V. Điện áp ở Input1, Input2, Output; công suất hai ngõ vào và ngõ ra.

**Bài 4. Biến thể:** mạch Bài 2 nhưng hai nguồn **cùng pha**, $V_1=V_2=5\angle0^\circ$ V. Output nhận gì? Rút ra mạch này "lấy" gì từ hai nguồn?

**Bài 5** (Wilkinson): sóng 10 mW vào P2; P1 và P3 gắn tải phối hợp. Công suất ra P1, ra P3, vào R?

<details><summary>Đáp số</summary>

- Bài 1: P2, P3 gắn 50 Ω thì cùng áp (đối xứng), nên cạnh R giữa P2 và P3 không có dòng. Nhìn vào P1: $(R+R_0)\parallel(R+R_0)=\frac{R+R_0}{2}=R_0$ ⇒ **$R=R_0=50$ Ω**. Kiểm: $V_2=V_1\frac{R_0}{R+R_0}=\frac{V_1}{2}$ ⇒ $S_{21}=\frac12$. Thử R = 25 Ω: $S_{11}=-0{,}143$; R = 100 Ω: $S_{11}=0{,}2$. Lời giải: [chua-de/HK241-C2.md](chua-de/HK241-C2.md).
- Bài 2 (lời giải đủ: [chua-de/HK242-C1.md](chua-de/HK242-C1.md)):
  - (a) Cáp $l_2$ dài λ/2, cuối là $R_o$: $Z_{in1}=R_o$, $\Gamma_{in1}=0$.
  - (b) KCL cho $U_1=\frac{V_1-V_2}{4}=$ **2,5∠180° V** (Input1); Input2 **2,5∠0° V**; Output **2,5∠0° V**. Mỗi ngõ vào nhận $\frac{25}{16R_o}$ W, Output nhận $\frac{25}{8R_o}$ W: bằng tổng hai ngõ vào. Với $R_o=50$ Ω: 31,25 mW, 31,25 mW và 62,5 mW. Mỗi nguồn thấy đúng $2R_o$ ở nút của nó, nên cấp công suất cực đại.
  - (c) Gộp hai tín hiệu ngược pha thành một, không mất gì: bộ cộng công suất 180° cho hai tầng khuếch đại đẩy–kéo (push-pull), balun.
- Bài 3: Input1 **0,5∠0° V**, Input2 **0,5∠180° V**, Output **0,5∠180° V**. Mỗi ngõ vào $\frac{1}{16R_o}$ W (1,25 mW khi $R_o=50$ Ω); Output 2,5 mW.
- Bài 4: $U_1=\frac{V_1-V_2}{4}=0$: mọi nút bằng 0, Output không nhận gì; mỗi nguồn chỉ đốt công suất trên nội trở của nó. Mạch chỉ lấy **hiệu** hai nguồn.
- Bài 5: P1 nhận **5 mW**, P3 nhận **0**, R nhận **5 mW**.
</details>

## 7. Lỗi hay gặp

- Nghĩ điện trở Wilkinson luôn đốt một nửa công suất. Nó chỉ đốt phần lẻ; tín hiệu từ P1 đi qua không mất gì.
- Nhớ nhầm Wilkinson: nhánh là $\sqrt2Z_0$ và $R=2Z_0$. ($Z_0/\sqrt2$ là nhánh nối tiếp của hybrid.)
- Mạch chia hình Δ mà dùng $R=Z_0/3$ (đó là hình Y).
- Hybrid: nhầm cổng cách ly với cổng ra; nhầm pha của hai ngõ ra.
- Dây λ/2: quên điện áp đổi dấu ở đầu kia.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 6.1 | Tính R của mạch chia điện trở hình Y, hình Δ cho S cho trước | [ ] |
| 6.2 | Giải thích Wilkinson bằng chế độ chẵn, lẻ: phối hợp, cách ly, công suất vào R | [ ] |
| 6.2 | Đọc S của hybrid 90°: cổng ra, pha, cổng cách ly | [ ] |
| 6.2 | Nêu định lý mạng 3 cửa và hệ quả | [ ] |
| 6.3 | Giải mạch có dây λ/2 và hai nguồn; tính công suất từng cổng | [ ] |

**Nguồn:** Pozar chương 7: định lý 3 cửa tr. PDF 338; chia chữ T không tổn hao tr. 344; chia điện trở tr. 346–347; Wilkinson tr. 348–352 (chẵn/lẻ tr. 348–350, Ex 7.2 tr. 351); hybrid 90° tr. 363–366. Slide chung và slide thầy Hiếu Ch3 không có phần Wilkinson, hybrid. Review tr. 8. Đề HK241 tr. 1, HK242 (`test/HK242_1.jpg`), HK221 (`test/HK221.jpg`), HK243 (`test/HK243_2.jpg`). Mọi số tính lại bằng Python: `hinh/src/check_03d.py`.
