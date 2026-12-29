# poderua-lab

Phân tích census (exact `Fraction`, thư viện chuẩn thuần) các con số trong
abstract của arXiv:2612.45377 — *PodeRUA: Pointing and Coding Turn Small
VLMs into Robot-Use Agents* (Chongyu Fan, Gaowen Liu, Ramana Rao Kompella,
Sijia Liu, nộp 28/12/2026). Lab này **không tái lập** hệ gốc; nó kiểm chứng
nội bộ những gì abstract tự nó chứng minh được.

PodeRUA-2B là VLM 2B viết một ô Python mỗi lượt: dự đoán vị trí 2D trong
ảnh camera và offset 3D làm đối số cho 9 primitive của harness (3 module:
state manager, 3D vision solver, motion controller), không detector ngoài
hay frontier model. Dữ liệu huấn luyện cũng do code sinh từ rollout mô
phỏng offline.

## Phát hiện chính

- **Độ trễ**: 1,17 → 0,22 s/lượt là speedup 117/22 ≈ 5,32× (cắt 81,2%);
  episode thành công 0,6 s inference vs 4,1 s của π₀.₅ là 41/6 ≈ 6,83×.
  Hai con số hàm ý chỉ 30/11 ≈ 2,73 lượt cho một episode thành công điển
  hình — và ở số lượt đó, ngay cả bản chưa tăng tốc (3,19 s) cũng đã dưới
  4,1 s. Giá trị thật của tăng tốc là ngân sách lượt: từ 3,50 lên 18,64
  lượt trước khi vượt mốc VLA. Ba can thiệp (vocab nhỏ hơn, lượng tử
  8-bit, speculative decoding theo template code) chỉ được cho tích
  5,32×; chia đều theo nhân thì mỗi cái ≈ 1,75×, đóng góp từng cái không
  xác định được từ abstract. "Without sacrificing success rate" không kèm
  con số hay khoảng tin cậy.
- **Retention dưới nhiễu**: LIBERO 90,2% → LIBERO-PRO 58,7% rơi 31,5 điểm
  phần trăm, giữ 587/902 ≈ 65,08%, tỉ lệ thất bại nhân 59/14 ≈ 4,21×
  (OR thành công 6,48). So với end-to-end policy tốt nhất bị nhiễu còn tối
  đa 50,0%, chênh tuyệt đối ≥ 8,7 điểm — nhưng abstract không cho điểm
  LIBERO của baseline, nên retention *tương đối* chưa được chứng minh:
  baseline ở 50,0% trên PRO với điểm LIBERO dưới 76,83% sẽ có retention
  tương đối cao hơn PodeRUA dù điểm tuyệt đối thấp hơn.
- **RoboDojo hai tay**: 30,1% vs π₀.₅ 6,9% — chênh 23,2 điểm, gấp
  301/69 ≈ 4,36×, OR 5,81. Đồng thời cả hai đều thất bại đa số
  (69,9% và 93,1%): headline là khoảng cách tương đối trên nền tuyệt đối
  thấp.
- **Franka thật**: 84,4% trên 3 task, abstract không nêu số trial. Mẫu số
  nguyên nhỏ nhất khớp làm tròn là 27/32 (Wilson 95% [68,2%; 93,1%]),
  tiếp theo 38/45 và 54/64; phân phối theo từng task không suy ra được.
  Pháp y tương tự: 90,2% ← 37/41, 58,7% ← 27/46, 30,1% ← 22/73,
  6,9% ← 2/29 (chỉ là mẫu số khả thi nhỏ nhất, không phải mẫu số thật).
- **Census cấu trúc**: "82 tasks" không nói gồm suite nào hay trọng số
  theo task/episode; 9 primitive/3 module có 28 cách chia khả thi mỗi
  module ≥ 1 primitive; model 2B lượng tử 8-bit ≈ 2 GB trọng số (đồ chơi
  1 byte/tham số).
- **Đồ chơi chi phí**: nếu mọi attempt tốn 0,6 s như episode thành công
  thì thời gian kỳ vọng mỗi thành công là 0,67 s (LIBERO), 1,02 s
  (LIBERO-PRO), 1,99 s (RoboDojo), 0,71 s (Franka). Abstract chỉ cho
  inference của episode *thành công*; episode thất bại tốn bao nhiêu lượt
  không nêu, nên chi phí thật mỗi thành công chưa chặn được.

Abstract không nêu mẫu số trial của bất kỳ tỉ lệ nào, điểm LIBERO của
baseline, đóng góp riêng của ba can thiệp tăng tốc, hay chi phí episode
thất bại.

## Chạy

```bash
python3 -m benchmarks.run          # 7 bảng phân tích
python3 -m unittest discover -s tests -v
```

## English summary

Exact-arithmetic census of arXiv:2612.45377's abstract (PodeRUA, a 2B
code-writing robot-use agent). Latency 1.17→0.22 s/turn is a 117/22 ≈
5.32× speedup and, with 0.6 s per successful episode vs π₀.₅'s 4.1 s,
implies only 30/11 ≈ 2.73 turns per success — acceleration really buys
turn budget (3.50→18.64 turns before crossing the VLA mark). LIBERO
90.2%→LIBERO-PRO 58.7% keeps 65.08% with failures multiplying 4.21×;
the ≥8.7-point absolute lead over end-to-end policies does not prove
better relative retention (a baseline below 76.83% on LIBERO would
retain relatively more). RoboDojo 30.1% vs 6.9% is 4.36× on a
majority-failure base, and the real-Franka 84.4% has smallest feasible
denominator 27/32. Abstract-only analysis, standard library only.
