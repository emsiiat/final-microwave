# Script vẽ hình chặng 02

- `smith.py`: hàm tính (Γ ↔ z, WTG, quay dọc dây, stub). `smithplot.py`: hàm vẽ giấy Smith và quỹ đạo.
- `fig_02a_*.py`, `fig_02b.py`, `fig_02c.py`, `fig_02d.py`: vẽ hình cho 02a–02d và `chua-de/`, đồng thời in số liệu để kiểm.
- `check_02*.py`: chỉ tính và in số, không vẽ.

Chạy từ chính thư mục này (cần numpy, matplotlib), ví dụ: `cd on-thi/hinh/src` rồi `python fig_02c.py`.
`fig_02d.py` đọc lại một phần của `fig_02c.py`, nên hai file phải nằm cùng thư mục.

## Chặng 03 (ma trận S)

- `snet.py`: bộ giải mạch theo nút (R, L, C, đoạn dây, nguồn dòng phụ thuộc). Tính ma trận S của mạch, kiểm thuận nghịch, không tổn hao, dịch mặt phẳng, Γ vào khi gắn tải.
- `sdraw.py`: hàm vẽ sơ đồ mạch (cổng, mũi tên sóng a/b, mặt phẳng tham chiếu, dải mạch Wilkinson, ma trận có ngoặc).
- `check_03a.py` … `check_03e.py`: kiểm mọi số trong 03a–03e và trong `chua-de/HK231-C2.md`, `HK241-C2.md`, `HK242-C1.md`, `HK242-C2.md`, `HK243-C2.md`. Chỉ in số, không vẽ.
- Script vẽ và hình tạo ra (trong `hinh/`):

| Script | Hình |
|---|---|
| `fig_03a.py` | `s-0-song-ab.png` |
| `fig_03b.py` | `s-1-cach-tinh.png`, `s-1-ex31.png`, `s-1-fet.png` |
| `fig_03c.py` | `s-2-gamma-in.png`, `s-2-dich-mat-phang.png`, `s-2-wilkinson-bai-mau.png`, `s-hk241-c2.png`, `s-hk242-c2.png` |
| `fig_03c_phasor.py` | `s-2-cong-bien-do.png` (bài mẫu (a) bước 5: cộng hai sóng ở P1) |
| `fig_03d.py` | `s-3-chia-dien-tro.png`, `s-3-wilkinson.png`, `s-3-hybrid.png`, `s-hk243-c2.png`, `s-hk243-c2-duong-di.png`, `s-3-cap-lambda2.png` |
| `fig_03d_chuT.py` | `s-3-chu-T.png` (Ex3.1 khác T-junction; Pozar Ex 7.1) |
| `fig_03e.py` | `s-4-abcd.png` |

Chạy từ thư mục này, ví dụ `python check_03c.py`. Trên Windows nên đặt `PYTHONIOENCODING=utf-8` để in được ký hiệu ∠, °.

## Chặng 04 (khuếch đại)

- `amp.py`: hàm tính của chặng 04. Gồm $\Gamma_{in}$, $\Gamma_{out}$; các độ lợi $G_T$, $G_A$, $G_P$, $G_{TU}$ và tách $G_S\cdot G_0\cdot G_L$; hệ số U; $P_{AVS}$; K, μ, vòng ổn định; SCM ($\Gamma_{MS}$, $\Gamma_{ML}$, $G_{T,max}$, $G_{MSG}$); NF, vòng nhiễu, Friis; mạng L, C và stub cho đầu cuối không phải 50 Ω ("stub rồi dây", "dây rồi stub").
- `check_04a.py` … `check_04e.py`: kiểm mọi số trong 04a–04e và trong `chua-de/HK241-C3.md`, `HK242-C3.md` (kèm HK221), `HK231-C3.md`, `HK243-C3.md`. Chỉ in số, không vẽ. Ngoài bài mẫu và đề thật còn có:
  - `check_04a.py`: Pozar Problem 12.1–12.3.
  - `check_04b.py`: Pozar Problem 12.4, bảng BFG505W của thầy Hiếu, HK191.
  - `check_04c.py`: đáp án chính thức HK211, HK2 2020-21.
  - `check_04d.py`: HK211 (c) (anten $50+j50$ Ω), Pozar 12.3 bằng stub và L, C. Mọi mạch đều được kiểm xuôi: transistor nhìn qua mạch phải thấy đúng đích, $G_T$ cả mạch phải bằng giá trị lớn nhất.
  - `check_04e.py`: Pozar Ex 12.5, Friis, vòng nhiễu 1,0 dB của Review Q3.
- Script vẽ và hình tạo ra (trong `hinh/`):

| Script | Hình |
|---|---|
| `fig_04a.py` | `kd-0-so-do.png` |
| `fig_04b.py` | `kd-1-dao-dong.png`, `kd-1-vong-on-dinh.png` |
| `fig_04c.py` | `kd-2-scm.png` |
| `fig_04d.py` | `kd-3-hai-cach-nhin.png`, `kd-3-bai-mau-q3.png`, `kd-hk241-c3.png`, `kd-hk242-c3.png`, `kd-hk243-c3.png`, `kd-hk231-c3.png` |
| `fig_04e.py` | `kd-4-nhieu.png` |

`fig_04d.py` đọc lại một phần của `fig_02c.py` (các hàm `nv`, `cz`, `jb`, `lab`: ghi số có dấu phẩy và đặt nhãn điểm trên giấy Smith), nên hai file phải nằm cùng thư mục.

## Tờ A4 và HK231 Câu 1

- `check_a4.py`: kiểm mọi công thức, trình tự bấm máy và số mẫu trên `on-thi/to-A4.pdf`. Dòng cuối phải là `SO LOI: 0`. Sửa `to-A4.tex` thì sửa và chạy lại file này.
- `check_a4_moi.py`: như trên cho `on-thi/to-A4-moi.pdf` (tờ mang vào phòng thi). Đọc thẳng `to-A4-moi.tex`: bấm lại các dãy phím in trên tờ, so với lời giải mạch độc lập, và đòi mọi số mẫu có nguyên văn trong tờ.
- `viet-tay/`: font chữ viết tay của người học và script sinh `on-thi/to-A4-viet-tay.pdf` từ `to-A4-moi.tex` (cùng nội dung, chỉ khác kiểu chữ). Cách dựng lại và kiểm: `viet-tay/README.md`.
- `check_hk231_c1.py`: kiểm số của `chua-de/HK231-C1.md` (KCL tại nút, bảo toàn công suất).

## HK253

- `check_hk253.py`: kiểm số của `chua-de/HK253.md`. `fig_hk253.py`: vẽ `hk253-c1.png`; truyền thêm ảnh trang 1 của đề (render bằng `pdftoppm -r 220`) thì cắt lại `hk253-c1-de.png`; thêm ảnh trang 2 thì cắt lại `hk253-c2-de-a.png`, `hk253-c2-de-c.png`.
- `fig_hk253_c3.py`: vẽ `hk253-c3.png` (Net_G bằng L, C; Net_D bằng dây + stub hở; sơ đồ mạch).

## Review HK261

- `check_review.py`: kiểm số của `chua-de/Review-HK261.md` (thêm dần từng bài). `fig_review.py`: vẽ các hình `review-*.png`, trừ `review-q3.png` do `fig_review_q3.py` vẽ (dùng chung hàm `ve` của `fig_hk253_c3.py`).
- `md_pdf.py review`: dựng `chua-de/Review-HK261.pdf` từ file `.md` cùng tên (cần xelatex). Sửa `.md` thì chạy lại.

## Đề thi thử 01

- `check_thi_thu_01.py`: kiểm số của đề và đáp án trong `thi-thu/`. `fig_thi_thu_01.py`: vẽ `thi-thu-01-c1.png`, `thi-thu-01-c3.png`.
- Đề: biên dịch `thi-thu/De-thi-thu-01.tex` bằng xelatex (2 lần). Đáp án: `md_pdf.py thi-thu-01`.
