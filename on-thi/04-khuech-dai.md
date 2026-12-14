# 04 · Thiết kế bộ khuếch đại siêu cao tần: mục lục

Chặng này là Câu 3 của đề (4đ, nhiều điểm nhất). Tách thành 5 file. Đọc theo thứ tự, mỗi file làm xong phần Tự làm rồi mới sang file sau. Cần vững 02b, 02c (mạng L, stub) trước khi đọc 04d.

| File | Nội dung | Bài mẫu | Tự làm | L.O. |
|---|---|---|---|---|
| [04a-do-loi.md](04a-do-loi.md) | File .s2p; $\Gamma_{in}$, $\Gamma_{out}$; $P_{AVS}$, $P_{in}$, $P_L$; $G_T$, $G_A$, $G_P$, $G_{TU}$; $G_T=G_SG_0G_L$ | Review Q5(b, c); Review Q3(a) (đọc .s2p) | Ưu tiên: HK241(a, b) · HK242(a, b) · HK243(b). Thêm: HK221 · Pozar 12.1 · HK2 2020-21(a) · nguồn 25 Ω (biến thể) · HK191(a) · Pozar Problem 12.1–12.3 | 7.1, 7.2 |
| [04b-on-dinh.md](04b-on-dinh.md) | Vì sao dao động; K–Δ, μ; vòng ổn định (B); ổn định hóa (C) | Review Q5(a) | Ưu tiên: HK241 · HK242. Thêm: Review Q3 · Pozar 12.3 (3/4/5 GHz) · Pozar 12.2 · HK191(b) (biến thể) · BFG505W · Pozar Problem 12.4 | 7.1 |
| [04c-loi-cuc-dai.md](04c-loi-cuc-dai.md) | Phối hợp liên hợp đồng thời: $\Gamma_{MS}$, $\Gamma_{ML}$, $G_{T,max}$, $G_{MSG}$; đơn hướng, U; $\Gamma_S$ cố định; vòng độ lợi (C) | Review Q3(b) | Ưu tiên: HK241(c) · HK242(c) · HK231(a) · HK243(c). Thêm: HK211(b) · Pozar 12.3 · HK2 2020-21(b, c) · Review Q5 (biến thể) | 7.3 |
| [04d-mach-phoi-hop.md](04d-mach-phoi-hop.md) | Net_G, Net_D bằng L, C và dây + stub; hai cách nhìn (tải ảo, đi xuôi); chọn nghiệm; nguồn, tải khác 50 Ω | Review Q3(c) | Ưu tiên: HK241(c) · HK242(c) · HK243(d) · HK231(b). Thêm: Pozar 12.3 · HK211(c) · Review Q3 đổi vai (biến thể) | 5.1, 5.2, 7.3 |
| [04e-nhieu.md](04e-nhieu.md) | NF, $\Gamma_{opt}$, $r_n$; vòng nhiễu, đánh đổi lợi – nhiễu; Friis; MMIC, RFIC, tín hiệu lớn (C) | Review Q3(d) | Ưu tiên: HK241(d) · HK242(d). Thêm: HK211(d) · Pozar 12.5 · vòng nhiễu 1 dB · Friis (biến thể) · cáp tổn hao (biến thể) | 7.3, 7.4 |

- "tr." là trang PDF. Slide chung: `lectures/common/Chapter 4-Microwave Amplifier.pdf` (từ tr. 31 trở đi, số in trên slide lớn hơn số trang PDF 2 đơn vị). Slide thầy Hiếu: `lectures/Chapter 4_Microwave Amplifier Design.pdf`. Review: `Review_Final_Thay_Hieu_261.pdf`. Pozar: `refs/Pozar. Microwave Engineering_clearly.pdf`.
- Lời giải đầy đủ của đề thật: [chua-de/HK241-C3.md](chua-de/HK241-C3.md), [chua-de/HK242-C3.md](chua-de/HK242-C3.md) (kèm HK221), [chua-de/HK231-C3.md](chua-de/HK231-C3.md), [chua-de/HK243-C3.md](chua-de/HK243-C3.md).
- Mọi hình nằm trong `hinh/`, tên bắt đầu bằng `kd-`. Script vẽ: `hinh/src/fig_04a.py` … `fig_04e.py`. Script kiểm số: `hinh/src/check_04a.py` … `check_04e.py`. Hàm dùng chung: `hinh/src/amp.py`.
- Quy ước màu: cam là $\Gamma_S$, $\Gamma_L$ (đứng ở cực transistor nhìn ra) và điểm phối hợp lợi lớn nhất; xanh dương là $\Gamma_{in}$, $\Gamma_{out}$ và đoạn dây; ô xám là xấp xỉ đơn hướng ($S_{11}^*$, $S_{22}^*$); hình thoi xanh ngọc là $\Gamma_{opt}$; đỏ là vòng ổn định tải và vùng không ổn định (riêng hình `kd-1-vong-on-dinh` (c), vòng nguồn vẽ tím chấm); tím liền là vòng nhiễu. Trong hình phối hợp: cung cam là stub hoặc phần tử song song, cung xanh ngọc là phần tử nối tiếp, nét đứt xám là đối xứng z ↔ y.

## Một bảng .s2p, nhiều đề

Các đề HK211, HK221, HK241, HK242 dùng **cùng một bảng MOSFET** (chỉ đổi nhãn tần số, vài số lệch nhẹ ở HK211). Học kỹ một bảng là làm được cả bốn, miễn đọc **đúng hàng**.

| Hàng của bảng ($S_{11}$) | HK241 (1/2/3 GHz) | HK242 (5/6/7 GHz) | HK221 (3/4/5 GHz) | Hàng nhiễu đi kèm ($F_{min}$; $\Gamma_{opt}$; $r_n$) |
|---|---|---|---|---|
| 0,450∠−140,5° | 1 GHz | **5 GHz** (đề hỏi) | 3 GHz | 0,45 dB; 0,372∠124,5°; 0,058 |
| 0,425∠−154,2° | 2 GHz | 6 GHz | **4 GHz** (đề hỏi) | 0,49 dB; 0,356∠134,1°; 0,052 |
| 0,411∠−165,5° | **3 GHz** (đề hỏi) | 7 GHz | 5 GHz | 0,50 dB; 0,339∠143,3°; 0,047 |

- HK211: bảng 5,0 / 5,5 / 6,0 GHz, hàng 5,5 GHz gần giống hàng 2 ($\vert S_{11}\vert=0{,}424$; $F_{min}=0{,}48$ dB). Có đáp án chính thức (`test/HK211_Ans.pdf`), dùng để tự kiểm.
- Review Q3 (3 GHz) cũng là cùng họ transistor nhưng số khác: $S_{11}=0{,}460\angle{-142^\circ}$.

## Ký hiệu: thầy Hiếu và Pozar

| Đại lượng | Thầy Hiếu | Pozar, slide chung | Ở đây |
|---|---|---|---|
| Γ nhìn vào transistor ở cổng 1, cổng 2 | $\Gamma_1$, $\Gamma_2$ | $\Gamma_{in}$, $\Gamma_{out}$ | $\Gamma_{in}$, $\Gamma_{out}$ |
| Định thức | D | Δ | Δ |
| Hệ số trong công thức SCM | $A_1$, $B_1$ ($A_2$, $B_2$) | $B_1$, $C_1$ ($B_2$, $C_2$) | theo Pozar |
| Đích phối hợp lợi lớn nhất | $\Gamma_{Sm}$, $\Gamma_{Lm}$ | $\Gamma_S$, $\Gamma_L$ | $\Gamma_{MS}$, $\Gamma_{ML}$ (như đề) |
| Lợi ổn định lớn nhất | $G_{MS}$ | $G_{msg}$ | $G_{MSG}$ |
| Vòng ổn định | LSC (tải), SSC (nguồn) | output / input stability circle | vòng ổn định tải, nguồn |
| Mạng phối hợp | input/output transformation network | matching network | Net_G, Net_D (như đề) |

## Ví dụ và bài tập trong slide chung

| Trang | Bài | Dùng ở |
|---|---|---|
| 16 | Bảng S điển hình | 04a |
| 21 | Example 1 = Pozar Ex 12.1 ($G$, $G_A$, $G_T$) | 04a Bài 5 |
| 29–30 | Example 2 = Pozar Ex 12.2 (vòng ổn định GaN HEMT) | 04b Bài 5, hình `kd-1-vong-on-dinh` |
| 31–32 | Example 3: BFG505W | 04b Bài 7 |
| 35–38 | Example 4 = Pozar Ex 12.3 (SCM, stub, L-C) | 04b Bài 4, 04c Bài 6, 04d Bài 5, hình `kd-3-hai-cach-nhin` |
| 39 | "Exercise: Pozar 12.1, 12.2, 12.3, 12.4" (bài tập cuối chương, Pozar tr. 622) | 04a Bài 9–11, 04b Bài 8 |
| 43–46 | Example 5 = Pozar Ex 12.4 (vòng độ lợi không đổi) | 04c mục 1d (mức C) |
| 50–51 | Example 6 = Pozar Ex 12.5 (vòng nhiễu 2 dB) | 04e Bài 4 |
| 52–53 | Example 7: LNA MOSFET, cuộn hồi tiếp cực S | 04e mục 1d (mức C) |

## Thầy Hiếu nhấn mạnh gì (slide thầy Hiếu Ch4)

| Trang | Nội dung | Ở file |
|---|---|---|
| 6–10 | Sơ đồ khối, méo hài, nén độ lợi, dải động, IMD | 04e mục 1e (mức C) |
| 13 | Hệ số nhiễu, phụ thuộc trở kháng nguồn | 04e |
| 15–21 | Công suất khả dụng; $G_P$, $G_A$, $G_T$; sơ đồ phụ thuộc | 04a |
| 22 | Đơn hướng: $G_T=G_sG_oG_L$; thầy ghi "phần lớn trường hợp $s_{12}\ne0$ trên 1 GHz" | 04a, 04c |
| 27–30 | Dao động nhìn theo sóng dội; $\vert\Gamma_s\Gamma_1\vert>1$; điện trở âm | 04b |
| 31–39 | LSC, SSC, vùng ổn định; Example 3.0 BFG505W | 04b |
| 40–42 | Hệ số K (Rollett); cách xử lý khi không ổn định | 04b |
| 43–49 | Ổn định hóa bằng điện trở; sơ đồ khối kiểm ổn định (tr. 49) | 04b |
| 54–60 | Dẫn công thức độ lợi theo S | 04a |
| 61–68 | SCM: $\Gamma_{Sm}$, $\Gamma_{Lm}$, $G_{T(max)}$, $G_{MS}$; chỉ làm được khi K ≥ 1 | 04c |
| 69–72 | Example 1 (= Pozar Ex 12.3): số và giấy Smith, mạch stub | 04c, 04d |
| 73–78 | Bộ khuếch đại nhiều tầng | 04e |

## Chỗ slide in sai hoặc lệch (đã kiểm bằng Python, đối chiếu Pozar)

- Slide chung tr. 21 (Example 1): in $G=6{,}53$, $G_A=27{,}52$, $G_T=12{,}36$. Đúng (khớp Pozar): $G=13{,}09$, $G_A=19{,}84$, $G_T=12{,}60$. Riêng $G<G_T$ đã vô lý.
- Slide chung tr. 38 (mạng L, C của Example 4): tụ ngõ ra in 1,32 pF; tính với $\vert\Gamma_{ML}\vert=0{,}876$ được 1,37 pF. Slide làm tròn $\vert\Gamma\vert$ còn 0,87 (tính lại với 0,87 ra đúng 1,32 pF). Slide cũng ghi "$\Gamma_{in}=\dots=4{,}43-j26{,}97$": đó là $Z_{in}$ (Ω), không phải Γ.
- Slide chung tr. 50 và Pozar Ex 12.5: N = 0,0986 do làm tròn F = 1,58 trước khi trừ; tính đủ được 0,102. Tâm, bán kính vòng nhiễu không đổi ở 2 chữ số.
- Thầy Hiếu tr. 38 (BFG505W): K, $\vert\Delta\vert$ in trong bảng lệch vài phần trăm so với tính từ S đã làm tròn; kết luận giống nhau. Tâm, bán kính vòng ổn định không tính lại được ổn định (rất nhạy làm tròn).
- Thầy Hiếu tr. 72, Pozar Ex 12.3: stub ngõ ra ghi 0,206λ; tính được 0,2073λ. Chênh do đọc giấy.

## Chỗ đề thiếu hoặc mơ hồ (đã nêu giả thiết trong lời giải)

- Review Q3: in `# GHz S MAR 50`, thiếu dấu cách: đọc là `MA R 50`.
- Biên độ nguồn: "biên độ", "áp đỉnh" lấy là biên độ đỉnh: $P_{AVS}=\frac{\vert V_s\vert^2}{8R_S}$. Nếu đề cho hiệu dụng thì $\frac{V_{rms}^2}{4R_S}$.
- HK231: "nối trực tiếp vào nguồn 25 Ω, tải $25+j25$ Ω" rồi lại thiết kế mạch phối hợp. Hiểu là nguồn, tải thật như vậy, mạch phối hợp chen vào giữa. Bảng S của HK231 (2,4 GHz) trùng bảng 4 GHz của Pozar Ex 12.3.
- HK243: transistor cho dạng mô hình mạch, $S_{12}=0$ đúng tuyệt đối nên dùng đơn hướng là chính xác.
- HK191(b): transistor có K = 0,24; làm theo công thức $\Gamma_L=\Gamma_{out}^*$ cho $\vert\Gamma_{in}\vert=1{,}29>1$. Lời giải ở 04b Bài 6 nêu rõ bẫy này.
- HK241, HK242 hỏi "NF thấp nhất và điều kiện": trả lời $NF_{min}$ kèm $\Gamma_{opt}$, $Z_{opt}$.

## Vì sao thứ tự hơi khác kế hoạch

- Ổn định (04b) đặt trước lợi lớn nhất (04c): công thức $\Gamma_{MS}$ chỉ dùng được khi K > 1.
- Mạch phối hợp tách riêng (04d): là phần dài nhất trên giấy Smith và dùng lại trọn 02b, 02c.
- Nhiễu (04e) để cuối: chỉ chiếm 0,5đ, và cần $\Gamma_{MS}$ của 04c.
