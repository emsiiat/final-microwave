# Tiến độ ôn thi EE3025 · thi 23/12/2026

**Lần tới:** người học đọc chặng 02 theo [mục lục](on-thi/02-smith-stub.md): `02a` → `02b` → `02c` → `02d`, vẽ lại các bài mẫu trên giấy Smith thật, làm phần Tự làm (ưu tiên: Ex2.1, HK243 C1(c), mạng L tr. 70–72 và tr. 102, HK241 C1(b–c), HK243 C1(d)), rồi gửi bài để chữa. Chặng 03 và 04 đã soạn sẵn theo yêu cầu của người học (13/12, 14/12): đọc sau khi chữa xong 02, theo thứ tự 03 rồi 04.

## Checklist theo ngày

| Ngày | Việc | Xong? |
|---|---|:---:|
| 10/12 | Tổ chức lại folder · soạn `00`, `01` | [x] |
| 10–11/12 | Đọc `00`, `01` · tự làm Ex1.4 (a–e) | [x] |
| 11–12/12 | Question 2 (a–e) · HK243 C1(a–b) · HK231 C1 · bài biến thể | [x] (người học tự báo làm được) |
| 13–15/12 | `02a`–`02d` (đã soạn 12/12): Ex2.1 · HK243 C1(c) · mạng L · HK241 C1(b–c) · HK243 C1(d) · λ/4 · stub đôi (mức B) | [ ] |
| 16–17/12 | `03a`–`03e` (đã soạn 13/12, mục lục `03-ma-tran-s`): Ex3.1 · Wilkinson Câu 1 · HK241 C2 · HK242 C2 · HK243 C2 · HK231 C2 · HK242 C1 (cáp λ/2) · Z/Y/ABCD (mức B) | [ ] |
| 18–20/12 | `04a`–`04e` (đã soạn 14/12, mục lục `04-khuech-dai`): Question 5 · Question 3 · HK241 C3 · HK242 C3 (kèm HK221) · HK231 C3 · HK243 C3 · Pozar 12.1–12.4 · NF, Friis | [ ] |
| 21/12 | Đề thi thử 90 phút (chỉ dùng tờ A4 + Smith) | [ ] |
| 22/12 | Chữa đề thử · hoàn thiện tờ A4 · nghỉ sớm | [ ] |

## 7 bài review HK261

| Bài | Trang PDF | Chặng | Trạng thái |
|---|---:|---|---|
| Ex1.4 | 2 | 01 | Xong (người học tự làm lại) |
| Question 2 | 5 | 01 | Xong · (e) đã giảng chi tiết trong chat |
| Ex2.1 | 3 | 02 | Đã soạn (`02a` Bài 1), chờ người học làm |
| Ex3.1 | 4 | 03 | Đã soạn (`03b` bài mẫu; `03e` làm lại bằng ABCD), chờ người học làm |
| S Matrix – Câu 1 (Wilkinson) | 8 | 03 | Đã soạn (`03c` bài mẫu), chờ người học làm |
| Question 5 | 6 | 04 | Đã soạn (`04b` bài mẫu (a), `04a` bài mẫu (b, c), `04c` Bài 8 làm thêm SCM), chờ người học làm |
| Question 3 | 7 | 04 | Đã soạn (`04a` đọc .s2p, `04c` bài mẫu (b), `04d` bài mẫu (c), `04e` bài mẫu (d)), chờ người học làm |

## Chỗ còn vướng
- **12/12:** `01` mục 6 (nhánh rẽ, nhiều đoạn dây): chưa hình dung được. Đã soạn `01b-nhanh-re.md` với 4 hình từng bước. Cần kiểm lại bằng câu hỏi hiểu và Question 2. → Đã gỡ: người học báo hiểu, làm được Question 2.

## Nhật ký
- **10/12/2026:** Tổ chức lại folder theo [kế hoạch](KE_HOACH.md). Xóa học liệu GPT cũ, chỉ giữ ảnh cắt từ slide (`on-thi/hinh/`). Soạn `00-cong-cu.md` và `01-duong-truyen.md`. Đáp số Ex1.4, Question 2, HK231 C1, HK243 C1(a–b) đã kiểm bằng Python.
- **12/12/2026:** Người học đọc `01` tới mục 6 thì vướng. Soạn [01b-nhanh-re.md](on-thi/01b-nhanh-re.md): ví dụ tự đặt cùng hình với Question 2 (10 V, 50/25/100 Ω, dây λ/4), số đã kiểm bằng Python, cùng hình chuỗi rút gọn dạng HK231. Sửa trích dẫn λ/4 thành slide đầy đủ Ch1 tr. 38–39.
- **12/12/2026 (sau):** Người học hỏi vì sao bước 1–4 không thấy pha (ví dụ cũ toàn số thực). Viết lại `01b` với tải phức $Z_B=100+j100$ Ω để mọi đại lượng có pha. Vẽ lại hình 1–3, số đã kiểm bằng Python.
- **12/12/2026 (tối):** Người học làm Question 2 tới (e) thì hỏi. Đã giải chi tiết (e) trong chat: tụ song song ở B qua dây λ/4 thành cảm nối tiếp ở A, $V_B=-jZ_0I_A$, nên $|V_B|$ và $P_{150}$ giảm, pha trễ thêm. Chưa chữa (a–d) vì người học chưa gửi bài.
- **12/12/2026 (cuối buổi):** Người học báo đã học xong `01` và làm được các bài tự làm. Hỏi thêm vì sao dẫn nạp của tụ là $+j\omega C$ (nhầm với trở kháng $-j/\omega C$), đã giải thích. Chặng tiếp: `02-smith-stub`.
- **12/12/2026 (chặng 02):** Đọc slide chung Ch2 (102 tr.) và slide thầy Hiếu Ch2 (không có stub; nhấn mạnh đọc giấy ZY, đi trên vòng R/G, mạng L có vùng cấm). Soạn [02a](on-thi/02a-doc-smith.md)–[02d](on-thi/02d-lambda4-stub-doi.md), mục lục [02-smith-stub](on-thi/02-smith-stub.md), lời giải [HK241 C1](on-thi/chua-de/HK241-C1.md) và [HK243 C1](on-thi/chua-de/HK243-C1.md); 17 file hình Smith vẽ bằng Python, mọi số đã kiểm (khớp Pozar Ex 5.4 và các ví dụ slide).
- **12/12/2026 (ghi chú đề):** HK241 C1: 8 V/2 V không khớp nguồn 5 V với $Z_S=Z_0$ (đúng ra 4 V/1 V); chỉ dùng tỉ số và vị trí bụng. HK243 C1(d): cấu hình chuẩn (dây rồi stub) không đạt Γ = 0,5∠−30° vì g trên vòng SWR chỉ từ 0,5 đến 2; giải theo giả thiết stub tại tải + đoạn dây 0,332λ. Slide chung tr. 98: lời đề 100 + j50, hình 100 − j50, đã giải cả hai. Vài đáp số slide đọc bằng mắt lệch nhẹ (Exercise 1, 3, Example 11, stub 100 Ω); file ghi số tính đúng.
- **13/12/2026 (chặng 03):** Đọc slide chung Ch3 (28 tr.) và slide thầy Hiếu Ch3 (41 tr.; nhấn mạnh vì sao dùng S, sóng a/b, đo bằng VNA, chứng minh thuận nghịch ⇒ đối xứng và không tổn hao ⇒ unitary, đổi Z/ABCD ↔ S, dịch mặt phẳng, nối tầng; không có Wilkinson/hybrid nên phần này theo Pozar ch. 7). Soạn [03a](on-thi/03a-dinh-nghia-s.md)–[03e](on-thi/03e-z-y-abcd.md), mục lục [03-ma-tran-s](on-thi/03-ma-tran-s.md), lời giải [HK231 C2](on-thi/chua-de/HK231-C2.md), [HK241 C2](on-thi/chua-de/HK241-C2.md), [HK242 C2](on-thi/chua-de/HK242-C2.md), [HK243 C2](on-thi/chua-de/HK243-C2.md), [HK242 C1](on-thi/chua-de/HK242-C1.md); 16 hình `s-*.png` vẽ bằng Python, mọi số đã kiểm bằng `check_03a`–`check_03e`.
- **13/12/2026 (ghi chú đề, chặng 03):** HK231 C2: công thức $S_{21}$ của đề (và Pozar Problem 11.6) thiếu $Z_{22}$ ở tử, sai thứ nguyên; lời giải chứng minh công thức đúng. HK243 C2: đề không cho $Z_0$, không nói $V_S$ đỉnh hay hiệu dụng; giả thiết 50 Ω, biên độ đỉnh, "3 dB" là $\vert S_{41}\vert^2=\frac12$, kèm cách hiểu $G_T=\frac12$. HK242 C1 không cho số $R_o$. Ba chỗ slide in sai: thầy Hiếu tr. 38 (dấu $S_{12}S_{21}$ trong D), tr. 13 ($\cos$ thay cho $\sin$ trong C), slide chung tr. 23 ($\Delta S$).
- **14/12/2026 (chặng 04):** Người học (còn ở chặng 02) yêu cầu soạn trước chặng 04. Đọc slide chung Ch4 và slide thầy Hiếu Ch4. Soạn [04a](on-thi/04a-do-loi.md)–[04e](on-thi/04e-nhieu.md), mục lục [04-khuech-dai](on-thi/04-khuech-dai.md), lời giải [HK241 C3](on-thi/chua-de/HK241-C3.md), [HK242 C3](on-thi/chua-de/HK242-C3.md) (kèm HK221), [HK231 C3](on-thi/chua-de/HK231-C3.md), [HK243 C3](on-thi/chua-de/HK243-C3.md); 11 hình `kd-*.png`. Mọi số đã kiểm bằng `check_04a`–`check_04e` (khớp Pozar Ex 12.1, 12.2, 12.3, 12.5 và đáp án chính thức HK211). Thêm Pozar Problems 12.1–12.4 (slide chung tr. 39 giao) vào phần tự làm.
- **14/12/2026 (ghi chú đề, chặng 04):** HK241, HK242, HK221 dùng **cùng một bảng .s2p**, chỉ đổi nhãn tần số (HK211 gần giống): phải khoanh đúng hàng. HK231: "nối trực tiếp" mâu thuẫn với ý (b), hiểu nguồn 25 Ω, tải $25+j25$ Ω là đầu cuối thật; bảng S trùng Pozar Ex 12.3; ngõ vào chỉ giải được kiểu "dây rồi stub", ngõ ra chỉ kiểu "stub rồi dây". HK243: $S_{12}=0$ nên K không dùng được, đơn hướng là chính xác. Bẫy ổn định: HK191 (K = 0,24, chọn $\Gamma_L=\Gamma_{out}^*$ làm $\vert\Gamma_{in}\vert=1{,}29$) và BFP640F của Pozar 12.2 (K = 0,05).
- **14/12/2026 (lỗi slide, chặng 04):** Slide chung tr. 21 in sai G, $G_A$, $G_T$ của Example 1: in 6,53; 27,52; 12,36, đúng là 13,09; 19,84; 12,60 (khớp Pozar). Tr. 38: tụ 1,32 pF do làm tròn $\vert\Gamma\vert$ còn 0,87, và "$\Gamma_{in}=4{,}43-j26{,}97$" thực ra là $Z_{in}$. Tr. 50: N = 0,0986 do làm tròn (đủ: 0,102). Chi tiết ở `04-khuech-dai`.
