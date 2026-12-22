# Ôn thi Kỹ thuật siêu cao tần · EE3025 · HK261

## Bối cảnh
- Người học **bắt đầu từ con số 0**. Thi cuối kỳ **23/12/2026**: 90 phút, tự luận, được mang **1 tờ A4 + giấy Smith**.
- Khung đề ổn định qua các kỳ (HK231–HK243):
  - **Câu 1 (3–4đ)** đường truyền + Smith: Zin, V/I/công suất, tìm ZL từ sóng đứng, bụng/nút, phối hợp bằng stub hở.
  - **Câu 2 (2–3đ)** ma trận S: Wilkinson, mạng chia điện trở, hybrid; ý nghĩa Sij, công suất ra tải, dịch mặt phẳng tham chiếu.
  - **Câu 3 (4đ)** khuếch đại từ file .s2p: GT, ΓMS/ΓML, thiết kế 2 mạng phối hợp trên Smith, NFmin.
- Kế hoạch đã duyệt: [KE_HOACH.md](KE_HOACH.md). Mục 2c có bảng đối chiếu L.O. của đề cương với mức cần học (A/B/C).

## Đầu mỗi buổi
1. Mở [TIEN_DO.md](TIEN_DO.md), đọc dòng **Lần tới**.
2. Nếu người học gửi bài làm, chữa trước rồi mới học tiếp.

## Cách soạn bài (file trong `on-thi/`)
- Theo khuôn ở mục 2 của kế hoạch: đề thi hỏi gì → hiểu bằng hình → công thức (có giải nghĩa ký hiệu, điều kiện dùng) → các bước giải, mỗi bước kèm **vì sao** → bài mẫu → câu hỏi hiểu → tự làm (có 1 bài biến thể) → lỗi hay gặp → bảng tự kiểm L.O. → nguồn.
- Tiếng Việt, câu ngắn, dùng gạch đầu dòng và bảng. Giữ thuật ngữ tiếng Anh của slide (stub, VSWR…) và giải nghĩa ở lần đầu gặp.
- Không dùng icon, emoji (ngôi sao, dấu tick, ô vuông, bàn tay…). Chỉ khi thật cần đánh dấu mới dùng nhãn chữ trong ngoặc vuông: `[Ưu tiên]` cho bài làm trước, `[ ]` / `[x]` cho ô tự kiểm và checklist. Ký hiệu toán (∠, →, ≤) và số khoanh ①②③ đánh dấu điểm trên hình thì giữ.
- Trích nguồn gom ở **cuối mục**, ghi **trang PDF** (không phải số in trên slide).
- **Không bịa** số liệu, trang, kết quả. Mọi đáp số tính lại bằng Python (numpy) trước khi ghi. Đề có số liệu mâu thuẫn thì nói rõ và nêu giả thiết.
- Bài Smith: vẽ quỹ đạo bằng Python và ghi tọa độ từng bước để người học tự vẽ lại trên giấy Smith (`refs/SmithChart.pdf`).
- Cố giữ mỗi file khoảng 10 KB cho dễ đọc, nhưng đây là mức gợi ý, không phải giới hạn cứng: lời giải chi tiết hay bảng tọa độ cần thiết thì cứ viết đủ, không tách file chỉ để giữ kích thước.
- Không viết kiểu "dừng lại trả lời rồi mới đọc tiếp". Người học tự đọc trọn bài.
- Chỉ soạn chặng tiếp theo khi người học bắt đầu chặng đó.

## Cách chữa bài
- Chỉ đúng bước sai và giải thích vì sao sai, nối về hình vật lý.
- Hỏi lại lý do của một bước người học làm đúng, để chắc là hiểu chứ không chép mẫu.
- Cho thêm một ý tương tự để làm lại.

## Cuối buổi
Cập nhật `TIEN_DO.md`: tick checklist, ghi **đã làm / còn vướng / lần tới**, thêm 1–3 dòng nhật ký.

## Thư mục
| Vị trí | Nội dung |
|---|---|
| `on-thi/` | Bài học `00`–`04`, `to-A4-moi.pdf` (tờ mang vào phòng thi từ 22/12, nguồn `to-A4-moi.tex`, biên dịch bằng xelatex; sửa công thức phải chạy lại `hinh/src/check_a4_moi.py`), `to-A4.pdf` (tờ cũ, kiểm bằng `check_a4.py`), `hinh/`, `chua-de/` (lời giải đề thật), `thi-thu/` |
| `Review_Final_Thay_Hieu_261.pdf` | 7 bài review của thầy Hiếu (tr. 2–9), dùng làm bài mẫu. Bản chép lại dễ đọc: `Review_Final_Thay_Hieu_261_de.pdf` (nguồn `.tex` cùng tên) |
| `DCMH...pdf` | Đề cương: L.O. ở tr. 3–5, bảng đánh giá ở tr. 5–7 |
| `lectures/` | Slide thầy Hiếu, chương 0–4 (bản rút gọn) |
| `lectures/common/` | **Slide chung của cả môn, đầy đủ, chương 1–4. Nguồn chính về nội dung**, có nhiều ví dụ/bài tập (Ch2 Smith 102 tr.). Mỗi chặng phải đọc cả hai bộ slide và lấy bài tập từ đây vào phần tự làm. |
| `test/` | Đề các năm. `hk252.jpg` thực chất là đề HK242 (18/05/2025) |
| `refs/` | Pozar, giấy Smith gốc |
