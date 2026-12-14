# 04c · Độ lợi lớn nhất: phối hợp liên hợp đồng thời

> **Mục tiêu:** tìm $\Gamma_S$, $\Gamma_L$ cho $G_T$ lớn nhất ($\Gamma_{MS}$, $\Gamma_{ML}$) và tính $G_{T,max}$; biết khi nào được dùng xấp xỉ đơn hướng ($S_{11}^*$, $S_{22}^*$); xử lý khi một phía đã bị cố định ($\Gamma_L=\Gamma_{out}^*$).
> **Cần trước:** 04a ($\Gamma_{in}$, $\Gamma_{out}$, $G_T=G_SG_0G_L$, $G_A$), 04b (K > 1). Bài này cho ra **đích** $\Gamma_S$, $\Gamma_L$; cách vẽ mạch phối hợp để đạt đích nằm ở 04d.

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi | Điểm |
|---|---|---|
| HK241 C3(c), HK242 C3(c) | $\Gamma_{MS}$, $\Gamma_{ML}$, rồi thiết kế 2 mạch phối hợp (dây + stub hở) | 2đ (cả ý) |
| Review Q3(b) | $\Gamma_S$, $\Gamma_L$ cho $G_T$ lớn nhất ("kiểm ổn định, rồi dùng SCM hoặc xấp xỉ đơn hướng cho phù hợp") | |
| HK211 C3(b) | $\Gamma_L$, $\Gamma_S$ cho độ lợi công suất tối đa ở 5,5 GHz | 1đ |
| HK243 C3(c) | $G_{T,max}$ của transistor có $S_{12}=0$ | |
| HK231 C3(a) | $\Gamma_S$ bị cố định $=0{,}25\angle{-120^\circ}$: $G_T$ lớn nhất có thể và công suất trên tải | |
| HK2 2020-21 C3(b), (c) | $\Gamma_S$ cố định (nhiễu thấp): tìm $Z_L$; rồi xấp xỉ đơn hướng: $Z_S$, $Z_L$ | |
| HK191 C3(b) | $\Gamma_S$ cố định: tìm $\Gamma_L$. Có bẫy ổn định (04b Bài 6) | |

## 1. Hiểu bằng hình

### 1a. Phối hợp liên hợp ở cả hai cổng

- Nhớ từ chương 01–02: nguồn có trở kháng trong $Z_S$ trao công suất lớn nhất khi tải bằng $Z_S^*$. Khi đó tải nhận đúng công suất khả dụng.
- Áp vào bộ khuếch đại:
  - **Cổng vào.** "Nguồn" là máy phát cùng mạng phối hợp vào; nhìn từ cực G thấy $\Gamma_S$. "Tải" là transistor, có $\Gamma_{in}$. Muốn transistor nhận hết $P_{AVS}$: $\Gamma_S=\Gamma_{in}^*$.
  - **Cổng ra.** "Nguồn" là transistor, có $\Gamma_{out}$. "Tải" là mạng phối hợp ra cùng tải 50 Ω; nhìn từ cực D thấy $\Gamma_L$. Muốn tải lấy hết công suất transistor có thể cho: $\Gamma_L=\Gamma_{out}^*$.
- **Vướng:** $\Gamma_{in}=S_{11}+\frac{S_{12}S_{21}\Gamma_L}{1-S_{22}\Gamma_L}$ phụ thuộc $\Gamma_L$, còn $\Gamma_{out}$ phụ thuộc $\Gamma_S$. Sửa mạng ra thì cổng vào thấy khác, và ngược lại. Vì thế phải giải **cùng lúc** hai phương trình. Đó là **phối hợp liên hợp đồng thời** (simultaneous conjugate match, SCM). Nghiệm có công thức đóng: $\Gamma_{MS}$, $\Gamma_{ML}$ (mục 2).
- Khi đạt SCM:
  - Cả hai cổng không còn mất mát do lệch: $G_T=G_A=G_P=G_{T,max}$.
  - Nhìn từ hai đầu 50 Ω, cả bộ khuếch đại (transistor cùng hai mạng phối hợp không tổn hao) đúng bằng 50 Ω: không dội về máy phát (Pozar tr. 591).
  - Giá phải trả: dải tần hẹp. $\vert\Gamma_{MS}\vert$, $\vert\Gamma_{ML}\vert$ thường lớn (0,7–0,9), mạng phối hợp phải biến đổi mạnh nên chỉ đúng quanh một tần số (Pozar tr. 591).
- SCM chỉ có nghiệm khi transistor **ổn định vô điều kiện** (K > 1). Lý do ở mục 2 (biểu thức dưới căn). Thầy Hiếu tr. 68 nhấn mạnh điều này.

### 1b. Đọc hình: ΓMS không trùng S11*

![Review Q3: vị trí ΓMS, ΓML so với S11*, S22* và Γopt](hinh/kd-2-scm.png)

- Hình (a), mặt phẳng $\Gamma_S$: chấm cam là $\Gamma_{MS}$, ô xám là $S_{11}^*$ (đáp án nếu bỏ qua $S_{12}$), hình thoi xanh là $\Gamma_{opt}$ (nhiễu nhỏ nhất, 04e), chấm đen ở tâm là nguồn 50 Ω nối thẳng.
  - $\Gamma_{MS}$ gần $S_{11}^*$ nhưng không trùng: $S_{12}=0{,}108$ kéo lệch. Dùng $S_{11}^*$, $S_{22}^*$ thì $G_T=13{,}25$ dB thay vì 14,19 dB.
  - $\Gamma_{MS}$ xa $\Gamma_{opt}$: lợi lớn nhất và nhiễu nhỏ nhất không cùng một điểm. Chọn $\Gamma_{MS}$ thì NF = 1,19 dB thay vì 0,58 dB (04e).
- Hình (b), mặt phẳng $\Gamma_L$: $\Gamma_{ML}=0{,}681\angle120{,}4^\circ$ nằm xa $S_{22}^*=0{,}275\angle86{,}5^\circ$ hơn nhiều.
  - Lý do: $\vert S_{22}\vert$ nhỏ, còn phần $\frac{S_{12}S_{21}\Gamma_S}{1-S_{11}\Gamma_S}$ trong $\Gamma_{out}$ lớn vì $\vert\Gamma_{MS}\vert=0{,}76$. Cổng ra "thấy" rất rõ mạng phối hợp ở cổng vào.

### 1c. Ba tình huống trong đề

| Tình huống | Chọn | $G_T$ đạt được |
|---|---|---|
| Được chọn cả hai phía (HK241, HK242, HK211, Review Q3) | $\Gamma_S=\Gamma_{MS}$, $\Gamma_L=\Gamma_{ML}$ | $G_{T,max}$ |
| Transistor đơn hướng $S_{12}=0$ (HK243), hoặc đề bảo bỏ qua $S_{12}$ (HK2 2020-21 c) | $\Gamma_S=S_{11}^*$, $\Gamma_L=S_{22}^*$ | $G_{TU,max}$; đúng tuyệt đối khi $S_{12}=0$ |
| Một phía bị cố định, ví dụ $\Gamma_S$ chọn cho nhiễu thấp (HK231, HK2 2020-21 b, HK191 b) | $\Gamma_L=\Gamma_{out}^*(\Gamma_S)$ | $G_A(\Gamma_S)$: lớn nhất **với $\Gamma_S$ đó** |

- Tình huống 3: $\Gamma_S$ đã cố định thì công suất khả dụng ở ngõ ra transistor đã cố định ($P_{AVN}$, 04a). Tải lấy hết phần đó khi $\Gamma_L=\Gamma_{out}^*$. Vậy $G_T=G_A(\Gamma_S)$.
- Ngược lại, $\Gamma_L$ cố định thì chọn $\Gamma_S=\Gamma_{in}^*(\Gamma_L)$, được $G_T=G_P(\Gamma_L)$.

### 1d. Khi không cần lợi lớn nhất (mức C)

- Muốn lợi phẳng trên dải rộng hơn, hoặc đúng một giá trị (ví dụ 11 dB), người ta cố ý phối hợp lệch.
- Dùng **vòng độ lợi không đổi** (constant gain circle): tập các $\Gamma_S$ cho cùng một $G_S$ là một đường tròn trên giấy Smith; tương tự cho $G_L$. Chọn điểm trên vòng gần tâm nhất để mạng phối hợp đơn giản.
- Pozar Ex 12.4 (= slide chung Example 5): đặt 11 dB thay vì lớn nhất, dải ±1 dB rộng khoảng 25 %, nhưng ngõ vào dội nhiều hơn (return loss chỉ khoảng 5 dB).
- Chưa thấy trong đề thi; chỉ cần nói được ý này.

## 2. Công thức

| Đại lượng | Công thức | Ghi chú |
|---|---|---|
| Điều kiện SCM | $\Gamma_S=\Gamma_{in}^*(\Gamma_L)$ **và** $\Gamma_L=\Gamma_{out}^*(\Gamma_S)$ | hai phương trình, hai ẩn |
| Hệ số phụ (Pozar, slide chung) | $B_1=1+\vert S_{11}\vert^2-\vert S_{22}\vert^2-\vert\Delta\vert^2$, $\;C_1=S_{11}-\Delta S_{22}^*$ | $B_1$ thực, $C_1$ phức |
| | $B_2=1+\vert S_{22}\vert^2-\vert S_{11}\vert^2-\vert\Delta\vert^2$, $\;C_2=S_{22}-\Delta S_{11}^*$ | |
| Nghiệm | $\Gamma_{MS}=\dfrac{B_1-\sqrt{B_1^2-4\vert C_1\vert^2}}{2C_1}$, $\;\Gamma_{ML}=\dfrac{B_2-\sqrt{B_2^2-4\vert C_2\vert^2}}{2C_2}$ | lấy dấu trừ (khi $B>0$, đúng với mọi đề đã gặp); dấu cộng cho $\vert\Gamma\vert>1$ |
| Tính nhanh | $\vert\Gamma_{MS}\vert=\dfrac{B_1-\sqrt{B_1^2-4\vert C_1\vert^2}}{2\vert C_1\vert}$, $\;\angle\Gamma_{MS}=-\angle C_1$ | tử số thực, nên góc chỉ đến từ $C_1$ ở mẫu |
| Biểu thức dưới căn | $B_1^2-4\vert C_1\vert^2=B_2^2-4\vert C_2\vert^2=4\vert S_{12}S_{21}\vert^2(K^2-1)$ | K < 1 thì âm: không có nghiệm $\vert\Gamma\vert<1$. Hai vế bằng nhau: dùng để kiểm |
| Ký hiệu thầy Hiếu (tr. 65) | $\Gamma_{Sm}$, $\Gamma_{Lm}$; **$A_1$ thay cho $B_1$, $B_1$ thay cho $C_1$**, D thay cho Δ | cùng công thức, chỉ đổi chữ |
| Lợi từng phần khi SCM | $G_S=\dfrac{1}{1-\vert\Gamma_{MS}\vert^2}$, $\;G_0=\vert S_{21}\vert^2$, $\;G_L=\dfrac{1-\vert\Gamma_{ML}\vert^2}{\vert1-S_{22}\Gamma_{ML}\vert^2}$ | $G_S$ gọn vì $\Gamma_S\Gamma_{in}=\vert\Gamma_{MS}\vert^2$ |
| Lợi lớn nhất | $G_{T,max}=\dfrac{\vert S_{21}\vert}{\vert S_{12}\vert}\left(K-\sqrt{K^2-1}\right)$ | phải bằng $G_SG_0G_L$ |
| Lợi ổn định lớn nhất | $G_{MSG}=\dfrac{\vert S_{21}\vert}{\vert S_{12}\vert}$ | trần của $G_{T,max}$ (khi K → 1). Thầy Hiếu ký hiệu $G_{MS}$ |
| Đơn hướng ($S_{12}=0$) | $\Gamma_S=S_{11}^*$, $\Gamma_L=S_{22}^*$; $\;G_{TU,max}=\dfrac{1}{1-\vert S_{11}\vert^2}\,\vert S_{21}\vert^2\,\dfrac{1}{1-\vert S_{22}\vert^2}$ | |
| Sai số của xấp xỉ đơn hướng | $U=\dfrac{\vert S_{12}\vert\vert S_{21}\vert\vert S_{11}\vert\vert S_{22}\vert}{\left(1-\vert S_{11}\vert^2\right)\left(1-\vert S_{22}\vert^2\right)}$; $\;\dfrac{1}{(1+U)^2}<\dfrac{G_T}{G_{TU}}<\dfrac{1}{(1-U)^2}$ | U nhỏ (sai số vài phần mười dB) thì được bỏ qua $S_{12}$ |
| $\Gamma_S$ cố định | $\Gamma_L=\Gamma_{out}^*$; $\;G_T=G_A=\dfrac{1-\vert\Gamma_S\vert^2}{\vert1-S_{11}\Gamma_S\vert^2}\,\vert S_{21}\vert^2\,\dfrac{1}{1-\vert\Gamma_{out}\vert^2}$ | |
| Đổi Γ sang trở kháng | $Z=Z_0\dfrac{1+\Gamma}{1-\Gamma}$ | $Z_S$, $Z_L$ là trở kháng transistor phải **thấy**, không phải nguồn, tải thật |

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Kiểm K > 1, $\vert\Delta\vert<1$ (04b) | SCM chỉ có nghiệm khi ổn định vô điều kiện. Ghi một dòng này là có điểm |
| 2 | Tính $\Delta S_{22}^*$, rồi $C_1=S_{11}-\Delta S_{22}^*$ ở dạng đại số, đổi sang cực | Phép trừ làm ở dạng đại số; góc của $C_1$ cho góc của $\Gamma_{MS}$ |
| 3 | Tính $B_1$, rồi $\sqrt{B_1^2-4\vert C_1\vert^2}$ | |
| 4 | $\vert\Gamma_{MS}\vert$ và $\angle\Gamma_{MS}=-\angle C_1$ | Dấu trừ để $\vert\Gamma\vert<1$ |
| 5 | Lặp lại cho $\Gamma_{ML}$ với $B_2$, $C_2$ (căn số giống bước 3) | Hoặc tính $\Gamma_{ML}=\Gamma_{out}^*(\Gamma_{MS})$ |
| 6 | Kiểm: $\Gamma_{in}(\Gamma_{ML})$ phải bằng $\Gamma_{MS}^*$ | Bắt lỗi dấu, lỗi góc |
| 7 | $G_S$, $G_0$, $G_L$ (dB), cộng lại; so với công thức K | Hai cách phải trùng |
| 8 | Đổi $\Gamma_{MS}$, $\Gamma_{ML}$ ra $Z_S$, $Z_L$ | Để vẽ mạch phối hợp (04d) và để giải thích bằng lời |

## 4. Bài mẫu: Review Question 3 (b) (review tr. 7)

Transistor MOSFET ở 3,0 GHz: $S_{11}=0{,}460\angle{-142^\circ}$, $S_{21}=3{,}850\angle31{,}5^\circ$, $S_{12}=0{,}108\angle27^\circ$, $S_{22}=0{,}275\angle{-86{,}5^\circ}$. Tìm $\Gamma_S$, $\Gamma_L$ cho độ lợi chuyển đổi lớn nhất (kiểm ổn định, rồi dùng SCM hoặc xấp xỉ đơn hướng cho phù hợp).

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Ổn định (04b Bài 3) | $\Delta=-0{,}3011-j0{,}2598$ $=0{,}3977\angle{-139{,}21^\circ}$; K = 1,047; $\vert\Delta\vert<1$: ổn định vô điều kiện | Được dùng SCM |
| 2 | Dạng đại số | $S_{11}=-0{,}3625-j0{,}2832$; $\;S_{22}=0{,}0168-j0{,}2745$ | Để trừ |
| 3 | $\Delta S_{22}^*$ | $0{,}3977\angle{-139{,}21^\circ}\cdot0{,}275\angle86{,}5^\circ=0{,}1094\angle{-52{,}71^\circ}=0{,}0663-j0{,}0870$ | Nhân dạng cực |
| 4 | $C_1$ | $(-0{,}3625-0{,}0663)+j(-0{,}2832+0{,}0870)=-0{,}4287-j0{,}1962=$ **$0{,}4715\angle{-155{,}41^\circ}$** | |
| 5 | $B_1$ | $1+0{,}2116-0{,}0756-0{,}1581=0{,}9778$ | |
| 6 | Căn | $B_1^2-4\vert C_1\vert^2=0{,}9561-0{,}8892=0{,}0669$; căn $=0{,}2587$ | Kiểm: $4\cdot0{,}4158^2(1{,}0473^2-1)=0{,}0669$ |
| 7 | $\Gamma_{MS}$ | $\frac{0{,}9778-0{,}2587}{2\cdot0{,}4715}=0{,}7626$; góc $+155{,}41^\circ$: **$\Gamma_{MS}=0{,}7626\angle155{,}41^\circ$** | Góc là $-\angle C_1$ |
| 8 | $\Delta S_{11}^*$, $C_2$ | $\Delta S_{11}^*=0{,}1827+j0{,}0089$; $\;C_2=S_{22}-\Delta S_{11}^*=-0{,}1659-j0{,}2834=0{,}3284\angle{-120{,}35^\circ}$ | |
| 9 | $B_2$, $\Gamma_{ML}$ | $B_2=1+0{,}0756-0{,}2116-0{,}1581=0{,}7059$; $\;\frac{0{,}7059-0{,}2587}{2\cdot0{,}3284}=0{,}6809$: **$\Gamma_{ML}=0{,}6809\angle120{,}35^\circ$** | Cùng căn số với bước 6 |
| 10 | Kiểm | $\Gamma_{in}(\Gamma_{ML})=0{,}7626\angle{-155{,}41^\circ}=\Gamma_{MS}^*$; $\;\Gamma_{out}(\Gamma_{MS})=\Gamma_{ML}^*$ | |
| 11 | Trở kháng | $Z_S=7{,}05+j10{,}69$ Ω; $\;Z_L=12{,}46+j27{,}31$ Ω | Transistor có $Z_{in}=7{,}05-j10{,}69$ Ω (điện trở nhỏ, tính dung như cực G thật); $Z_{out}=12{,}46-j27{,}31$ Ω |
| 12 | Lợi từng phần | $G_S=\frac{1}{1-0{,}5816}=2{,}390$ (3,78 dB); $G_0=3{,}85^2=14{,}82$ (11,71 dB); $G_L=\frac{0{,}5364}{0{,}7241}=0{,}741$ (−1,30 dB) | $\vert1-S_{22}\Gamma_{ML}\vert^2=0{,}7241$ |
| 13 | $G_{T,max}$ | $3{,}78+11{,}71-1{,}30=$ **14,19 dB** (26,24). Công thức K: $\frac{3{,}85}{0{,}108}(1{,}0473-0{,}3111)=35{,}65\cdot0{,}7362=26{,}24$ | |
| 14 | So sánh | Nối thẳng 50 Ω: 11,71 dB, nên phối hợp thêm 2,48 dB. Trần $G_{MSG}=35{,}65$ = 15,52 dB | |
| 15 | Có dùng đơn hướng được không? | $U=0{,}072$: sai số tới −0,61…+0,65 dB. Dùng $S_{11}^*$, $S_{22}^*$ thì $G_{TU}$ tính ra 13,08 dB, thật là 13,25 dB, vẫn thua SCM 0,94 dB | $S_{12}$ không đủ nhỏ, nên chọn SCM |

- **Đáp số:** $\Gamma_S=\Gamma_{MS}=0{,}763\angle155{,}4^\circ$, $\Gamma_L=\Gamma_{ML}=0{,}681\angle120{,}4^\circ$, $G_{T,max}=14{,}19$ dB.
- Vì sao $G_L<1$ (âm dB) mà vẫn là lợi lớn nhất? Cách tách $G_T$ thành ba thừa số chỉ là cách ghi sổ. $G_S$ tính theo $\Gamma_{in}$, vốn đã "hưởng" phần lợi do phối hợp ngõ ra; còn $G_L$ tính theo $S_{22}$ chứ không theo $\Gamma_{out}$. Chỉ tích ba thừa số mới có nghĩa vật lý.

## 5. Câu hỏi hiểu

1. Vì sao không thể chọn $\Gamma_S=S_{11}^*$, $\Gamma_L=S_{22}^*$ rồi coi là xong?
2. Vì sao SCM cần K > 1?
3. Khi đạt SCM, vì sao $G_T=G_A=G_P$?
4. Đã có $\Gamma_{MS}$. Có cách nào tìm $\Gamma_{ML}$ mà không dùng $B_2$, $C_2$?
5. HK231 bắt $\Gamma_S=0{,}25\angle{-120^\circ}$. Vì sao khi đó chọn $\Gamma_L=\Gamma_{out}^*$ là tốt nhất? Có đạt $G_{T,max}$ của transistor không?
6. Transistor đơn hướng ($S_{12}=0$). Vì sao $\Gamma_S=S_{11}^*$ là đúng tuyệt đối, không phải xấp xỉ?
7. $Z_S=7{,}05+j10{,}69$ Ω. Đây có phải trở kháng của máy phát không?

<details><summary>Đáp án</summary>

1. Vì $S_{12}\ne0$: gắn $\Gamma_L=S_{22}^*\ne0$ thì $\Gamma_{in}$ không còn bằng $S_{11}$. Cổng vào hết khớp. Chỉ đúng khi $S_{12}$ rất nhỏ (U nhỏ).
2. Dưới căn là $4\vert S_{12}S_{21}\vert^2(K^2-1)$. K < 1 thì âm: không có $\Gamma_{MS}$ nào với $\vert\Gamma_{MS}\vert<1$ (thầy Hiếu tr. 68: nghiệm rơi ra ngoài giấy Smith). Về vật lý: transistor có thể mất ổn định thì "phối hợp liên hợp" sẽ đẩy nó vào vùng dao động.
3. $G_T=G_P\cdot$(hệ số lệch ở ngõ vào) $=G_A\cdot$(hệ số lệch ở ngõ ra). SCM làm cả hai hệ số lệch bằng 1.
4. Có: $\Gamma_{ML}=\Gamma_{out}^*(\Gamma_{MS})$, với $\Gamma_{out}=S_{22}+\frac{S_{12}S_{21}\Gamma_{MS}}{1-S_{11}\Gamma_{MS}}$. Nên làm cả hai cách nếu còn giờ: hai kết quả trùng là chắc đúng.
5. $\Gamma_S$ cố định thì công suất khả dụng ở ngõ ra transistor đã cố định; tải lấy hết phần đó khi $\Gamma_L=\Gamma_{out}^*$. Được $G_T=G_A(\Gamma_S)$, lớn nhất với $\Gamma_S$ đó. Không đạt $G_{T,max}$ vì $\Gamma_S\ne\Gamma_{MS}$ (HK231: 10,48 dB so với 16,71 dB).
6. $S_{12}=0$ thì $\Gamma_{in}=S_{11}$ với mọi $\Gamma_L$, và $\Gamma_{out}=S_{22}$ với mọi $\Gamma_S$. Hai cổng tách rời, điều kiện SCM trở thành $\Gamma_S=S_{11}^*$, $\Gamma_L=S_{22}^*$.
7. Không. Máy phát vẫn 50 Ω. $Z_S$ là trở kháng cực G phải **nhìn thấy** khi nhìn qua mạng phối hợp về phía máy phát. Mạng phối hợp (04d) biến 50 Ω thành $7{,}05+j10{,}69$ Ω.
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước. Phần vẽ mạch phối hợp của các đề này ở 04d.

**Bài 1 [Ưu tiên] HK241 C3(c)** (bảng ở 04a Bài 1, hàng 3 GHz): tìm $\Gamma_{MS}$, $\Gamma_{ML}$, $Z_S$, $Z_L$ và $G_{T,max}$.

**Bài 2 [Ưu tiên] HK242 C3(c)** (hàng 5 GHz): như Bài 1.

**Bài 3 [Ưu tiên] HK231 C3(a)** (`test/HK231.pdf` tr. 1–2): MOSFET ở 2,4 GHz, $S_{11}=0{,}72\angle{-116^\circ}$, $S_{12}=0{,}03\angle57^\circ$, $S_{21}=2{,}6\angle76^\circ$, $S_{22}=0{,}73\angle{-54^\circ}$. Nguồn nội trở 25 Ω, biên độ áp hở mạch 100 mV; tải $25+j25$ Ω. Theo yêu cầu thiết kế, $\Gamma_S$ phải là $0{,}25\angle{-120^\circ}$. Tìm $G_T$ lớn nhất có thể và công suất trên tải.

**Bài 4 [Ưu tiên] HK243 C3(c)** (`test/HK243_2.jpg`; S đã tính ở 04a Bài 4): $S_{11}=0{,}707\angle{-135^\circ}$, $S_{21}=9{,}617\angle99{,}7^\circ$, $S_{12}=0$, $S_{22}=0{,}274\angle24{,}9^\circ$. Nguồn 50 Ω, áp hở mạch 1 V. Tìm $G_{T,max}$, $Z_S$, $Z_L$ cần có và công suất ra tải lớn nhất.

**Bài 5** (HK211 C3(b), có đáp án chính thức `test/HK211_Ans.pdf`): ở 5,5 GHz $S_{11}=0{,}424\angle{-154{,}2^\circ}$, $S_{21}=3{,}910\angle28{,}2^\circ$, $S_{12}=0{,}112\angle25{,}2^\circ$, $S_{22}=0{,}239\angle{-91{,}6^\circ}$. Tìm $\Gamma_S$, $\Gamma_L$ cho độ lợi công suất tối đa.

**Bài 6** (Pozar Ex 12.3 = thầy Hiếu Example 1, tr. PDF 69–71 = slide chung Example 4, tr. PDF 35–36): GaAs FET ở 4 GHz, $S_{11}=0{,}72\angle{-116^\circ}$, $S_{21}=2{,}60\angle76^\circ$, $S_{12}=0{,}03\angle57^\circ$, $S_{22}=0{,}73\angle{-54^\circ}$. Tìm $\Gamma_{MS}$, $\Gamma_{ML}$, $G_S$, $G_0$, $G_L$, $G_{T,max}$; so với slide.

**Bài 7** (`test/HK2 - 2020-2021.pdf` C3(b), (c)): GaN ở 10 GHz, $S_{11}=0{,}6\angle150^\circ$, $S_{12}=0{,}05\angle50^\circ$, $S_{21}=4{,}5\angle60^\circ$, $S_{22}=0{,}4\angle60^\circ$. (b) $\Gamma_S=0{,}5\angle{-120^\circ}$ (cho nhiễu nhỏ nhất): tìm $Z_L$ cho $G_T$ lớn nhất, và $G_T$. (c) Xấp xỉ đơn hướng: tìm $Z_S$, $Z_L$ cho $G_T$ lớn nhất.

**Bài 8. Biến thể (dữ liệu Review Q5):** transistor của 04a Bài mẫu 4a ($S_{11}=0{,}60\angle{-130^\circ}$, $S_{21}=3{,}20\angle45^\circ$, $S_{12}=0{,}08\angle30^\circ$, $S_{22}=0{,}45\angle{-75^\circ}$, K = 1,078). Thay vì tải $100+j50$ Ω, hãy chọn $\Gamma_S$, $\Gamma_L$ cho $G_T$ lớn nhất. Lợi tăng bao nhiêu so với 04a (10,25 dB)?

<details><summary>Đáp số</summary>

- Bài 1: K = 1,042. $C_1=0{,}4615\angle{-175{,}91^\circ}$, $B_1=0{,}9587$, căn $=0{,}2591$. **$\Gamma_{MS}=0{,}7579\angle175{,}91^\circ$** ($Z_S=6{,}89+j1{,}75$ Ω); $C_2=0{,}3445\angle{-121{,}79^\circ}$, $B_2=0{,}7360$: **$\Gamma_{ML}=0{,}6923\angle121{,}79^\circ$** ($Z_L=11{,}79+j26{,}64$ Ω). $G_S=3{,}71$ dB, $G_0=11{,}45$ dB, $G_L=-1{,}44$ dB: **$G_{T,max}=13{,}72$ dB**. Lời giải: [chua-de/HK241-C3.md](chua-de/HK241-C3.md).
- Bài 2: K = 1,079. **$\Gamma_{MS}=0{,}7087\angle152{,}95^\circ$** ($Z_S=9{,}00+j11{,}66$ Ω); **$\Gamma_{ML}=0{,}6139\angle120{,}83^\circ$** ($Z_L=15{,}53+j26{,}28$ Ω). $3{,}03+12{,}04-0{,}81$: **$G_{T,max}=14{,}26$ dB**. Lời giải: [chua-de/HK242-C3.md](chua-de/HK242-C3.md).
- Bài 3: $\Gamma_{out}=S_{22}+\frac{S_{12}S_{21}\Gamma_S}{1-S_{11}\Gamma_S}=0{,}7348\angle{-52{,}68^\circ}$, nên **$\Gamma_L=0{,}7348\angle52{,}68^\circ$** (cực D phải thấy $35{,}44+j90{,}05$ Ω). $G_T=G_A=\frac{6{,}76\cdot0{,}9375}{1{,}2337\cdot0{,}4600}=11{,}17$ = **10,48 dB**. $P_{AVS}=\frac{0{,}1^2}{8\cdot25}=50$ µW (−13,01 dBm), **$P_L=558$ µW = −2,53 dBm**. Để so: nối thẳng không phối hợp chỉ được 8,45 dB; SCM được 16,71 dB. Lời giải: [chua-de/HK231-C3.md](chua-de/HK231-C3.md).
- Bài 4: đơn hướng thật, nên đúng tuyệt đối: $G_{S,max}=\frac{1}{1-0{,}5}=2$ (3,01 dB), $G_0=92{,}49$ (19,66 dB), $G_{L,max}=\frac{1}{1-0{,}0751}=1{,}081$ (0,34 dB): **$G_{T,max}=200$ = 23,01 dB**. $\Gamma_S=S_{11}^*$ cho **$Z_S=10+j20$ Ω** (đúng bằng liên hợp của $r_i$ nối tiếp $C_i$: $10-j20$ Ω); $\Gamma_L=S_{22}^*$ cho **$Z_L=80-j20$ Ω** (liên hợp của $r_o$ nối tiếp $L_o$). $P_{L,max}=200\cdot2{,}5$ mW = **500 mW** (26,99 dBm). Lời giải: [chua-de/HK243-C3.md](chua-de/HK243-C3.md).
- Bài 5: K = 1,053. **$\Gamma_{MS}=0{,}7351\angle165{,}66^\circ$**, **$\Gamma_{ML}=0{,}6545\angle121{,}09^\circ$**, $G_{T,max}=14{,}03$ dB. Trùng đáp án chính thức ($0{,}7351\angle165{,}6558^\circ$; $0{,}6545\angle121{,}0881^\circ$). HK221 dùng gần đúng bảng này ở 4 GHz ($\vert S_{11}\vert=0{,}425$): $\Gamma_{MS}=0{,}7378\angle165{,}63^\circ$, $\Gamma_{ML}=0{,}6573\angle121{,}15^\circ$, 14,04 dB.
- Bài 6: K = 1,195. $B_1=0{,}7478$, $C_1=0{,}3704\angle{-123{,}41^\circ}$. **$\Gamma_{MS}=0{,}872\angle123{,}4^\circ$**, **$\Gamma_{ML}=0{,}876\angle61{,}0^\circ$**. $G_S=4{,}17$ (6,20 dB), $G_0=6{,}76$ (8,30 dB), $G_L=1{,}66$ (2,21 dB): **16,71 dB**. Khớp slide (6,2 + 8,3 + 2,22 = 16,7 dB). Ở đây $G_L>1$: $\Gamma_{ML}$ khá gần $S_{22}^*=0{,}73\angle54^\circ$, và $\vert S_{22}\vert$ lớn nên phối hợp ngõ ra lợi thật.
- Bài 7: (b) $\Gamma_{out}(\Gamma_S)=0{,}4943\angle45{,}11^\circ$, nên $\Gamma_L=0{,}4943\angle{-45{,}11^\circ}$, **$Z_L=69{,}13-j64{,}07$ Ω**; $G_T=G_A=35{,}24$ = **15,47 dB**. (c) **$Z_S=13{,}34-j12{,}50$ Ω** ($\Gamma_S=0{,}6\angle{-150^\circ}$), **$Z_L=55{,}26-j45{,}58$ Ω** ($\Gamma_L=0{,}4\angle{-60^\circ}$); $G_{TU,max}=1{,}94+13{,}06+0{,}76=$ **15,76 dB**. (Tính đủ với $S_{12}$: 15,57 dB; SCM thật: 16,01 dB.)
- Bài 8: $B_1=1{,}0431$, $C_1=0{,}5113\angle{-142{,}82^\circ}$: **$\Gamma_{MS}=0{,}8185\angle142{,}82^\circ$** ($Z_S=5{,}55+j16{,}63$ Ω); **$\Gamma_{ML}=0{,}7475\angle100{,}67^\circ$** ($Z_L=12{,}02+j40{,}02$ Ω). $G_S=4{,}82$ dB, $G_0=10{,}10$ dB, $G_L=-0{,}60$ dB: **$G_{T,max}=14{,}32$ dB** (công thức K: $40\cdot0{,}6754=27{,}02$). Tăng 4,07 dB so với 04a. Dùng $S_{11}^*$, $S_{22}^*$ chỉ được 13,15 dB ($U=0{,}135$, khá lớn).
</details>

## 7. Lỗi hay gặp

- Lấy dấu cộng trước căn: được $\vert\Gamma\vert>1$.
- Quên dấu trừ ở góc: $\angle\Gamma_{MS}=-\angle C_1$.
- Lẫn ký hiệu: thầy Hiếu $A_1$, $B_1$ ứng với Pozar $B_1$, $C_1$. Viết rõ công thức đang dùng.
- Tính $C_1$ bằng cách trừ mô-đun. Phải trừ số phức.
- Bỏ bước kiểm K. Nếu K < 1 thì công thức cho kết quả vô nghĩa.
- Dùng $S_{11}^*$, $S_{22}^*$ khi $S_{12}$ không nhỏ mà không nói đó là xấp xỉ.
- $\Gamma_S$ đã bị cố định mà vẫn chọn $\Gamma_L=S_{22}^*$ hoặc $\Gamma_{ML}$. Phải là $\Gamma_{out}^*$ tính với $\Gamma_S$ đó.
- Tưởng $Z_S$, $Z_L$ là nguồn, tải thật. Chúng là đích mạng phối hợp phải tạo ra.
- Trộn hai cách tách $G_T$: tính $G_S$ theo $\Gamma_{in}$ thì $G_L$ phải tính theo $S_{22}$ (hoặc $G_S$ theo $S_{11}$ và $G_L$ theo $\Gamma_{out}$), không trộn.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 7.3 | Giải thích vì sao phải phối hợp đồng thời, và vì sao cần K > 1 | [ ] |
| 7.3 | Tính $\Gamma_{MS}$, $\Gamma_{ML}$ và tự kiểm bằng $\Gamma_{in}(\Gamma_{ML})=\Gamma_{MS}^*$ | [ ] |
| 7.3 | Tính $G_{T,max}$ bằng hai cách ($G_SG_0G_L$ và công thức K), so với $G_{MSG}$ | [ ] |
| 7.3 | Biết khi nào dùng $S_{11}^*$, $S_{22}^*$ (đơn hướng), ước sai số bằng U | [ ] |
| 7.3 | $\Gamma_S$ cố định: chọn $\Gamma_L=\Gamma_{out}^*$, tính $G_T=G_A$ và công suất tải | [ ] |
| 7.3 (C) | Nói được vì sao có lúc cố ý không lấy lợi lớn nhất (vòng độ lợi không đổi) | [ ] |

**Nguồn:** Slide chung Ch4: tr. PDF 33–34 (thiết kế lợi cực đại, $B_1$, $C_1$, $B_2$, $C_2$), 35–36 (Example 4 = Pozar 12.3: $\Gamma_{MS}$, $\Gamma_{ML}$, các lợi thành phần), 40–46 (vòng độ lợi không đổi, Example 5). Slide thầy Hiếu Ch4: tr. PDF 22 (đơn hướng, $G_T=G_sG_oG_L$), 61–68 (SCM: tr. 65 công thức $\Gamma_{Sm}$, $\Gamma_{Lm}$; tr. 67 $G_{T(max)}$; tr. 68 tóm tắt, $G_{MS}$, điều kiện K ≥ 1), 69–71 (Example 1). Pozar: tr. PDF 591–592 (mục 12.3, phối hợp liên hợp, (12.40)–(12.42)), 593–594 (Ex 12.3), 595–599 (vòng độ lợi không đổi; U tr. 596; Ex 12.4 tr. 597–599). Review tr. 7. Đề: HK241 tr. 2, `test/HK242_3.jpg`, `test/HK231.pdf` tr. 1–2, `test/HK243_2.jpg`, `test/HK211.pdf` và `test/HK211_Ans.pdf`, `test/HK2 - 2020-2021.pdf`. Mọi số tính lại bằng Python: `hinh/src/check_04c.py`.
