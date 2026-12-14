# 04b · Ổn định: khi nào bộ khuếch đại tự dao động

> **Mục tiêu:** hiểu vì sao transistor có thể dao động; kiểm ổn định vô điều kiện bằng K–Δ (Rollett) và μ; đọc được vòng ổn định (mức B); biết hướng xử lý khi không ổn định (mức C). Phải làm bước này trước mọi thiết kế ở 04c.
> **Cần trước:** 04a ($\Gamma_{in}$ phụ thuộc $\Gamma_L$), file 01 (sóng dội qua lại, cấp số nhân).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi |
|---|---|
| Review Q5(a) | Tính K và $\vert\Delta\vert$ ở 4 GHz; ổn định vô điều kiện hay có thể mất ổn định |
| Review Q3(b) | "check stability" trước khi tìm $\Gamma_S$, $\Gamma_L$ cho lợi lớn nhất |
| HK241, HK242, HK221 C3(c) | Đề không hỏi riêng, nhưng phải có K > 1 thì công thức $\Gamma_{MS}$, $\Gamma_{ML}$ của 04c mới dùng được. Ghi một dòng kiểm K là có điểm trình bày |
| HK191 C3(b) | Transistor có K < 1; chọn $\Gamma_L$ theo công thức "lợi lớn nhất" thì rơi vào vùng không ổn định (Bài 6) |
| Thi thử 21/12 | Có thể hỏi vòng ổn định (mức B trong kế hoạch) |

## 1. Hiểu bằng hình

### 1a. Sóng dội qua lại giữa nguồn và cực G

![Sóng dội qua lại: |Γin| < 1 thì tắt dần, |Γin| > 1 thì lớn dần](hinh/kd-1-dao-dong.png)

- Sóng đi vào cực G, dội lại theo $\Gamma_{in}$, về tới nguồn dội tiếp theo $\Gamma_S$, rồi lại vào cực G. Mỗi vòng đi–về, biên độ nhân $\Gamma_S\Gamma_{in}$.
- Tổng các sóng là cấp số nhân $1+\Gamma_S\Gamma_{in}+(\Gamma_S\Gamma_{in})^2+\dots$ Nó chỉ hội tụ khi $\vert\Gamma_S\Gamma_{in}\vert<1$: sóng tắt dần, mạch yên.
- $\vert\Gamma_S\Gamma_{in}\vert>1$: sóng lớn dần mãi, không cần tín hiệu vào. Đó là **dao động** (thầy Hiếu tr. 27).
- Nguồn, tải thật đều thụ động: $\vert\Gamma_S\vert\le1$, $\vert\Gamma_L\vert\le1$. Vậy nếu $\vert\Gamma_{in}\vert<1$ thì không nguồn nào làm ngõ vào dao động được (hình a, cả khi nguồn dội toàn phần).
- $\vert\Gamma_{in}\vert>1$ nghĩa là sóng dội ra lớn hơn sóng tới: cổng trả ra nhiều năng lượng hơn nhận vào, tức $\mathrm{Re}\,Z_{in}<0$ (**điện trở âm**). Khi đó luôn có nguồn thụ động làm mạch dao động, ví dụ nguồn dội toàn phần $\vert\Gamma_S\vert=1$ (hình b).
- Ngõ ra cũng vậy, với $\Gamma_{out}$ và $\Gamma_L$.
- Gốc của chuyện này là $S_{12}$: tín hiệu ra lọt ngược về ngõ vào (hồi tiếp). Vì thế $\Gamma_{in}$ phụ thuộc $\Gamma_L$, và có những tải làm $\vert\Gamma_{in}\vert>1$.

**Hai mức ổn định** (slide chung tr. PDF 22):
- **Ổn định vô điều kiện** (unconditionally stable): $\vert\Gamma_{in}\vert<1$ và $\vert\Gamma_{out}\vert<1$ với **mọi** nguồn, tải thụ động. Thiết kế thoải mái.
- **Có thể mất ổn định** (potentially unstable, ổn định có điều kiện): chỉ ổn định với một số $\Gamma_S$, $\Gamma_L$. Phải tránh vùng xấu.
- Ổn định phụ thuộc tần số. Transistor của Pozar Ex 12.3 ổn định vô điều kiện ở 4 GHz nhưng không ở 3 GHz (Bài 4).

### 1b. Vòng ổn định

![Vòng ổn định: Pozar Ex 12.2 (cắt giấy Smith) và Review Q5 (nằm ngoài)](hinh/kd-1-vong-on-dinh.png)

- **Vòng ổn định tải** (output stability circle, thầy Hiếu gọi là LSC): tập các $\Gamma_L$ làm $\vert\Gamma_{in}\vert=1$ đúng. Là một đường tròn trong mặt phẳng $\Gamma_L$. Một phía của nó có $\vert\Gamma_{in}\vert<1$, phía kia $>1$.
- **Phía nào ổn định?** Thử điểm dễ nhất: $\Gamma_L=0$ (tâm giấy Smith) cho $\Gamma_{in}=S_{11}$. Thường $\vert S_{11}\vert<1$, nên tâm ổn định: **phía chứa tâm là phía ổn định**.
  - Hình (a): tâm nằm ngoài vòng, nên phần giấy Smith **trong** vòng (tô đỏ) là vùng không ổn định.
- **Vòng ổn định nguồn** (SSC): tương tự, tập các $\Gamma_S$ làm $\vert\Gamma_{out}\vert=1$, trong mặt phẳng $\Gamma_S$ (hình b).
- **Ổn định vô điều kiện** khi cả hai vòng không cắt giấy Smith và tâm ổn định: mọi $\Gamma$ thụ động đều ổn định (hình c, Review Q5).
- μ có nghĩa hình học: là khoảng cách từ tâm giấy Smith tới điểm gần nhất của vòng ổn định tải. μ > 1: vòng nằm hẳn ngoài giấy. Review Q5: μ = 1,058 = $\vert C_L\vert-R_L$.

## 2. Công thức

| Đại lượng | Công thức | Ghi chú |
|---|---|---|
| Định thức | $\Delta=S_{11}S_{22}-S_{12}S_{21}$ | thầy Hiếu ký hiệu D. Trừ **số phức**, không trừ mô-đun |
| Hệ số Rollett | $K=\dfrac{1-\vert S_{11}\vert^2-\vert S_{22}\vert^2+\vert\Delta\vert^2}{2\vert S_{12}S_{21}\vert}$ | |
| Phép thử K–Δ | Ổn định vô điều kiện ⇔ $K>1$ **và** $\vert\Delta\vert<1$ | phải có cả hai |
| Phép thử μ | $\mu=\dfrac{1-\vert S_{11}\vert^2}{\vert S_{22}-\Delta S_{11}^*\vert+\vert S_{12}S_{21}\vert}>1$ ⇔ ổn định vô điều kiện | một con số; μ càng lớn càng ổn định, dùng để so hai transistor |
| Vòng ổn định tải (mặt phẳng $\Gamma_L$) | $C_L=\dfrac{\left(S_{22}-\Delta S_{11}^*\right)^*}{\vert S_{22}\vert^2-\vert\Delta\vert^2}$, $\;R_L=\left\vert\dfrac{S_{12}S_{21}}{\vert S_{22}\vert^2-\vert\Delta\vert^2}\right\vert$ | mức B |
| Vòng ổn định nguồn (mặt phẳng $\Gamma_S$) | $C_S=\dfrac{\left(S_{11}-\Delta S_{22}^*\right)^*}{\vert S_{11}\vert^2-\vert\Delta\vert^2}$, $\;R_S=\left\vert\dfrac{S_{12}S_{21}}{\vert S_{11}\vert^2-\vert\Delta\vert^2}\right\vert$ | mức B |
| Vòng không cắt giấy Smith | $\big\vert\,\vert C_L\vert-R_L\big\vert>1$ | kèm $\vert S_{11}\vert<1$ thì mọi $\Gamma_L$ ổn định |
| Đơn hướng ($S_{12}=0$) | $\Gamma_{in}=S_{11}$, $\Gamma_{out}=S_{22}$: ổn định vô điều kiện khi $\vert S_{11}\vert<1$ và $\vert S_{22}\vert<1$ | HK243 C3 |

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Tính $\vert S_{11}\vert^2$, $\vert S_{22}\vert^2$, $\vert S_{12}S_{21}\vert$ | Ba số này dùng ngay trong K |
| 2 | Tính $S_{11}S_{22}$ và $S_{12}S_{21}$ ở dạng cực, đổi sang đại số, trừ: được Δ, rồi $\vert\Delta\vert$, $\vert\Delta\vert^2$ | Phép trừ phải làm ở dạng đại số |
| 3 | Tính K | |
| 4 | $K>1$ và $\vert\Delta\vert<1$: ổn định vô điều kiện, sang 04c. Nếu không: bước 5 | Chỉ khi ổn định vô điều kiện mới có nghiệm phối hợp liên hợp đồng thời |
| 5 | (Mức B) Tính $C_L$, $R_L$, $C_S$, $R_S$; thử tâm để biết phía ổn định; chọn $\Gamma_S$, $\Gamma_L$ trong vùng ổn định, có lề | Tránh tải, nguồn làm cổng kia có điện trở âm |
| 6 | Cuối thiết kế, kiểm lại $\vert\Gamma_{in}\vert<1$ và $\vert\Gamma_{out}\vert<1$ với $\Gamma_S$, $\Gamma_L$ đã chọn | Bắt trường hợp như HK191 |

- Thầy Hiếu tóm các bước này thành sơ đồ khối ở tr. 49: K > 1 và $\vert D\vert<1$ thì xong; nếu không thì vẽ hai vòng, tìm vùng ổn định; không có vùng ổn định thì phải ổn định hóa, đổi phân cực hoặc đổi transistor.
- Các cách xử lý khi không ổn định (thầy Hiếu tr. 42, mức C): hồi tiếp âm để giảm lợi; mạch trung hòa (neutralization) triệt đường hồi tiếp qua $S_{12}$; đổi điểm phân cực; thêm tổn hao điện trở; đổi linh kiện. Cấu hình E chung (S chung) kém ổn định nhất do hiệu ứng Miller; B chung, C chung, cascode ổn định hơn.

## 4. Bài mẫu: Review Question 5 (a) (review tr. 6)

Cùng transistor ở 04a: $S_{11}=0{,}60\angle{-130^\circ}$, $S_{21}=3{,}20\angle45^\circ$, $S_{12}=0{,}08\angle30^\circ$, $S_{22}=0{,}45\angle{-75^\circ}$ ở 4 GHz. Tính hệ số ổn định Rollett K và thông số phụ $\vert\Delta\vert$. Transistor ổn định vô điều kiện hay có thể mất ổn định?

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Bình phương mô-đun | $\vert S_{11}\vert^2=0{,}36$, $\vert S_{22}\vert^2=0{,}2025$, $\vert S_{12}S_{21}\vert=0{,}08\cdot3{,}2=0{,}256$ | |
| 2 | Hai tích | $S_{11}S_{22}=0{,}27\angle155^\circ=-0{,}2447+j0{,}1141$; $\;S_{12}S_{21}=0{,}256\angle75^\circ=0{,}0663+j0{,}2473$ | Nhân dạng cực, rồi đổi đại số để trừ |
| 3 | Δ | $-0{,}3110-j0{,}1332$; $\;\vert\Delta\vert=$ **0,338**, $\vert\Delta\vert^2=0{,}1144$ | |
| 4 | K | $\dfrac{1-0{,}36-0{,}2025+0{,}1144}{2\cdot0{,}256}=\dfrac{0{,}5519}{0{,}512}=$ **1,078** | |
| 5 | Kết luận | K > 1 và $\vert\Delta\vert<1$: **ổn định vô điều kiện** ở 4 GHz. K chỉ nhỉnh hơn 1 một chút: ổn định nhưng sát biên | Cần cả hai điều kiện |
| 6 | Kiểm bằng μ | $\vert S_{22}-\Delta S_{11}^*\vert=0{,}3491$; $\;\mu=\frac{0{,}64}{0{,}3491+0{,}256}=1{,}058>1$ | Hai phép thử phải cùng kết luận |
| 7 | Thêm (mức B): vòng ổn định | Tải: $C_L=3{,}964\angle100{,}7^\circ$, $R_L=2{,}907$; nguồn: $C_S=2{,}082\angle142{,}8^\circ$, $R_S=1{,}043$. $\vert C_L\vert-R_L=1{,}058$, $\vert C_S\vert-R_S=1{,}039$: cả hai vòng nằm ngoài giấy Smith (hình c) | Cùng kết luận với K, μ |

- Nhờ ổn định vô điều kiện, ý (b), (c) của đề (04a) không phải lo: tải $100+j50$ Ω cho $\vert\Gamma_{in}\vert=0{,}51<1$.

## 5. Câu hỏi hiểu

1. Vì sao $\vert\Gamma_{in}\vert>1$ tương đương phần thực $Z_{in}$ âm?
2. Một transistor có K = 1,5 nhưng $\vert\Delta\vert=1{,}2$. Kết luận gì?
3. Transistor có K < 1 ở 3 GHz, K > 1 ở 4 GHz. Bộ khuếch đại thiết kế cho 4 GHz có chắc an toàn không?
4. Vì sao thử tâm giấy Smith để biết phía nào của vòng là ổn định? Nếu $\vert S_{11}\vert>1$ thì sao?
5. K < 1. Có phải mạch chắc chắn dao động không?
6. Thêm một điện trở nối tiếp ở ngõ vào giúp ổn định thế nào? Phải trả giá gì?

<details><summary>Đáp án</summary>

1. $\Gamma=\frac{Z-Z_0}{Z+Z_0}$ với $Z_0$ thực dương: $\vert Z-Z_0\vert>\vert Z+Z_0\vert$ khi và chỉ khi Z gần $-Z_0$ hơn $+Z_0$, tức $\mathrm{Re}\,Z<0$. Về năng lượng: sóng ra mạnh hơn sóng vào, cổng đang phát công suất.
2. Có thể mất ổn định. Phép thử K–Δ cần cả hai điều kiện.
3. Không chắc. Ở 3 GHz mạch phối hợp vẫn tạo ra một $\Gamma_S$, $\Gamma_L$ nào đó; nếu chúng rơi vào vùng không ổn định của 3 GHz thì mạch dao động ở 3 GHz. Phải kiểm cả dải tần transistor còn khuếch đại (thầy Hiếu tr. 38–39 làm vậy với BFG505W).
4. $\Gamma_L=0$ cho ngay $\Gamma_{in}=S_{11}$, khỏi tính. $\vert S_{11}\vert<1$ thì tâm ổn định. Nếu $\vert S_{11}\vert>1$ thì tâm không ổn định, phía **không** chứa tâm mới ổn định (slide chung tr. 26, trường hợp A2).
5. Không. K < 1 chỉ nói có **một số** nguồn, tải gây dao động. Chọn $\Gamma_S$, $\Gamma_L$ trong vùng ổn định (có lề) thì vẫn dùng được, chỉ là không đạt phối hợp liên hợp đồng thời.
6. Điện trở dương cộng vào làm phần thực của trở kháng nhìn vào hết âm: cố ý thêm tổn hao (thầy Hiếu tr. 45–48). Đổi lại mất độ lợi (Pozar: phải chấp nhận lợi nhỏ hơn cực đại). Thêm nữa, tổn hao đặt trước tầng đầu cộng thẳng vào hệ số nhiễu (công thức Friis, 04e), nên ở bộ khuếch đại nhiễu thấp nên tránh đặt điện trở ổn định ở ngõ vào.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK241 C3** (bảng ở 04a Bài 1): kiểm ổn định ở 3 GHz trước khi làm ý (c).

**Bài 2 [Ưu tiên] HK242 C3**: kiểm ổn định ở 5 GHz (hàng đầu của bảng).

**Bài 3** (Review Q3(b), phần đầu): $S_{11}=0{,}460\angle{-142^\circ}$, $S_{21}=3{,}850\angle31{,}5^\circ$, $S_{12}=0{,}108\angle27^\circ$, $S_{22}=0{,}275\angle{-86{,}5^\circ}$. K, $\vert\Delta\vert$, μ?

**Bài 4** (Pozar Ex 12.3 = thầy Hiếu Example 1, tr. PDF 69): GaAs MESFET.

| f | $S_{11}$ | $S_{21}$ | $S_{12}$ | $S_{22}$ |
|---|---|---|---|---|
| 3 GHz | 0,80∠−89° | 2,86∠99° | 0,03∠56° | 0,76∠−41° |
| 4 GHz | 0,72∠−116° | 2,60∠76° | 0,03∠57° | 0,73∠−54° |
| 5 GHz | 0,66∠−142° | 2,39∠54° | 0,03∠62° | 0,72∠−68° |

Tính K, $\vert\Delta\vert$ ở cả ba tần số. Thiết kế ở 4 GHz có cần lo gì không?

**Bài 5** (Pozar Ex 12.2 = slide chung Example 2, tr. PDF 29–30): GaN HEMT ở 1,9 GHz, $S_{11}=0{,}869\angle{-159^\circ}$, $S_{21}=4{,}250\angle61^\circ$, $S_{12}=0{,}031\angle{-9^\circ}$, $S_{22}=0{,}507\angle{-117^\circ}$. Phép thử K–Δ và μ; tâm, bán kính hai vòng ổn định; vùng nào không ổn định?

**Bài 6. Biến thể (HK191 C3(b), `test/HK191.pdf`):** SiGe HBT ở 6 GHz (S ở 04a Bài 8). Đề: thiết kế nhiễu thấp, chọn $\Gamma_S=0{,}65\angle60^\circ$; tìm $\Gamma_L$ cho $G_T$ lớn nhất, tính $G_T$ (dB) và công suất tải (dBW), nguồn 4 V đỉnh, 50 Ω.
- (a) Kiểm ổn định của transistor.
- (b) Làm theo cách thông thường (04c mục 2: $\Gamma_L=\Gamma_{out}^*$), rồi tính $\Gamma_{in}$ với $\Gamma_L$ đó. Có vấn đề gì?

**Bài 7** (thầy Hiếu Example 3.0, tr. PDF 38–39; slide chung Example 3, tr. PDF 31–32): BJT BFG505W.

| f (MHz) | $S_{11}$ | $S_{21}$ | $S_{12}$ | $S_{22}$ |
|---|---|---|---|---|
| 500 | 0,70∠−57° | 10,5∠136° | 0,04∠47° | 0,79∠−33° |
| 750 | 0,56∠−78° | 8,6∠122° | 0,05∠33° | 0,66∠−42° |
| 1000 | 0,46∠−97° | 7,1∠112° | 0,06∠22° | 0,57∠−48° |
| 1250 | 0,38∠−115° | 6,0∠104° | 0,06∠14° | 0,50∠−52° |

(Slide in theo thứ tự cột $S_{11}$, $S_{12}$, $S_{21}$, $S_{22}$; ở đây đổi về thứ tự của file .s2p cho đồng bộ.)

**Bài 8** (Pozar Problem 12.4, tr. PDF 622; slide chung tr. PDF 39 giao làm): SiGe HBT ở 2 GHz, $S_{11}=0{,}880\angle{-115^\circ}$, $S_{12}=0{,}029\angle31^\circ$, $S_{21}=9{,}40\angle110^\circ$, $S_{22}=0{,}328\angle{-67^\circ}$. Xét ổn định; nếu có thể mất ổn định thì tính hai vòng ổn định và chỉ ra vùng không ổn định.

Tần số nào ổn định vô điều kiện?

<details><summary>Đáp số</summary>

- Bài 1: $\vert\Delta\vert=0{,}391$, **K = 1,042**, μ = 1,053: ổn định vô điều kiện (sát biên). Lời giải: [chua-de/HK241-C3.md](chua-de/HK241-C3.md).
- Bài 2: $\vert\Delta\vert=0{,}380$, **K = 1,079**, μ = 1,098: ổn định vô điều kiện. Lời giải: [chua-de/HK242-C3.md](chua-de/HK242-C3.md).
- Bài 3: $\Delta=-0{,}3011-j0{,}2598$, $\vert\Delta\vert=0{,}398$, **K = 1,047**, μ = 1,059: ổn định vô điều kiện.
- Bài 4: 3 GHz: K = 0,772, $\vert\Delta\vert=0{,}592$: **có thể mất ổn định**. 4 GHz: K = 1,195, $\vert\Delta\vert=0{,}488$; 5 GHz: K = 1,537, $\vert\Delta\vert=0{,}418$: ổn định vô điều kiện. Thiết kế ở 4 GHz vẫn phải kiểm $\Gamma_S$, $\Gamma_L$ thực tế ở 3 GHz không rơi vào vùng xấu.
- Bài 5: $\vert\Delta\vert=0{,}336$, **K = 0,383** < 1, μ = 0,678 < 1: có thể mất ổn định. Tải: $C_L=1{,}59\angle132{,}3^\circ$, $R_L=0{,}915$; nguồn: $C_S=1{,}09\angle161{,}9^\circ$, $R_S=0{,}205$. Tâm nằm ngoài cả hai vòng và ổn định ($\vert S_{11}\vert$, $\vert S_{22}\vert<1$), nên phần giấy Smith **bên trong** mỗi vòng là vùng không ổn định (tô đỏ ở hình 1b). Khớp Pozar.
- Bài 6: (a) $\vert\Delta\vert=0{,}453$, **K = 0,238**: có thể mất ổn định. Vòng tải $C_L=1{,}49\angle66{,}1^\circ$, $R_L=0{,}895$. (b) $\Gamma_{out}=0{,}888\angle{-69{,}2^\circ}$ nên $\Gamma_L=\Gamma_{out}^*=0{,}888\angle69{,}2^\circ$. Nhưng với $\Gamma_L$ này, **$\Gamma_{in}=1{,}294\angle{-72{,}0^\circ}$**, $\vert\Gamma_{in}\vert>1$: $\Gamma_L$ nằm trong vòng ổn định tải ($\vert\Gamma_L-C_L\vert=0{,}608<R_L$), cổng vào có điện trở âm ($Z_{in}=-18{,}0-j65{,}7$ Ω).
  - Ở đúng $\Gamma_S$ đã chọn, $\vert\Gamma_S\Gamma_{in}\vert=0{,}84<1$, nên công thức vẫn cho $G_T=21{,}40$ dB, $P_L=5{,}52$ W = 7,42 dBW.
  - Nhưng chỉ cần nguồn lệch tới $\Gamma_S=1/\Gamma_{in}=0{,}773\angle72^\circ$ (vẫn thụ động), hoặc ở tần số lân cận, là dao động. Thiết kế này không an toàn.
  - Cách sửa: chọn $\Gamma_L$ trong vùng ổn định, chấp nhận lợi thấp hơn. Ví dụ giữ góc, giảm mô-đun: $\Gamma_L=0{,}5\angle69{,}2^\circ$ cho $\vert\Gamma_{in}\vert=0{,}924$, $G_T=18{,}50$ dB. Hoặc thêm điện trở ổn định ở ngõ ra.
- Bài 7: tính từ S đã làm tròn: K = 0,409 / 0,633 / 0,797 / **1,022**; $\vert\Delta\vert$ = 0,677 / 0,542 / 0,464 / 0,361. Bảng kết quả ở thầy Hiếu tr. 38 in K = 0,41 / 0,60 / 0,81 / 1,02 và $\vert\Delta\vert$ = 0,69 / 0,56 / 0,45 / 0,37 (lệch vì S trong bảng đã làm tròn). Kết luận giống nhau: **chỉ 1250 MHz** ổn định vô điều kiện. Đừng tính vòng ổn định từ bảng S này: $\vert S_{11}\vert^2-\vert\Delta\vert^2$ gần 0 nên tâm, bán kính rất nhạy với làm tròn (slide in tâm vòng vào ở 1000 MHz tới $206\angle131^\circ$, bán kính 205). Hình các vòng ở thầy Hiếu tr. 39.
- Bài 8: $\Delta=-0{,}0766-j0{,}1615$, $\vert\Delta\vert=0{,}179$; **K = 0,275** < 1, μ = 0,392: có thể mất ổn định. Vòng tải: $C_L=4{,}00\angle95{,}5^\circ$, $R_L=3{,}60$; $\vert C_L\vert-R_L=0{,}392<1$ nên vòng cắt giấy Smith. Tâm giấy nằm ngoài vòng và ổn định ($\vert S_{11}\vert<1$), nên phần giấy **trong** vòng là vùng không ổn định. Vòng nguồn: $C_S=1{,}16\angle118{,}6^\circ$, $R_S=0{,}367$; cũng cắt giấy, phần trong vòng không ổn định. Vòng tải rất to ($R_L=3{,}6$): trên giấy, cung của nó gần như một đường thẳng cắt ngang nửa trên, cách tâm 0,39. Vùng không ổn định là chỏm phía trên, chứa điểm $\Gamma_L=j1$.
</details>

## 7. Lỗi hay gặp

- Chỉ xét K mà quên $\vert\Delta\vert$, hoặc ngược lại.
- Tính $\vert\Delta\vert=\vert S_{11}\vert\vert S_{22}\vert-\vert S_{12}\vert\vert S_{21}\vert$ (trừ mô-đun). Phải trừ hai số phức.
- K < 1 rồi kết luận "chắc chắn dao động". Đúng là "có thể mất ổn định".
- Xác định nhầm phía ổn định của vòng: luôn thử tâm.
- Kiểm ổn định ở đúng một tần số rồi yên tâm cho cả dải.
- Thiết kế xong không kiểm lại $\vert\Gamma_{in}\vert$, $\vert\Gamma_{out}\vert$ với $\Gamma_S$, $\Gamma_L$ đã chọn (bẫy HK191).

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 7.1 | Giải thích vì sao transistor có thể dao động (sóng dội, $\Gamma_S\Gamma_{in}$, điện trở âm) | [ ] |
| 7.1 | Kiểm ổn định vô điều kiện bằng K–Δ và μ | [ ] |
| 7.1 (B) | Tính vòng ổn định, chỉ ra vùng ổn định trên giấy Smith | [ ] |
| 7.1 (C) | Nêu cách làm ổn định bằng điện trở và cái giá phải trả | [ ] |

**Nguồn:** Slide chung Ch4: tr. PDF 22 (định nghĩa ổn định), 23–24 (vòng ổn định), 25–27 (các trường hợp, vùng ổn định), 28 (phép thử K–Δ, μ), 29–30 (Example 2), 31–32 (Example 3). Slide thầy Hiếu Ch4: tr. PDF 27–30 (sóng dội, điều kiện $\vert\Gamma_s\Gamma_1\vert>1$, điện trở âm, yêu cầu $\vert\Gamma_1\vert<1$, $\vert\Gamma_2\vert<1$), 31–37 (tiêu chuẩn, LSC, SSC, vùng ổn định), 38–39 (Example 3.0), 40–42 (hệ số K, điều kiện Rollett; tr. 42 các cách xử lý khi không ổn định), 43–48 (làm ổn định bằng điện trở nối tiếp, song song), 49 (sơ đồ khối kiểm ổn định), 51–53 (Example 3.2: đo S và kiểm ổn định). Pozar: tr. PDF 584–590 (mục 12.2, vòng ổn định tr. 585–586, K–Δ và μ tr. 587–589, ổn định hóa bằng điện trở tr. 587, Ex 12.2 tr. 589–590), tr. PDF 622 (Problem 12.4). Review tr. 6. Mọi số tính lại bằng Python: `hinh/src/check_04b.py`.
