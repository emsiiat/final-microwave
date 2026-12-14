# 03 · Ma trận S: mục lục

Chặng này là Câu 2 của đề (2–3đ). Tách thành 5 file. Đọc theo thứ tự, mỗi file làm xong phần Tự làm rồi mới sang file sau. 03e là mức B, đọc sau cùng.

| File | Nội dung | Bài mẫu | Tự làm | L.O. |
|---|---|---|---|---|
| [03a-dinh-nghia-s.md](03a-dinh-nghia-s.md) | Sóng a, b; định nghĩa $S_{ij}$ và cách đo; ý nghĩa $S_{11}$, $S_{21}$; $\vert S\vert^2$ là tỉ số công suất; dB, RL, IL | Example 4 (tr. 17), thêm nguồn 2 V | Ưu tiên: HK241 C2(b). Thêm: Exercise 4(b, c) · ví dụ ADS một cửa (biến thể) · đổi dB | 6.1, 6.2 |
| [03b-mang-don-gian.md](03b-mang-don-gian.md) | S của nối tiếp, song song, đoạn dây, mạng T/Π; thuận nghịch, không tổn hao; S từ mô hình transistor | Ex3.1 (review tr. 4) | Ưu tiên: HK231 C2. Thêm: Example 1 · Example 4(a), Exercise 4(a) · Exercise 1 · Exercise 2 · HK222, HK221(a, b) · HK243 C3(a) (biến thể) | 6.1, 6.2 |
| [03c-phan-tich-va-dich-mat-phang.md](03c-phan-tich-va-dich-mat-phang.md) | Γ vào khi cổng khác gắn tải bất kỳ; công suất ra từng tải, công suất mất trong mạng; dịch mặt phẳng tham chiếu | Wilkinson Câu 1 (review tr. 8) | Ưu tiên: HK242 C2 · HK241 C2(c) · HK243 C2. Thêm: Example 4(c) · Exercise 3 · Exercise 4(d) · P2 ngắn mạch (biến thể) | 6.3, 6.2 |
| [03d-chia-cong-suat.md](03d-chia-cong-suat.md) | Bên trong mạch chia điện trở, Wilkinson (chẵn/lẻ), hybrid 90°; dây λ/2 | Chia điện trở hình Y (Pozar) | Ưu tiên: HK241 C2(a) · HK242 C1 (biến thể cáp λ/2, hai nguồn). Thêm: HK221 C1 · hai nguồn cùng pha (biến thể) · Wilkinson vào P2 | 6.1–6.3 |
| [03e-z-y-abcd.md](03e-z-y-abcd.md) | Mức B: Z, Y, ABCD; nối xâu chuỗi, nối song song; đổi sang S | Ex3.1 làm lại bằng ABCD | HK221 C2(c) · Ex 1, Ex 2 slide thầy Hiếu · dây $Z_c\neq Z_0$ (biến thể) | 6.1, 6.2 |

- "tr." là trang PDF. Slide chung: `lectures/common/Chapter 3-Scattering Matrix.pdf`. Slide thầy Hiếu: `lectures/Chapter 3_The Scattering Matrix.pdf`. Review: `Review_Final_Thay_Hieu_261.pdf`.
- Lời giải đầy đủ của đề thật: [chua-de/HK231-C2.md](chua-de/HK231-C2.md), [chua-de/HK241-C2.md](chua-de/HK241-C2.md), [chua-de/HK242-C2.md](chua-de/HK242-C2.md), [chua-de/HK243-C2.md](chua-de/HK243-C2.md), và [chua-de/HK242-C1.md](chua-de/HK242-C1.md) (cáp λ/2 với hai nguồn, kèm HK221 C1).
- Mọi hình nằm trong `hinh/`, tên bắt đầu bằng `s-`. Script vẽ: `hinh/src/fig_03a.py` … `fig_03e.py`. Script kiểm số: `hinh/src/check_03a.py` … `check_03e.py`.
- Quy ước màu trong mọi hình: xanh dương là sóng tới a, cam là sóng ra b, dải xanh nhạt là đoạn dây, xám đứt là mặt phẳng tham chiếu hoặc đường phụ, xanh ngọc là công suất tải nhận được.
- Số phức luôn ghi cả mô-đun và pha, ví dụ $0{,}707\angle{-90^\circ}$.

## Ví dụ và bài tập trong slide chung (đã dùng hết)

| Trang | Bài | Dùng ở |
|---|---|---|
| 12–14 | Thuận nghịch, không tổn hao, ví dụ ma trận unitary | 03b mục 2 (bảng kiểm tính chất) |
| 15 | Example 1: thuận nghịch? không tổn hao? | 03b Bài 2 |
| 16 | Example 3: mạng T suy hao 3 dB (8,56 Ω; 141,8 Ω) | 03b bài mẫu (cùng bài với Ex3.1) |
| 17 | Example 4: (a) thuận nghịch? không tổn hao? (b) RL khi cổng 2 phối hợp; (c) RL khi cổng 2 ngắn mạch | 03a bài mẫu (b), 03b Bài 3 (a), 03c Bài 4 (c) |
| 24 | Exercise 1: S của phần tử nối tiếp, song song | 03b Bài 4 |
| 25 | Exercise 2: mạng 3 cửa không tổn hao, tìm phần tử còn thiếu | 03b Bài 5 |
| 26 | Exercise 3: mạng 3 cửa, cổng 3 ngắn mạch | 03c Bài 5 |
| 27 | Exercise 4: mạng 4 cửa, (a)–(d) | 03a Bài 2, 03b Bài 3, 03c Bài 6 |

Slide chung không có Example 2. Không slide nào có Wilkinson, hybrid, mạch chia điện trở: phần này theo Pozar chương 7 và theo đề.

## Thầy Hiếu nhấn mạnh gì (slide thầy Hiếu Ch3)

| Trang | Nội dung | Ở file |
|---|---|---|
| 9–14 | ABCD, công thức của đoạn dây, Ex 1 biến áp, Ex 2 mạng Z–Y–Z | 03e |
| 15–16 | Vì sao dùng S: ở RF khó tạo hở/ngắn mạch thật; hở/ngắn mạch làm linh kiện dao động hoặc hỏng; đường truyền không phải TEM (như ống dẫn sóng) không đo được V, I | 03a |
| 18–24, 31 | Sóng a, b; định nghĩa $S_{ij}$; công suất $\frac12(\vert a\vert^2-\vert b\vert^2)$ | 03a |
| 25–30 | Đo S bằng VNA, oscilloscope; ví dụ ADS | 03a |
| 32 | S của đoạn dây | 03b |
| 34–37 | Thuận nghịch ⇒ S đối xứng; không tổn hao ⇒ S unitary (có chứng minh) | 03b |
| 33, 38 | Đổi Z ↔ S, ABCD ↔ S | 03e |
| 39–40 | Dịch mặt phẳng tham chiếu | 03c |
| 41 | Công thức nối tầng | 03e |

## Chỗ slide in sai (đã kiểm bằng Python, đối chiếu Pozar)

- Slide thầy Hiếu tr. 38: công thức D in "$-S_{12}S_{21}$", đúng là $+S_{12}S_{21}$.
- Slide thầy Hiếu tr. 13, dòng cuối: in $C=jY_c\cos(\beta l)$, đúng là $jY_c\sin(\beta l)$.
- Slide chung tr. 23: in $\Delta S=S_{11}S_{12}-S_{12}S_{21}$, đúng là $S_{11}S_{22}-S_{12}S_{21}$.

## Chỗ đề thiếu hoặc mơ hồ (đã nêu giả thiết trong lời giải)

- HK231 C2: công thức $S_{21}$ của đề thiếu $Z_{22}$ nên sai thứ nguyên (Pozar Problem 11.6 cũng in vậy). Lời giải chứng minh công thức đúng.
- Ex3.1, HK221: "3 dB" đọc là $\vert S_{21}\vert^2=\frac12$ hay đúng −3,00 dB cho điện trở hơi khác nhau. Cả hai đều được, ghi rõ đã chọn cách nào.
- HK243 C2: đề không cho $Z_0$, không nói $V_S$ là biên độ đỉnh hay hiệu dụng. Lấy $Z_0=50$ Ω, biên độ đỉnh, "3 dB" là $\vert S_{41}\vert^2=\frac12$.
- HK242 C1: không cho số $R_o$. Lời giải ghi theo $R_o$, rồi thay $R_o=50$ Ω để ra số.

## Vì sao thứ tự hơi khác kế hoạch

- Bài transistor (HK231 C2, HK243 C3(a)) đặt ở 03b: cùng kỹ năng "tính S từ mạch" với Ex3.1.
- Phân tích mạch bằng S và dịch mặt phẳng gộp chung 03c: cả hai chỉ dùng S cho sẵn, không cần biết bên trong mạch.
- HK243 C2 (hybrid) đặt ở 03c, không ở 03d: đề cho sẵn S, chỉ cần phân tích đường đi của sóng. Cấu tạo bên trong hybrid đọc thêm ở 03d.
