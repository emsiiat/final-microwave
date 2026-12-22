"""Review Question 3(c): Net_G by L, C and Net_D by line + open stub at 3 GHz. Same drawing as HK253 C3.
Numbers are checked in check_review.py. Output: hinh/review-q3.png"""
from amp import P
from fig_hk253_c3 import ve

ve((P(0.460, -142), P(0.108, 27), P(3.850, 31.5), P(0.275, -86.5)), 3e9, "Nguồn\n50 Ω", "$R_L$ = 50 Ω", "review-q3.png",
   nhan_stub=(0.06, 0.09, "left"))
