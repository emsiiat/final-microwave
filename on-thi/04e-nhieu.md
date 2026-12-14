# 04e · Nhiễu: hệ số nhiễu, Γopt, vòng nhiễu, Friis

> **Mục tiêu:** đọc bảng nhiễu trong file .s2p; tính hệ số nhiễu NF với một $\Gamma_S$ bất kỳ (nhất là $\Gamma_{MS}$) và so với $NF_{min}$; nói được điều kiện đạt nhiễu nhỏ nhất; hiểu đánh đổi lợi – nhiễu, vòng nhiễu (mức B), công thức Friis cho nhiều tầng. Mức C: quy trình MMIC, RFIC; nén độ lợi và méo xuyên điều chế.
> **Cần trước:** 04a (bảng .s2p), 04c ($\Gamma_{MS}$; $\Gamma_S$ cố định thì $\Gamma_L=\Gamma_{out}^*$).

## 0. Đề thi hỏi gì?

| Đề | Ý hỏi | Điểm |
|---|---|---|
| HK241 C3(d), HK242 C3(d) | NF thấp nhất có thể đạt và điều kiện để đạt (3 GHz; 5 GHz) | 0,5đ |
| Review Q3(d), HK221 C3(d), HK211 C3(d) | NF khi đã phối hợp cho lợi lớn nhất; so với NF thấp nhất | 0,5đ |
| HK2 2020-21 C3(b), HK191 C3(b) | Đề cho sẵn $\Gamma_S$ "chọn cho nhiễu nhỏ nhất"; phần còn lại là thiết kế ngõ ra (04c) | |

## 1. Hiểu bằng hình

### 1a. Hệ số nhiễu và ba con số trong bảng

- Mỗi tầng khuếch đại cộng thêm nhiễu của chính nó. **Hệ số nhiễu** (noise factor) $F=\dfrac{(S/N)_{vào}}{(S/N)_{ra}}\ge1$ cho biết tỉ số tín hiệu trên nhiễu bị xấu đi bao nhiêu lần. **NF** (noise figure) $=10\log F$ (dB). Tầng lý tưởng: F = 1, NF = 0 dB.
- Nhiễu của transistor tùy vào trở kháng nguồn mà nó nhìn thấy, tức $\Gamma_S$ (thầy Hiếu tr. 13: "NF is affected by the source impedance"). Không tùy vào $\Gamma_L$: mạch ra không tổn hao nhân tín hiệu và nhiễu ra như nhau.
- Bảng nhiễu của file .s2p cho đúng ba thông số (04a):
  - $\Gamma_{opt}$: giá trị $\Gamma_S$ cho nhiễu nhỏ nhất.
  - $F_{min}$ (ghi theo dB): nhiễu nhỏ nhất đó.
  - $R_n/50=r_n$: điện trở nhiễu chuẩn hóa. $r_n$ lớn thì F tăng nhanh khi $\Gamma_S$ lệch khỏi $\Gamma_{opt}$.
- $\Gamma_{opt}$ thường khác $\Gamma_{MS}$. Nên **không thể vừa lợi lớn nhất vừa nhiễu nhỏ nhất**, phải chọn hoặc dung hòa (Pozar tr. 600).

### 1b. Vòng nhiễu và đánh đổi

![Review Q3: vòng nhiễu trong mặt phẳng ΓS, vị trí ΓMS, Γopt, S11*](hinh/kd-4-nhieu.png)

- Tập các $\Gamma_S$ cho cùng một NF là một **vòng tròn** (vòng nhiễu). NF càng lớn thì vòng càng to. Tâm các vòng nằm trên đoạn thẳng từ tâm giấy tới $\Gamma_{opt}$; NF tăng thì tâm lùi dần về phía tâm giấy.
- Review Q3 (hình): $\Gamma_{opt}=0{,}38\angle122^\circ$ (NF = 0,58 dB). $\Gamma_{MS}$ nằm ngoài vòng 1,0 dB, trên vòng 1,19 dB.
- Nguồn 50 Ω nối thẳng ($\Gamma_S=0$) nằm trong vòng 0,8 dB: NF = 0,74 dB, ít nhiễu hơn cả khi phối hợp cho lợi lớn nhất. Nhưng lợi chỉ 11,71 dB.
- **Đánh đổi:** đi từ $\Gamma_{MS}$ về $\Gamma_{opt}$ theo đường chấm trên hình, mỗi lần chọn $\Gamma_L=\Gamma_{out}^*$ (ngõ ra luôn phối hợp, 04c):

| Vị trí | $\Gamma_S$ | NF (dB) | $G_T$ (dB) |
|---|---|---|---|
| $\Gamma_{MS}$ | 0,763∠155,4° | 1,188 | 14,190 |
| 1/4 đường | 0,653∠150,8° | 0,840 | 14,066 |
| giữa đường | 0,550∠144,4° | 0,677 | 13,796 |
| 3/4 đường | 0,456∠135,3° | 0,601 | 13,441 |
| $\Gamma_{opt}$ | 0,380∠122,0° | 0,580 | 13,018 |

- Đọc bảng: đi nửa đường, NF giảm 0,51 dB mà lợi chỉ mất 0,39 dB. Gần $\Gamma_{opt}$ thì NF gần như không giảm thêm nhưng lợi vẫn mất. Người thiết kế thường chọn một điểm ở giữa.
- Cái giá khác khi chọn $\Gamma_S=\Gamma_{opt}$: ngõ vào không còn phối hợp liên hợp. Review Q3: $\Gamma_{in}=0{,}582\angle{-149{,}6^\circ}\ne\Gamma_{opt}^*$, nguồn 50 Ω thấy $\vert\Gamma\vert=0{,}372$, VSWR ngõ vào 2,19.

### 1c. Nhiều tầng: công thức Friis

- $F_{tổng}=F_1+\dfrac{F_2-1}{G_1}+\dfrac{F_3-1}{G_1G_2}+\dots$ (F, G đều là **số lần**, không phải dB).
- Nhiễu của tầng sau bị chia cho lợi của các tầng trước. Vì thế **tầng đầu quyết định**: cần NF thấp và lợi đủ lớn. Đó là ý tưởng của bộ khuếch đại nhiễu thấp (LNA) đặt ngay sau anten (slide chung tr. PDF 47; Pozar tr. 525).
- Phần tử thụ động có tổn hao L (số lần) ở nhiệt độ phòng có $F=L$, $G=1/L$ (Pozar tr. 524). Dây cáp tổn hao 1 dB đặt **trước** LNA 0,58 dB: $F=1{,}259+\frac{1{,}143-1}{0{,}794}=1{,}439$, NF = 1,58 dB. Cộng thẳng 1 dB vào NF. Vì thế LNA phải đặt sát anten, và không đặt điện trở ổn định ở ngõ vào LNA (04b).
- Ví dụ: LNA của Review Q3, sau nó là một tầng có NF = $F_2$:

| $F_2$ của tầng sau | LNA phối hợp lợi lớn nhất (1,19 dB; 14,19 dB) | LNA phối hợp nhiễu nhỏ nhất (0,58 dB; 13,02 dB) |
|---|---|---|
| 3 dB | 1,31 dB | **0,76 dB** |
| 8 dB | 1,81 dB | **1,49 dB** |
| 15 dB | **3,95 dB** | 4,27 dB |

- Tầng sau ồn vừa phải: chọn LNA nhiễu nhỏ nhất. Tầng sau rất ồn (15 dB): lợi của tầng đầu quan trọng hơn, LNA lợi lớn thắng. Friis giúp quyết định.
- Đặt sai thứ tự (tầng 8 dB, lợi −6 dB, ví dụ bộ trộn, đứng trước LNA): NF tổng 8,79 dB.

### 1d. Mức C: MMIC và RFIC

- **MIC lai** (hybrid MIC): dây vi dải trên đế (alumina, thạch anh, Teflon), linh kiện rời hàn hay bắn dây lên. Linh hoạt, rẻ khi làm ít, chỉnh được bằng cách cắt stub (Pozar tr. 567–568).
- **MMIC** (monolithic): mọi linh kiện chủ động, thụ động làm luôn trên đế bán dẫn (GaAs, Si, SiC, InP). Quy trình (Pozar tr. 568–570):
  1. Thiết kế và tối ưu bằng phần mềm CAD (ADS, Cadence, Microwave Office…), tính cả gián đoạn đường truyền, mạch phân cực, ghép ký sinh, cộng hưởng vỏ.
  2. Thiết kế phải chịu được sai số linh kiện, vì sau khi chế tạo gần như không chỉnh được.
  3. Tạo mặt nạ (mask), chế tạo từng lớp: vùng tích cực, cách ly, tiếp xúc ohmic, cực cổng, kim loại 1, điện trở, điện môi cho tụ, kim loại 2, mài mặt sau và khoan via nối đất.
  4. Cắt từng chip trên wafer và đo kiểm.
- Ưu điểm MMIC: nhỏ, nhẹ, ít ký sinh nên dải rộng hơn, lặp lại tốt, rẻ khi sản xuất số lượng lớn. Nhược điểm: tốn diện tích bán dẫn đắt cho dây và mạch lai, hiệu suất (yield) thấp, khó sửa sau chế tạo, khó tản nhiệt nên công suất vừa phải, khó làm bộ cộng hưởng Q cao (Pozar tr. 570).
- **RFIC** CMOS: MOSFET có trở kháng vào rất khó phối hợp. Thêm điện trở nối tiếp ở cực G thì tăng nhiễu; cách dùng là **cuộn cảm hồi tiếp ở cực S** (inductive source degeneration): cuộn ở cực S tạo phần thực của trở kháng vào bằng 50 Ω, cuộn ở cực G triệt phần dung kháng (slide chung tr. PDF 52–53, Example 7).
- Đề cương đánh giá L.O. 7.4 bằng bài tập và tiểu luận, không bằng thi cuối kỳ. Chỉ cần kể được các bước trên.

### 1e. Mức C: tín hiệu lớn, nén độ lợi, méo xuyên điều chế

- Mọi thứ ở 04a–04e là **tín hiệu nhỏ**: transistor coi như tuyến tính, S không đổi. Thật ra $v_o=a_1v_i+a_2v_i^2+a_3v_i^3+\dots$ (thầy Hiếu tr. 7–8).
- **Nén độ lợi** (gain compression): tín hiệu vào lớn thì $P_{out}$ tăng chậm lại rồi bão hòa. **Điểm nén 1 dB** ($P_{1dB}$): mức vào mà lợi thực thấp hơn lợi tuyến tính 1 dB (thầy Hiếu tr. 9).
- **Dải động** (dynamic range): từ nền nhiễu tới điểm nén 1 dB. Nhiễu (bài này) chặn dưới, nén chặn trên.
- **Méo hài**: ngõ ra có thêm 2f, 3f…, nằm xa dải làm việc nên lọc được.
- **Méo xuyên điều chế** (IMD): hai tín hiệu gần nhau $f_1$, $f_2$; số hạng $a_3v_i^3$ sinh ra $2f_1-f_2$ và $2f_2-f_1$ rơi **ngay trong dải**, không lọc được. IMD là hiệu công suất (dB) giữa tín hiệu và thành phần xuyên điều chế (thầy Hiếu tr. 10).
- Chưa thấy trong đề thi; chỉ cần giải thích được bằng lời.

## 2. Công thức

| Đại lượng | Công thức | Ghi chú |
|---|---|---|
| Đổi dB | $F=10^{NF/10}$; $\;NF=10\log F$ | mọi công thức dưới dùng F số lần |
| NF theo $\Gamma_S$ | $F=F_{min}+\dfrac{4r_n\vert\Gamma_S-\Gamma_{opt}\vert^2}{\left(1-\vert\Gamma_S\vert^2\right)\vert1+\Gamma_{opt}\vert^2}$ | $r_n=R_n/Z_0$ (file .s2p ghi sẵn $R_n/50$) |
| Dạng dẫn nạp | $F=F_{min}+\dfrac{R_N}{G_S}\vert Y_S-Y_{opt}\vert^2$ | slide chung tr. PDF 48; $G_S=\mathrm{Re}\,Y_S$ |
| Nhiễu nhỏ nhất | $F=F_{min}$ khi $\Gamma_S=\Gamma_{opt}$, tức $Z_S=Z_{opt}=Z_0\dfrac{1+\Gamma_{opt}}{1-\Gamma_{opt}}$ | |
| Thông số vòng nhiễu | $N=\dfrac{F-F_{min}}{4r_n}\vert1+\Gamma_{opt}\vert^2$ | mức B |
| Tâm, bán kính | $C_F=\dfrac{\Gamma_{opt}}{N+1}$, $\;R_F=\dfrac{\sqrt{N\left(N+1-\vert\Gamma_{opt}\vert^2\right)}}{N+1}$ | |
| Friis | $F_{tổng}=F_1+\dfrac{F_2-1}{G_1}+\dfrac{F_3-1}{G_1G_2}+\dots$ | $G_1$ là lợi khả dụng của tầng 1 |
| Phần tử tổn hao ở $T_0$ | $F=L$, $G=1/L$ | suy hao 6 dB thì NF = 6 dB |

## 3. Các bước giải (chép lên tờ A4)

| # | Làm gì | Vì sao |
|---|---|---|
| 1 | Đọc hàng đúng tần số trong bảng nhiễu: $F_{min}$ (dB) đổi ra số lần; $\Gamma_{opt}$ đổi ra dạng đại số; $r_n$ đọc thẳng | Công thức dùng số lần |
| 2 | Lấy $\Gamma_S$ của mạch: $\Gamma_{MS}$ (04c), hoặc $\Gamma_S$ đề cho | NF chỉ phụ thuộc $\Gamma_S$ |
| 3 | Tính $\Gamma_S-\Gamma_{opt}$ (đại số) rồi $\vert\cdot\vert^2$; $1-\vert\Gamma_S\vert^2$; $\vert1+\Gamma_{opt}\vert^2$ | Ba thừa số của số hạng thêm |
| 4 | $F=F_{min}+\dots$, đổi ra dB | |
| 5 | So với $NF_{min}$; nói điều kiện đạt $NF_{min}$: $\Gamma_S=\Gamma_{opt}$, tức cực G nhìn về nguồn thấy $Z_{opt}$ | Ý "so sánh" của đề |
| 6 | Nếu đề hỏi tiếp: thiết kế với $\Gamma_S=\Gamma_{opt}$ thì $\Gamma_L=\Gamma_{out}^*(\Gamma_{opt})$, $G_T=G_A(\Gamma_{opt})$ | 04c tình huống 3 |

## 4. Bài mẫu: Review Question 3 (d) (review tr. 7)

Với điều kiện phối hợp cho lợi lớn nhất ở câu (b), (c), tính NF của bộ khuếch đại ở 3,0 GHz và so với $F_{min}$. Bảng nhiễu: $F_{min}=0{,}58$ dB, $\Gamma_{opt}=0{,}380\angle122^\circ$, $R_n/50=0{,}055$. Từ 04c: $\Gamma_{MS}=0{,}7626\angle155{,}41^\circ$.

| # | Làm gì | Kết quả | Vì sao |
|---|---|---|---|
| 1 | Đổi số | $F_{min}=10^{0{,}058}=1{,}1429$; $\;\Gamma_{opt}=-0{,}2014+j0{,}3223$; $\;r_n=0{,}055$ ($R_n=2{,}75$ Ω) | |
| 2 | $\Gamma_S$ | $\Gamma_{MS}=-0{,}6934+j0{,}3173$ | Mạch đã phối hợp lợi lớn nhất |
| 3 | Hiệu | $\Gamma_{MS}-\Gamma_{opt}=-0{,}4921-j0{,}0049$; $\;\vert\cdot\vert^2=0{,}2422$ | |
| 4 | Hai thừa số còn lại | $1-\vert\Gamma_{MS}\vert^2=0{,}4184$; $\;1+\Gamma_{opt}=0{,}7986+j0{,}3223$, $\vert\cdot\vert^2=0{,}7417$ | |
| 5 | F | $1{,}1429+\dfrac{4\cdot0{,}055\cdot0{,}2422}{0{,}4184\cdot0{,}7417}=1{,}1429+0{,}1717=1{,}3146$ | |
| 6 | NF | $10\log1{,}3146=$ **1,19 dB** | |
| 7 | So sánh | Lớn hơn $NF_{min}=0{,}58$ dB là 0,61 dB, vì $\Gamma_{MS}$ cách xa $\Gamma_{opt}$ (hình 1b) | |
| 8 | Điều kiện đạt 0,58 dB | $\Gamma_S=\Gamma_{opt}=0{,}38\angle122^\circ$, tức $Z_S=Z_{opt}=27{,}65+j20{,}83$ Ω. Khi đó chọn $\Gamma_L=\Gamma_{out}^*=0{,}314\angle123{,}1^\circ$ thì $G_T=13{,}02$ dB, kém $G_{T,max}$ 1,17 dB | Không thể có cả hai |

## 5. Câu hỏi hiểu

1. Vì sao NF chỉ phụ thuộc $\Gamma_S$, không phụ thuộc $\Gamma_L$?
2. Hai transistor cùng $F_{min}$ và $\Gamma_{opt}$, một con có $r_n$ gấp đôi. Con nào dễ dùng hơn?
3. Nguồn 50 Ω nối thẳng cho NF = 0,74 dB, nhỏ hơn khi phối hợp lợi lớn nhất (1,19 dB). Phối hợp lại làm nhiễu tăng sao?
4. HK241(d) hỏi "NF thấp nhất có thể đạt và điều kiện". Trả lời thế nào cho đủ 0,5đ?
5. Vì sao cáp tổn hao trước LNA tệ hơn nhiều so với cáp tổn hao sau LNA?
6. Khi nào nên chọn LNA lợi lớn dù NF của nó cao hơn?

<details><summary>Đáp án</summary>

1. Nhiễu của transistor quy về ngõ vào phụ thuộc trở kháng nguồn nó thấy. Ngõ ra là mạng không tổn hao: nó nhân tín hiệu và nhiễu ra cùng một hệ số, nên tỉ số S/N không đổi. Vì thế $\Gamma_L$ chỉ ảnh hưởng lợi.
2. Con có $r_n$ nhỏ: F tăng chậm khi $\Gamma_S$ lệch $\Gamma_{opt}$ (vòng nhiễu thưa), dễ dung hòa với lợi và chịu sai số linh kiện tốt hơn.
3. Không phải "phối hợp làm tăng nhiễu". NF chỉ tùy $\Gamma_S$ đặt ở đâu so với $\Gamma_{opt}$. $\Gamma_S=0$ tình cờ gần $\Gamma_{opt}$ hơn $\Gamma_{MS}$ (hình 1b). Phối hợp cho lợi kéo $\Gamma_S$ ra xa $\Gamma_{opt}$.
4. Ghi: $NF_{min}=0{,}5$ dB (đọc ở hàng 3 GHz), đạt được khi mạch vào làm cho cực G nhìn về nguồn thấy $\Gamma_S=\Gamma_{opt}=0{,}339\angle143{,}3^\circ$, tức $Z_S=Z_{opt}=26{,}68+j12{,}22$ Ω. Thêm một câu: khi đó lợi nhỏ hơn $G_{T,max}$ vì $\Gamma_{opt}\ne\Gamma_{MS}$.
5. Friis: cáp trước LNA có F = L cộng thẳng vào tổng. Cáp sau LNA có $(L-1)$ bị chia cho lợi của LNA nên gần như không đáng kể.
6. Khi tầng sau rất ồn: số hạng $(F_2-1)/G_1$ lớn, tăng $G_1$ có lợi hơn giảm $F_1$ (bảng ở mục 1c, $F_2=15$ dB).
</details>

## 6. Tự làm

Nhãn [Ưu tiên]: đề thật, làm trước.

**Bài 1 [Ưu tiên] HK241 C3(d)**: bảng nhiễu hàng 3 GHz: $F_{min}=0{,}5$ dB, $\Gamma_{opt}=0{,}339\angle143{,}3^\circ$, $R_n/50=0{,}047$. Xác định NF thấp nhất có thể đạt và điều kiện. Thêm: NF nếu giữ phối hợp lợi lớn nhất của câu (c) ($\Gamma_{MS}=0{,}7579\angle175{,}91^\circ$).

**Bài 2 [Ưu tiên] HK242 C3(d)**: hàng 5 GHz: $F_{min}=0{,}45$ dB, $\Gamma_{opt}=0{,}372\angle124{,}5^\circ$, $R_n/50=0{,}058$. Như Bài 1 ($\Gamma_{MS}=0{,}7087\angle152{,}95^\circ$).

**Bài 3** (HK211 C3(d), có đáp án chính thức): 5,5 GHz, $F_{min}=0{,}48$ dB, $\Gamma_{opt}=0{,}356\angle134{,}1^\circ$, $R_n/50=0{,}052$; $\Gamma_{MS}=0{,}7351\angle165{,}66^\circ$ (04c Bài 5). NF ở điều kiện lợi tối đa? So với $NF_{min}$.

**Bài 4** (Pozar Ex 12.5 = slide chung Example 6, tr. PDF 50–51): GaAs MESFET 4 GHz, $F_{min}=1{,}6$ dB, $\Gamma_{opt}=0{,}62\angle100^\circ$, $R_N=20$ Ω. Tính N, tâm và bán kính vòng nhiễu 2 dB.

**Bài 5** (vòng nhiễu, Review Q3): tâm, bán kính vòng 1,0 dB. $\Gamma_{MS}$ và $\Gamma_S=0$ nằm trong hay ngoài vòng? Kiểm bằng NF đã tính.

**Bài 6. Biến thể (Friis):** sau LNA của Review Q3 là một tầng NF = 8 dB. Tính NF tổng khi LNA phối hợp lợi lớn nhất (1,188 dB; 14,19 dB) và khi phối hợp nhiễu nhỏ nhất (0,58 dB; 13,02 dB). Chọn cách nào?

**Bài 7. Biến thể (tổn hao trước LNA):** cáp suy hao 1 dB nối anten với LNA nhiễu nhỏ nhất của Review Q3. NF tổng?

<details><summary>Đáp số</summary>

- Bài 1: **$NF_{min}=0{,}5$ dB**, đạt khi $\Gamma_S=\Gamma_{opt}=0{,}339\angle143{,}3^\circ$, tức **$Z_S=Z_{opt}=26{,}68+j12{,}22$ Ω**. Khi đó $\Gamma_L=\Gamma_{out}^*=0{,}326\angle128{,}4^\circ$, $G_T=12{,}59$ dB (thay vì 13,72 dB). Thêm: tại $\Gamma_{MS}$: $\vert\Gamma_{MS}-\Gamma_{opt}\vert^2=0{,}2565$, $1-\vert\Gamma_{MS}\vert^2=0{,}4255$, $\vert1+\Gamma_{opt}\vert^2=0{,}5713$; $F=1{,}1220+0{,}1984=1{,}3204$, **NF = 1,21 dB** (hơn $NF_{min}$ 0,71 dB). Lời giải: [chua-de/HK241-C3.md](chua-de/HK241-C3.md).
- Bài 2: **$NF_{min}=0{,}45$ dB** khi **$Z_S=Z_{opt}=27{,}62+j19{,}65$ Ω**; khi đó $G_T=13{,}38$ dB. Tại $\Gamma_{MS}$: $F=1{,}1092+0{,}1151=1{,}2242$, **NF = 0,88 dB**. Lời giải: [chua-de/HK242-C3.md](chua-de/HK242-C3.md).
- Bài 3: $\vert\Gamma_{MS}-\Gamma_{opt}\vert^2=0{,}2211$, $1-\vert\Gamma_{MS}\vert^2=0{,}4596$, $\vert1+\Gamma_{opt}\vert^2=0{,}6312$; $F=1{,}1169+0{,}1585=1{,}2754$, **NF = 1,0565 dB** > 0,48 dB. Trùng đáp án chính thức. HK221 (4 GHz, $F_{min}=0{,}49$ dB, cùng $\Gamma_{opt}$, $r_n$): NF = 1,075 dB.
- Bài 4: $F=10^{0{,}2}=1{,}585$, $F_{min}=10^{0{,}16}=1{,}445$, $r_n=0{,}4$, $\vert1+\Gamma_{opt}\vert^2=1{,}169$: **N = 0,102**, **$C_F=0{,}563\angle100^\circ$**, **$R_F=0{,}245$**. Slide, Pozar ghi N = 0,0986 vì làm tròn F = 1,58 và $F_{min}=1{,}445$ trước khi trừ; tâm, bán kính vẫn 0,56 và 0,24. Thiết kế cuối của slide ($\Gamma_S=0{,}53\angle75^\circ$): NF = 1,98 dB, $G_S=1{,}69$ dB; cộng $G_0=5{,}58$ dB, $G_L=1{,}25$ dB được $G_{TU}=8{,}52$ dB (slide làm tròn 8,53 dB).
- Bài 5: N = 0,391, **$C_F=0{,}273\angle122^\circ$**, **$R_F=0{,}502$**. $\vert\Gamma_{MS}-C_F\vert=0{,}555>0{,}502$: ngoài vòng, khớp NF = 1,19 dB > 1 dB. $\vert0-C_F\vert=0{,}273<0{,}502$: $\Gamma_S=0$ trong vòng, khớp NF = 0,74 dB < 1 dB.
- Bài 6: $F_2=10^{0{,}8}=6{,}310$. Lợi lớn nhất: $1{,}3146+\frac{5{,}310}{26{,}24}=1{,}3146+0{,}2023=1{,}517$, **1,81 dB**. Nhiễu nhỏ nhất: $1{,}1429+\frac{5{,}310}{20{,}04}=1{,}1429+0{,}2650=1{,}408$, **1,49 dB**. Chọn phối hợp nhiễu nhỏ nhất.
- Bài 7: $L=10^{0{,}1}=1{,}259$: $F=1{,}259+\frac{0{,}1429}{0{,}794}=1{,}439$, **NF = 1,58 dB** = 1 dB + 0,58 dB.
</details>

## 7. Lỗi hay gặp

- Thay NF (dB) vào công thức F. Phải đổi ra số lần trước, đổi lại dB sau.
- Lấy nhầm $R_n$ (Ω) thay cho $r_n=R_n/50$. File .s2p đã ghi sẵn $R_n/50$: dùng thẳng.
- Trừ $\Gamma_S-\Gamma_{opt}$ bằng mô-đun và góc. Phải đổi ra dạng đại số.
- Đọc nhầm hàng tần số trong bảng nhiễu (bảng nhiễu có thể ít hàng hơn bảng S).
- Trả lời "NF thấp nhất" mà thiếu điều kiện ($\Gamma_S=\Gamma_{opt}$, $Z_{opt}$).
- Nghĩ NF phụ thuộc mạch ra.
- Friis: dùng dB thay cho số lần; quên rằng $F_2-1$ chứ không phải $F_2$.

## 8. Tự kiểm theo đề cương

| L.O. | Tôi làm được… | Xong |
|---|---|:---:|
| 7.3 | Đọc $F_{min}$, $\Gamma_{opt}$, $R_n/50$ trong file .s2p và giải thích ý nghĩa | [ ] |
| 7.3 | Tính NF với $\Gamma_S=\Gamma_{MS}$ hoặc $\Gamma_S$ bất kỳ, so với $NF_{min}$ | [ ] |
| 7.3 | Nêu điều kiện đạt $NF_{min}$ ($\Gamma_{opt}$, $Z_{opt}$) và cái giá về lợi | [ ] |
| 7.3 (B) | Tính vòng nhiễu; giải thích đánh đổi lợi – nhiễu | [ ] |
| 7.3 | Dùng Friis cho 2–3 tầng; giải thích vì sao LNA đặt đầu tiên | [ ] |
| 7.4 (C) | Kể quy trình thiết kế MMIC; nêu ưu, nhược so với MIC lai | [ ] |
| (C) | Giải thích nén 1 dB, dải động, IMD bằng lời | [ ] |

**Nguồn:** Slide chung Ch4: tr. PDF 47 (LNA, Friis), 48 (công thức F), 49 (vòng nhiễu), 50–51 (Example 6 = Pozar 12.5), 52–53 (LNA MOSFET, cuộn hồi tiếp cực S, Example 7). Slide thầy Hiếu Ch4: tr. PDF 7–10 (tín hiệu lớn: méo hài, nén độ lợi, dải động, IMD), 13 (hệ số nhiễu, phụ thuộc $Z_s$), 73–78 (bộ khuếch đại nhiều tầng: sơ đồ khối, dòng công suất, chiến lược thiết kế). Pozar: tr. PDF 523–525 (mục 10.2: hệ số nhiễu, dây tổn hao, Friis), 567–570 (mục 11.4: MIC lai, MMIC), 600–603 (mục 12.3 thiết kế nhiễu thấp, Ex 12.5). Review tr. 7. Đề: HK241 tr. 2, `test/HK242_3.jpg`, `test/HK221.jpg`, `test/HK211.pdf` và `test/HK211_Ans.pdf`. Đề cương: L.O. 7.4 (tr. 3–5). Mọi số tính lại bằng Python: `hinh/src/check_04e.py`.
