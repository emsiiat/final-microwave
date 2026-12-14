# 00 · Công cụ toán dùng suốt môn học

> Đọc khoảng 20 phút. Mọi câu trong đề đều dùng các phép dưới đây. Nếu đã quen số phức, chỉ cần làm phần **Tự kiểm** ở cuối bài.

## 1. Số phức: hai cách viết cùng một số

Một số phức là **một mũi tên** trên mặt phẳng: trục ngang là phần thực, trục đứng là phần ảo, với $j^2=-1$.

| Dạng | Viết | Dùng khi |
|---|---|---|
| Đại số | $a + jb$ | **cộng, trừ** (cộng riêng phần thực, riêng phần ảo) |
| Cực (phasor) | $A\angle\theta = A e^{j\theta}$ | **nhân, chia** (nhân/chia độ lớn, cộng/trừ góc) |

Đổi qua lại:
$$A=\sqrt{a^2+b^2},\quad \theta=\arctan\frac{b}{a}\ (\text{xem góc phần tư}),\qquad a=A\cos\theta,\ b=A\sin\theta$$

- **Ví dụ:** $3+j4 = 5\angle 53{,}13^\circ$. Nhân $(3+j4)(1-j)=7+j$. Kiểm bằng dạng cực: $5\angle53{,}13^\circ\times\sqrt2\angle{-45^\circ}=7{,}07\angle 8{,}13^\circ$, khớp với $7+j$.
- **Liên hợp** $z^* $: đổi dấu phần ảo (hoặc đổi dấu góc). Dùng trong công suất $\tfrac12\mathrm{Re}\{VI^*\}$ và trong phối hợp liên hợp $\Gamma_{MS}=\Gamma_{in}^*$ ở chương 4.
- **Chia cho số phức:** $\dfrac{1}{3+j4}=\dfrac{3-j4}{25}=0{,}12-j0{,}16$.
- **Ba số hay gặp:** $e^{j90^\circ}=j$, $\;e^{-j90^\circ}=-j$, $\;e^{j180^\circ}=-1$.

**Máy tính:** chuyển máy sang chế độ số phức (CMPLX) và tập nhập dạng $A\angle\theta$ ngay từ bây giờ. Phòng thi không đủ thời gian để tính tay.

## 2. Phasor: gói một sóng sin vào một số phức

$$v(t)=V_m\cos(\omega t+\varphi)\quad\Longleftrightarrow\quad \tilde V = V_m\angle\varphi$$

- Ta bỏ $\cos(\omega t)$ vì mọi điện áp trong mạch dao động cùng tần số. Chỉ cần nhớ **biên độ** và **pha**.
- Môn này dùng **biên độ đỉnh** (peak). Vì thế công suất trung bình có hệ số ½:
$$\boxed{P=\tfrac12\mathrm{Re}\{\tilde V\tilde I^*\}=\frac{|\tilde V|^2}{2R}\ \text{(trên điện trở R)}}$$
- Nếu đề cho giá trị hiệu dụng (RMS) thì bỏ hệ số ½. Đề thường ghi rõ "peak" hoặc cho sẵn công thức có ½, như Ex1.4(c).

## 3. Bước sóng và độ dài điện

- $\lambda = v_p/f$. Trong chân không $v_p=c=3\times10^8$ m/s. Trong điện môi $v_p=c/\sqrt{\varepsilon_r}$.
- **Độ dài điện** là chiều dài dây quy ra góc:
$$\boxed{\beta l = 2\pi\frac{l}{\lambda}\ \text{rad} = 360^\circ\cdot\frac{l}{\lambda}}$$
- Ví dụ: $l=0{,}15\lambda\Rightarrow\beta l=54^\circ$. $\;l=\lambda/4\Rightarrow 90^\circ$. $\;l=\lambda/2\Rightarrow180^\circ$.
- **Mẹo:** **trở kháng** trên dây lặp lại sau mỗi $\lambda/2$, còn **điện áp** chỉ lặp lại sau mỗi $\lambda$. Mỗi đoạn $\lambda/2$, điện áp đổi dấu.
  - Dây $1{,}35\lambda$ giống hệt dây $0{,}35\lambda$, cả về $Z_{in}$ lẫn pha điện áp, vì chỉ bớt đi đúng $1\lambda$.
  - Dây $0{,}5\lambda$ cho $Z_{in}=Z_L$, nhưng $V_L=-V_{in}$.

## 4. Chuẩn hóa theo $Z_0$

$$z=\frac{Z}{Z_0},\qquad y=\frac1z=\frac{Y}{Y_0}=Y\cdot Z_0$$

- Ví dụ: $Z_L=100+j50$ trên dây 50 Ω cho $z_L=2+j1$.
- Đồ thị Smith luôn làm việc với $z$ và $y$ chuẩn hóa. Đọc xong nhớ **nhân lại với $Z_0$**.

## 5. Decibel (dB) và dBm

| Đại lượng | Công thức | Nhớ nhanh |
|---|---|---|
| Tỉ số công suất | $10\log_{10}(P_2/P_1)$ | +3 dB ≈ ×2, +10 dB = ×10 |
| Tỉ số biên độ ($\vert{}\Gamma\vert{}$, $\vert{}S_{21}\vert{}$…) | $20\log_{10}\vert{}x\vert{}$ | vì công suất ∝ biên độ² |
| Mức công suất tuyệt đối | $P[\mathrm{dBm}]=10\log_{10}\dfrac{P}{1\,\mathrm{mW}}$ | 0 dBm = 1 mW, 30 dBm = 1 W |

- Ví dụ: $|S_{21}|=3{,}85\Rightarrow 20\log 3{,}85 = 11{,}71$ dB. $\;|S_{11}|=-10$ dB $\Rightarrow|\Gamma|=10^{-0{,}5}=0{,}316$, tức 10% công suất bị phản xạ.
- Không cộng trực tiếp hai giá trị dBm. Phải đổi về mW, cộng, rồi đổi lại.

## Tự kiểm (đáp số ở dưới)

1. Đổi $100+j50$ sang dạng cực.
2. Đổi $0{,}6\angle{-130^\circ}$ sang dạng đại số.
3. Dây dài $1{,}35\lambda$. Tính $\beta l$ và góc tương đương trong $[0^\circ,360^\circ)$.
4. Đổi 0,25 mW và 2 mW sang dBm.
5. Hiểu: vì sao công thức công suất có ½ khi dùng biên độ đỉnh?

<details><summary>Đáp số</summary>

1. $111{,}8\angle 26{,}57^\circ$
2. $-0{,}386 - j0{,}460$
3. $486^\circ \equiv 126^\circ$
4. $-6{,}02$ dBm và $+3{,}01$ dBm
5. Trung bình của $\cos^2$ trong một chu kỳ bằng ½, nên $P_{tb}=V_m^2/(2R)=V_{rms}^2/R$.
</details>

**Nguồn:** Slide thầy Hiếu Ch1, tr. PDF 20–21 (phasor V, I trên dây) · Slide đầy đủ Ch1 (`lectures/common`), tr. PDF 49–51 (công suất) · Slide thầy Hiếu Ch1, tr. PDF 38 (return loss, insertion loss theo dB).
