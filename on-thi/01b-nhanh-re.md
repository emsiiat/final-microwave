# 01b · Nhánh rẽ và nhiều đoạn dây, giảng bằng hình

> Bài này giảng chi tiết **mục 6 của file 01**. Đọc xong, bạn tự làm Question 2 (Review tr. PDF 5). Hai mạch có cùng hình, chỉ khác số.
> Mọi phép tính đều dùng **số phức** (độ lớn ∠ pha). Để máy tính ở chế độ CMPLX.

## 1. Ý tưởng chính: giống hệt rút gọn mạch ở môn Mạch điện

Nhớ lại cách giải mạch $Z_1$ nối tiếp với $(Z_2 \parallel Z_3)$:
1. Gộp $Z_2\parallel Z_3$ trước, vì nó nằm **xa nguồn nhất**.
2. Cộng với $Z_1$ được $Z_{tđ}$, rồi tính dòng tổng $I = V/Z_{tđ}$.
3. **Đi ngược lại:** tìm điện áp trên cụm $Z_2\parallel Z_3$, rồi chia dòng cho từng nhánh.

Mạch có đường truyền làm **y như vậy**. Chỉ thêm **một luật mới**:

> **Một đoạn dây cùng mọi thứ phía sau nó, nhìn từ đầu gần nguồn, tương đương với MỘT trở kháng $Z_{in}$.**

"Nhìn từ A" nghĩa là: đứng tại A, quay mặt về phía tải, và hỏi "phần mạch trước mặt tôi có tỉ số $V/I$ (độ lớn và pha) bằng bao nhiêu?". Câu trả lời phụ thuộc vào **mọi thứ phía sau**. Vì vậy bắt buộc phải tính từ tải xa nhất trở về.

## 2. Mạch ví dụ

![Mạch ví dụ tự đặt](hinh/nhanh-re-1-mach.png)

- Nguồn $10\angle0^\circ$ V (biên độ đỉnh), dùng làm **mốc pha**. Mọi pha khác đều đo so với nguồn.
- $R_s=50$ Ω. Tại A có điện trở rẽ $R_A=25$ Ω.
- Dây $Z_0=50$ Ω, dài $\lambda/4$, nối tới B. Tại B có tải **phức** $Z_B=100+j100$ Ω.

**Câu hỏi:** tính $V_A$, $V_B$ (độ lớn và pha) và công suất trên từng phần tử.

## 3. Rút gọn từ tải về nguồn (bước 1–4)

![Ba bước rút gọn](hinh/nhanh-re-2-rut-gon.png)

**Bước 1–2: đứng tại A, nhìn vào dây (khung đỏ).**
- Trước mặt là dây $\lambda/4$, cuối dây có $Z_B$. Dây $\lambda/4$ đảo trở kháng: $Z_{in}=Z_0^2/Z_B$ (bảng ở mục 2, file 01).
- Chia cho số phức bằng cách nhân liên hợp:
$$Z_{in}=\frac{2500}{100+j100}=\frac{2500\,(100-j100)}{100^2+100^2}=\mathbf{12{,}5-j12{,}5\ \Omega}=17{,}68\angle{-45^\circ}\ \Omega$$
- Cả khung đỏ được thay bằng **một trở kháng** $12{,}5-j12{,}5$ Ω.
- Để ý: tải $Z_B$ có tính **cảm** (phần ảo dương), nhưng nhìn qua dây $\lambda/4$ lại thấy tính **dung** (phần ảo âm). Dây $\lambda/4$ đảo cả độ lớn lẫn dấu phần ảo.

**Bước 3: tại A có hai nhánh (khung xanh lá).**
- $R_A$ và "khung đỏ" cùng nối giữa hai dây tại A, nên chúng **cùng điện áp $V_A$**. Đó là mắc song song.
- Song song thì **dòng cộng lại**. Dẫn nạp $Y=I/V$ là dòng trên mỗi volt, nên cộng được:
$$\frac{1}{12{,}5-j12{,}5}=0{,}04+j0{,}04\ \text{S},\qquad Y_A=\frac1{25}+(0{,}04+j0{,}04)=0{,}08+j0{,}04\ \text{S}$$
$$Z_A=\frac{1}{0{,}08+j0{,}04}=\mathbf{10-j5\ \Omega}=11{,}18\angle{-26{,}57^\circ}\ \Omega$$

**Bước 4: chỉ còn mạch chia áp.**
$$I_s=\frac{10\angle0^\circ}{50+(10-j5)}=\frac{10\angle0^\circ}{60{,}21\angle{-4{,}76^\circ}}=\mathbf{0{,}166\angle4{,}76^\circ\ A}$$
$$V_A=I_s\,Z_A=0{,}166\angle4{,}76^\circ\times11{,}18\angle{-26{,}57^\circ}=\mathbf{1{,}857\angle{-21{,}80^\circ}\ V}$$
- $V_A$ trễ pha so với nguồn, vì $Z_A$ có tính dung (góc âm).

Đến đây ta đã biết điện áp tại nút gần nguồn nhất. Phần còn lại là **đi ngược ra**.

## 4. Đi ngược ra tải (bước 5)

![Tính ngược từ A ra B](hinh/nhanh-re-3-tinh-nguoc.png)

**Tại A, chia dòng** (giống môn Mạch điện):
- Dòng vào $R_A$: $\dfrac{1{,}857\angle{-21{,}80^\circ}}{25}=0{,}0743\angle{-21{,}80^\circ}$ A. Cùng pha với $V_A$ vì $R_A$ thuần trở.
- Dòng vào dây: $\dfrac{V_A}{Z_{in}}=\dfrac{1{,}857\angle{-21{,}80^\circ}}{17{,}68\angle{-45^\circ}}=0{,}105\angle23{,}20^\circ$ A. Sớm pha $45^\circ$ so với $V_A$, đúng với một trở kháng có góc $-45^\circ$.
- Kiểm tra KCL ở dạng đại số: $(0{,}0690-j0{,}0276)+(0{,}0966+j0{,}0414)=0{,}1655+j0{,}0138=I_s$.

**Qua dây, từ A sang B:** **không** dùng Ohm kiểu "$V_B=V_A-IR$" được, vì dây không phải điện trở. Phải dùng công thức sóng (bước 5–6, mục 4 file 01). Tải của đoạn dây này là $Z_B$, và $\beta l=90^\circ$:
$$\Gamma_B=\frac{Z_B-Z_0}{Z_B+Z_0}=\frac{50+j100}{150+j100}=0{,}538+j0{,}308=0{,}620\angle29{,}74^\circ$$
$$V^+=\frac{V_A}{e^{j90^\circ}+\Gamma_B e^{-j90^\circ}}=\frac{V_A}{j(1-\Gamma_B)}=\frac{1{,}857\angle{-21{,}80^\circ}}{0{,}555\angle56{,}31^\circ}=3{,}348\angle{-78{,}11^\circ}\ \text{V}$$
$$V_B=V^+(1+\Gamma_B)=3{,}348\angle{-78{,}11^\circ}\times1{,}569\angle11{,}31^\circ=\mathbf{5{,}252\angle{-66{,}80^\circ}\ V}$$
Lối tắt cho dây $\lambda/4$: $V_B=-jZ_0\,I_{vào\ dây}=1\angle{-90^\circ}\times50\times0{,}105\angle23{,}20^\circ=5{,}252\angle{-66{,}80^\circ}$ V, cùng kết quả.

Dòng qua tải: $I_B=\dfrac{V_B}{Z_B}=\dfrac{5{,}252\angle{-66{,}80^\circ}}{141{,}4\angle45^\circ}=0{,}0371\angle{-111{,}80^\circ}$ A.

**Ba điều nên để ý trên hình:**
1. $|V_B|=5{,}25$ V **lớn hơn** $|V_A|=1{,}86$ V. Dây $\lambda/4$ hoạt động giống một **biến áp**.
2. Dòng ở hai đầu dây **khác nhau**: vào dây 0,105 A, tới tải chỉ 0,037 A. Điều này không vi phạm KCL, vì hai đầu một dây dài không phải cùng một nút. Pha giữa $V_A$ và $V_B$ cũng lệch $45^\circ$ chứ không phải $90^\circ$, vì trên dây có cả sóng tới lẫn sóng phản xạ cộng lại.
3. Công suất thì **bảo toàn**. Vào dây: $\tfrac12\mathrm{Re}\{V_AI^*_{dây}\}=\tfrac12(1{,}857)(0{,}105)\cos45^\circ=69{,}0$ mW. Tới tải: $\tfrac12|I_B|^2\,\mathrm{Re}\{Z_B\}=\tfrac12(0{,}0371)^2(100)=69{,}0$ mW.

**Bảng công suất** (dùng $\tfrac12|I|^2R$ hoặc $\tfrac12\mathrm{Re}\{VI^*\}$):

| Phần tử | Công suất |
|---|---:|
| $R_s$: $\tfrac12(0{,}166)^2(50)$ | 689,7 mW |
| $R_A$: $\tfrac12(1{,}857)^2/25$ | 69,0 mW |
| $Z_B$ (qua dây) | 69,0 mW |
| **Nguồn phát** $\tfrac12\mathrm{Re}\{10\cdot I_s^*\}$ | **827,6 mW** (bằng tổng ba dòng trên, lệch 0,1 do làm tròn) |

## 5. Hai đoạn dây nối tiếp (dạng HK231)

![Dạng hai đoạn dây có nhánh giữa](hinh/nhanh-re-4-hai-doan.png)

Cùng logic, chỉ có thêm một đoạn dây. Các số ①②③ là **chỗ đứng nhìn**, theo đúng thứ tự tính:
- **①** Đứng ở đầu $L_2$ nhìn về tải. $L_2=\lambda/2$ nên trở kháng lặp lại, ta thấy đúng $Z_L$.
- **②** Đứng tại nút nhìn về tải: thấy $Z_1$ **song song** với ①. Cộng dẫn nạp được $Z_j$.
- **③** Đứng ở đầu vào nhìn vào $L_1$. **Tải của đoạn $L_1$ là $Z_j$**, không phải $Z_L$. Dùng công thức $Z_{in}$ với $Z_j$ và $\beta l_1$.
- Tới nguồn: chia áp được $V_{in}$. Sau đó đi ngược ra: đoạn $L_1$ (với $\Gamma$ tính từ $Z_j$) cho $V_{nút}$, đoạn $L_2$ ($\lambda/2$) cho $V_L=-V_{nút}$.

**Lỗi hay gặp nhất:** dùng $\Gamma$ của $Z_L$ cho cả đoạn $L_1$. Mỗi đoạn dây có **tải riêng của nó**, là thứ nằm ngay phía sau nó.

## 6. Ba luật để chép lên tờ A4

1. **Dây + phía sau nó → $Z_{in}$**, nhìn từ đầu gần nguồn. Dây $\lambda/4$: $Z_0^2/Z$. Dây $\lambda/2$: giữ nguyên $Z$.
2. **Nhiều nhánh tại một nút → cộng dẫn nạp $Y$.**
3. **Đi ngược:** biết $V$ ở đầu đoạn thì $V^+=\dfrac{V_{đầu}}{e^{j\beta l}+\Gamma e^{-j\beta l}}$, với $\Gamma$ là hệ số phản xạ của **tải của chính đoạn đó**. Sau đó $V_{cuối}=V^+(1+\Gamma)$.

## 7. Câu hỏi hiểu

1. Trong ví dụ, nếu tháo $R_A$ ra thì $V_A$ bằng bao nhiêu?
2. Nếu dây dài $\lambda/2$ thay vì $\lambda/4$, tính $Z_A$, $V_A$, $V_B$.
3. Ở dạng HK231, khi đi ngược qua đoạn $L_1$, ta dùng $\Gamma$ tính từ $Z_L$ hay từ $Z_j$? Vì sao?
4. Vì sao dòng ở hai đầu dây khác nhau mà công suất lại bằng nhau?

<details><summary>Đáp án</summary>

1. Nguồn chỉ còn thấy $Z_{in}=12{,}5-j12{,}5$ Ω, nên $V_A=10\angle0^\circ\cdot\dfrac{12{,}5-j12{,}5}{62{,}5-j12{,}5}=2{,}774\angle{-33{,}69^\circ}$ V.
2. Dây $\lambda/2$ nhìn thấy đúng $Z_B$. $Z_A=25\parallel(100+j100)=21{,}95+j2{,}44$ Ω, $V_A=3{,}068\angle4{,}40^\circ$ V, $V_B=-V_A=3{,}068\angle{-175{,}60^\circ}$ V. Qua $\lambda/2$ điện áp đổi dấu, tức lệch đúng $180^\circ$.
3. Từ $Z_j$. Thứ nằm ngay sau $L_1$ là nút có $Z_1\parallel$ (phần nhìn vào $L_2$), không phải $Z_L$.
4. Điện áp và dòng cùng đổi theo vị trí: chỗ áp lớn thì dòng nhỏ, và độ lệch pha giữa chúng cũng đổi. Dây không tổn hao nên $\tfrac12\mathrm{Re}\{VI^*\}$ giữ nguyên dọc dây.
</details>

## 8. Bây giờ tự làm Question 2

Mở [file 01](01-duong-truyen.md), mục 9, Bài 1. Mạch giống hệt ví dụ trên, chỉ đổi số: $V_s=12$ V, $R_A=100$ Ω, $R_B=150$ Ω. Làm đủ các bước 1 → 5 rồi mới mở đáp số. Ý (e), thêm tụ song song ở B, làm $Z_B$ thành **tải phức**, đúng như ví dụ trên. Hãy suy luận theo luật 1: $Z_{in}$ thay đổi thế nào?

**Nguồn:** Review HK261 tr. PDF 5 (hình mạch Question 2). Slide thầy Hiếu Ch1 (`lectures/Chapter 1_...pdf`) tr. PDF 32 ($Z_{in}$). Slide đầy đủ Ch1 (`lectures/common`) tr. PDF 38–39 (dây $\lambda/4$ biến đổi trở kháng). Ví dụ số là tự đặt, đã kiểm bằng Python.
