# Kế hoạch tổ chức lại folder và ôn thi EE3025 (thi 23/12/2026)

> **Đã duyệt ngày 10/12/2026.** Tiến độ hằng ngày xem ở [TIEN_DO.md](TIEN_DO.md). Bài học nằm trong [on-thi/](on-thi/).

## Context — vì sao học liệu cũ khó học

Sau khi đọc toàn bộ folder, bản review HK261 và 4 đề gần nhất (HK231, HK241, HK242, HK243):

1. **Không bám đề thi.** Đề cuối kỳ luôn có cùng khung 3 câu, 90 phút, được mang 1 tờ A4 + giấy Smith:
   - **Câu 1 (3–4đ) Đường truyền + Smith:** Zin, điện áp/công suất, tìm ZL từ sóng đứng, đếm bụng/nút, **phối hợp bằng dây chêm hở**.
   - **Câu 2 (2–3đ) Ma trận S:** Wilkinson / mạng chia điện trở / hybrid; ý nghĩa Sij, tính R, công suất ra tải, **dịch mặt phẳng tham chiếu** khi thêm dây λ/4, λ/2.
   - **Câu 3 (4đ) Khuếch đại:** đọc file .s2p, GT với 50 Ω, ΓMS/ΓML (phối hợp liên hợp đồng thời), thiết kế 2 mạng phối hợp dây + stub trên Smith, NFmin. HK241 và HK242 gần như **trùng số liệu**.
   → Học theo 3 dạng này là đủ phần lớn số điểm. Kế hoạch cũ lại đi tuần tự "review → mọi đề → thi thử", không có lịch theo ngày thi.
2. **Văn viết khó đọc.** Đoạn văn dài, link trích dẫn chèn vào gần như mọi đoạn, không có khung công thức, không có "các bước giải". Bài 1 dài 35 KB, gồm 11 mục, có cả PCB/CPW/quá độ (ít khi thi).
3. **Phụ thuộc chat.** Mỗi file dừng giữa chừng kiểu "trả lời rồi mới đọc tiếp", nên không tự học được. Sau 3 buổi vẫn ở Bài 1 mục 1, 0/7 bài review.
4. **Quá nhiều file viết cho AI.** AGENTS, CLAUDE, RULE, KE_HOACH, MEMORY, LOG chủ yếu là quy trình, khó dùng với người học.

**Mục tiêu:** trong 13 ngày (10/12 → 22/12), tự giải được 3 dạng câu thi, có tờ A4 tự soạn và đã làm 1 đề thử 90 phút.

## 1. Tổ chức lại folder

**Giữ nguyên:** `Review_Final_Thay_Hieu_261.pdf`, `DCMH...pdf`, `Review Exercises..._Old.pdf`, `lectures/`, `refs/`, `test/`.

**Xóa** (theo lựa chọn của bạn): `hoc-lieu/` (cả Bài 0, Bài 1, bài tập), `AGENTS.md`, `RULE.md`, `KE_HOACH_ON_THI.md`, `MEMORY.md`, `LOG.md`.
- Ngoại lệ nhỏ: các ảnh **cắt từ slide của thầy** trong `hoc-lieu/01-duong-truyen/hinh/` (phản xạ tại tải, biên độ dọc dây, RLGC…) không do GPT soạn. Mình sẽ chuyển chúng sang `on-thi/hinh/` để dùng lại trước khi xóa thư mục.

**Cấu trúc mới:**
```
final/
├── CLAUDE.md            ← gộp AGENTS + RULE, ngắn gọn (~40 dòng)
├── KE_HOACH.md          ← file này (kế hoạch đã duyệt)
├── TIEN_DO.md           ← checklist theo ngày + "lần tới bắt đầu ở đâu" + nhật ký ngắn (thay MEMORY, LOG)
├── on-thi/
│   ├── 00-cong-cu.md        số phức, phasor, đỉnh/hiệu dụng, dB/dBm (1–2 trang)
│   ├── 01-duong-truyen.md   Câu 1 phần tính tay
│   ├── 02-smith-stub.md     Câu 1 phần Smith + phối hợp dây chêm (dùng lại ở Câu 3)
│   ├── 03-ma-tran-s.md      Câu 2
│   ├── 04-khuech-dai.md     Câu 3
│   ├── to-A4.pdf, .tex      tờ tài liệu A4 mang vào phòng thi (bản để chép tay)
│   ├── hinh/
│   ├── chua-de/             HK231.md, HK241.md, HK242.md, HK243.md (lời giải đầy đủ)
│   └── thi-thu/             de.md + dap-an.md
└── (tài liệu gốc như cũ)
```

## 2. Khuôn chung cho mỗi file bài học (≤ ~10 KB)

1. **Đề thi hỏi gì:** trích các ý đề thật của dạng này kèm điểm (để biết học để làm gì).
2. **Hiểu bằng hình:** 1 hình + vài câu ngắn, không kể chuyện dài.
3. **Công thức cần nhớ:** bảng hoặc khung, mỗi ký hiệu một dòng giải nghĩa, ghi điều kiện dùng.
4. **Các bước giải:** checklist đánh số. Đây là phần chép lên tờ A4.
5. **Bài mẫu:** giải đầy đủ bài review HK261 tương ứng (Ex1.4, Question 2, Ex2.1, Ex3.1, Wilkinson, Question 5, Question 3).
6. **Tự làm:** 1–2 câu đề thật, kèm đáp số cuối để tự đối chiếu. Lời giải chi tiết nằm ở `chua-de/`.
7. **Lỗi hay gặp:** 3–5 dòng.
- Trích nguồn (slide/trang) gom ở **cuối mỗi mục**, không chèn vào giữa câu.
- Mọi đáp số được **kiểm bằng Python** trước khi ghi. Các bài Smith có hình quỹ đạo vẽ bằng Python, kèm tọa độ từng bước để bạn tự vẽ lại trên giấy Smith thật (`refs/SmithChart.pdf`).

## 2b. Học hiểu, không học vẹt

Đề thi chỉ dùng để chọn **học gì trước và sâu đến đâu**. Cách học dựa trên hiểu bản chất, vì thầy hay đổi hình mạch: HK243 dùng hybrid 90°, HK231 bắt chứng minh S từ mô hình FET, HK242 dùng cáp λ/2 uốn cong với 2 nguồn.
- Mỗi bước trong "Các bước giải" có một dòng **vì sao**, nối về hình vật lý (sóng tới/phản xạ, quay pha, cộng dẫn nạp…).
- Mỗi mục có 1–2 **câu hỏi hiểu** không cần tính.
- Phần tự làm luôn có **1 bài biến thể** (đổi hình hoặc điều kiện) ngoài bài đề thật.
- Khi chữa bài: hỏi lý do của từng bước, không chỉ so đáp số.
- Phần slide ít thi (PCB/CPW, quá độ, RLGC chi tiết) chỉ tóm tắt ý chính trong `01-duong-truyen.md`. Học kỹ sau nếu còn thời gian.

## 2c. Đối chiếu đề cương — phủ hết nội dung được thi

Mục 5.3 của đề cương ghi các L.O. được đánh giá bằng **thi cuối kỳ (A.O.4)**: 1.1, 2.1, 2.2, 2.3, 4.2, 5.1, 5.2, 6.3, 7.1, 7.2, 7.3. Đề thật còn hỏi thêm 2.4 (công suất), 6.1–6.2 (ý nghĩa Sij) và 4.1 (Smith Y). Kế hoạch phủ **hợp của hai danh sách**. Các L.O. chỉ đánh giá bằng project (3.1, 3.2, 7.4) vẫn được tóm tắt ý chính.

**Mức học:** **A** = tự giải được bài thi · **B** = hiểu và làm được bài cơ bản · **C** = giải thích được bằng lời.

| Nội dung (mục đề cương) | L.O. | Có trong đề thật | Mức | File |
|---|---|---|---|---|
| 1.2–1.4 Mô hình RLGC, phương trình truyền sóng, γ = α + jβ, Z0, dây tổn hao | 1.1, 1.2 | ít | B | 01 |
| 1.5–1.8 Γ, Zin, Y, công suất, VSWR, bụng/nút | 2.1–2.4 | mọi đề | A | 01 |
| 1.9 Quá độ trên dây (bounce diagram) | 1.1 | chưa thấy | B | 01 |
| 1.10–1.11 Microstrip, CPW, mô phỏng | 3.1–3.2 | không (project) | C | 01 |
| 2.2 Smith Z, Y, ZY | 4.1 | gián tiếp | A | 02 |
| 2.3 Dùng Smith tìm Γ, VSWR, bụng/nút, Zin | 4.2 | HK243 | A | 02 |
| 2.4.1 Phối hợp bằng phần tử tập trung (mạng L) | 5.1 | Review Q3(c) | A | 02 |
| 2.4.2 Một dây chêm (stub) | 5.2 | HK231, HK241, HK242, HK243 | A | 02 |
| 2.4.3 Hai dây chêm | 5.2 | chưa thấy | B | 02 |
| 2.4.4 Biến áp λ/4 | 5.2 | gián tiếp (Q2) | A | 02 |
| 3.1–3.3 Định nghĩa, cách tính, ý nghĩa Sij | 6.1–6.2 | HK241 | A | 03 |
| 3.4–3.5 S của mạng đơn giản (phần tử nối tiếp/rẽ, dây, T/π), tính chất thuận nghịch / không tổn hao | 6.1 | Ex3.1, HK231 | A | 03 |
| 3.6 Phân tích mạch bằng S: phản xạ cổng, công suất ra tải | 6.3 | mọi đề | A | 03 |
| 3.7 Dịch mặt phẳng tham chiếu | 6.3 | HK241, HK242, review | A | 03 |
| 3.8 Quan hệ với ma trận Z/Y/ABCD | 6.1 | chưa thấy | B | 03 |
| Wilkinson, hybrid 90°, mạng chia điện trở | 6.2–6.3 | HK241–HK243 | A | 03 |
| 4.2 Γin, Γout, GT, GA, GP, GTU, đọc file .s2p | 7.1–7.2 | mọi đề | A | 04 |
| 4.3 Ổn định: K–Δ (A), vòng tròn ổn định (B) | 7.1 | review Q5 | A/B | 04 |
| 4.4 Độ lợi cực đại: ΓMS, ΓML, Gmax, thiết kế 2 phía | 7.3 | mọi đề | A | 04 |
| Nhiễu: Fmin, Γopt, Rn, NF | 7.3 | HK241, HK242, review | A | 04 |
| 4.5 MMIC/RFIC | 7.4 | không (project) | C | 04 |

- Cuối mỗi file có **bảng tự kiểm theo L.O.**: mỗi dòng một việc cụ thể ("tự tính được Zin của tải phức mà không xem lời giải"). Bạn tự đánh dấu. Dòng nào chưa đạt thì quay lại trước khi qua chặng.
- Đề thi thử ngày 21/12 sẽ **cố ý hỏi một phần chưa từng ra** (ví dụ hai dây chêm, vòng tròn ổn định, quá độ), để kiểm tra khả năng xử lý đề lạ.
- Giới hạn cần nói thẳng: 13 ngày đủ để đạt mức A cho mọi phần đề cương đưa vào thi, nhưng các phần mức B/C chỉ ở mức làm bài cơ bản. Nếu đề hỏi sâu phần đó, bạn vẫn lấy được điểm ý giải thích và hướng làm, không chắc trọn điểm.

## 3. Lịch ôn 13 ngày

| Ngày | Nội dung | Bài tự làm |
|---|---|---|
| 10/12 | Tổ chức folder, soạn `00-cong-cu` + `01-duong-truyen` | Ex1.4 (a–e) |
| 11–12/12 | Đường truyền: Zin, λ/4, λ/2, nhánh rẽ, công suất, sóng đứng | Question 2, HK231 C1, HK243 C1(a–b) |
| 13–15/12 | Smith: đặt Γ/z, xoay về nguồn, Z↔Y, đếm cực trị; phối hợp mạng L, **stub đơn**, λ/4, stub đôi | Ex2.1, HK241 C1, HK243 C1(c–d) |
| 16–17/12 | Ma trận S: định nghĩa, ý nghĩa, mạng đơn giản, tính chất, Wilkinson/hybrid, công suất tải, dịch cổng, Z/ABCD | Ex3.1, Wilkinson Câu 1, HK241 C2, HK242 C2, HK243 C2, HK231 C2 |
| 18–20/12 | Khuếch đại: .s2p, Γin/Γout, K–Δ + vòng tròn ổn định, GT/GA/GP/GTU, ΓMS/ΓML, phối hợp 2 phía, NF, MMIC (ý chính) | Question 5, Question 3, HK241 C3, HK242 C3, HK231 C3 |
| 21/12 | **Đề thi thử 90 phút** (bấm giờ, chỉ dùng tờ A4 + Smith) | |
| 22/12 | Chữa đề thử, ôn lỗi, hoàn thiện tờ A4. Nghỉ sớm. | |

- Mỗi ngày: đọc file (~1 giờ) → tự làm bài (~1,5–2 giờ) → gửi bài (ảnh hoặc gõ) để mình chữa.
- Nếu bị chậm: ưu tiên **Câu 3 > Câu 1 > Câu 2**. Câu 3 chiếm 4 điểm và lặp lại gần nguyên giữa các năm, nhưng cần nắm Smith + stub trước. Đề cũ 2014–2020 và bản review cũ chỉ dùng để luyện thêm.
- Mình soạn file của chặng kế tiếp khi bạn bắt đầu chặng đó (không soạn hết một lần), để kịp sửa theo chỗ bạn còn vướng.

## 4. Nội dung `CLAUDE.md` mới (gộp AGENTS + RULE)

- Bối cảnh: người học mới bắt đầu, thi 23/12/2026, khung đề 3 câu như trên, được mang A4 + Smith.
- Đầu buổi: mở `TIEN_DO.md`, xem dòng "Lần tới".
- Cách viết: tiếng Việt, câu ngắn, công thức trong khung, bước giải đánh số, giữ thuật ngữ Anh của slide; trích nguồn gom cuối mục; không bịa số liệu/trang, kiểm số bằng Python.
- Cách chữa bài: chỉ đúng bước sai, giải thích vì sao, cho làm lại một ý tương tự.
- Cuối buổi: cập nhật `TIEN_DO.md` (đã làm / còn vướng / lần tới).
- Bản đồ thư mục (5–6 dòng).

## 5. Thực hiện ngay sau khi duyệt

1. Chuyển ảnh slide cần giữ sang `on-thi/hinh/`, xóa `hoc-lieu/` và 5 file meta.
2. Viết `CLAUDE.md`, `TIEN_DO.md`.
3. Soạn `on-thi/00-cong-cu.md` và `on-thi/01-duong-truyen.md` (bài mẫu Ex1.4, đáp số Question 2 để tự đối chiếu).

## Kiểm tra

- Tính lại mọi đáp số bằng Python. Ví dụ Ex1.4: Zin = 50(75 + j50·tan54°)/(50 + j75·tan54°); kiểm Pin = PL vì dây không tổn hao, Pg = Pin + P(Zg).
- Mở các file `.md` trong VS Code preview, xem công thức và ảnh hiển thị đúng, link tương đối hoạt động.
- Kiểm tra không còn link nào trỏ tới file đã xóa (grep `hoc-lieu/`, `MEMORY.md`, `KE_HOACH`).
