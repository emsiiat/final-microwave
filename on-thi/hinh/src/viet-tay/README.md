# Bản chữ viết tay của tờ A4

`on-thi/to-A4-viet-tay.pdf` có nội dung giống hệt `on-thi/to-A4-moi.pdf` (bản FINAL), chỉ khác kiểu chữ. Đây là bản thêm, không thay bản FINAL.

- `TayChu-Regular.otf`, `TayChu-Bold.otf`, `TayToan-Regular.otf`: font dựng từ ảnh chữ viết tay của người học. Ký hiệu không có trong ảnh (Δ, Π, ∑, ×, ÷, ngoặc vuông…) và các chữ dễ nhầm (`z`, `t`, `l`, số 9) được vẽ lại bằng nét cùng độ dày. Font chỉ có các ký tự mà tờ này cần. Phần bảng toán của `TayToan` lấy từ Fira Math (giấy phép OFL).
- `tao_tex.py`: sinh `to-A4-viet-tay.tex` từ `to-A4-moi.tex`, chỉ đổi phần kiểu ở đầu file, thân bài giữ nguyên.
- `net_ke.py`: làm các nét kẻ hơi run như kẻ tay, không đụng tới chữ.
- `kiem.py`: so từng ký tự với bản FINAL, bắt ký tự thiếu, dò chữ chạm nhau. Dòng cuối phải là `TONG: tat ca dat`.

Sửa bản FINAL xong thì dựng lại, chạy từ thư mục `on-thi` (cần numpy, opencv-python, fonttools, pikepdf, pymupdf):

```
python hinh/src/viet-tay/tao_tex.py to-A4-moi.tex to-A4-viet-tay.tex
xelatex to-A4-viet-tay.tex
xelatex to-A4-viet-tay.tex
python hinh/src/viet-tay/net_ke.py to-A4-viet-tay.pdf to-A4-viet-tay.pdf
python hinh/src/viet-tay/kiem.py to-A4-moi.tex to-A4-moi.pdf to-A4-viet-tay.tex to-A4-viet-tay.pdf hinh/src/viet-tay to-A4-viet-tay.log
```
