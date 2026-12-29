"""Census phân tích abstract arXiv:2612.45377 (PodeRUA), exact Fraction.

Lab không tái lập hệ gốc; nó kiểm chứng nội bộ những gì abstract tự nó
chứng minh được: tỉ lệ độ trễ, retention dưới nhiễu, khoảng cách RoboDojo,
pháp y mẫu số của các tỉ lệ phần trăm, và những gì abstract không nêu.
"""
from fractions import Fraction
import math

# --- Số liệu gốc trong abstract (Chongyu Fan và cộng sự, nộp 28/12/2026) ---
LATENCY_BEFORE = Fraction(117, 100)   # giây/lượt, trước tăng tốc
LATENCY_AFTER = Fraction(22, 100)     # giây/lượt, sau tăng tốc
EPISODE_PODERUA = Fraction(6, 10)     # giây inference / episode thành công
EPISODE_VLA = Fraction(41, 10)        # giây, pi_0.5
LIBERO = Fraction(902, 1000)
LIBERO_PRO = Fraction(587, 1000)
PRO_BASELINE_MAX = Fraction(500, 1000)  # end-to-end policies "at most 50.0%"
ROBODOJO = Fraction(301, 1000)
ROBODOJO_PI = Fraction(69, 1000)
FRANKA = Fraction(844, 1000)
TASKS = 82
FRANKA_TASKS = 3
PRIMITIVES = 9
MODULES = 3
PARAMS_B = 2


def latency_speedup() -> Fraction:
    return LATENCY_BEFORE / LATENCY_AFTER


def latency_cut() -> Fraction:
    return 1 - LATENCY_AFTER / LATENCY_BEFORE


def episode_speedup() -> Fraction:
    return EPISODE_VLA / EPISODE_PODERUA


def implied_turns_per_success() -> Fraction:
    """Số lượt/episode thành công hàm ý nếu 0,22s/lượt áp cho episode đó."""
    return EPISODE_PODERUA / LATENCY_AFTER


def turn_budget(latency: Fraction) -> Fraction:
    """Số lượt tối đa trước khi inference vượt 4,1s của VLA."""
    return EPISODE_VLA / latency


def retention() -> Fraction:
    """Tỉ lệ giữ lại tuyệt đối LIBERO -> LIBERO-PRO của PodeRUA."""
    return LIBERO_PRO / LIBERO


def failure_multiplier() -> Fraction:
    return (1 - LIBERO_PRO) / (1 - LIBERO)


def odds(p: Fraction) -> Fraction:
    return p / (1 - p)


def baseline_retention_threshold() -> Fraction:
    """Điểm LIBERO mà baseline (PRO = 50,0%) cần dưới mức này để retention
    tương đối của nó CAO hơn PodeRUA dù điểm tuyệt đối thấp hơn."""
    return PRO_BASELINE_MAX / retention()


def smallest_denominators(pct_tenths: int, limit: int = 2000, count: int = 3):
    """Các (k, n) nhỏ nhất sao cho 100*k/n làm tròn 1 chữ số thập phân
    bằng pct_tenths/10 phần trăm. Pháp y mẫu số: abstract không nêu n."""
    out = []
    for n in range(1, limit + 1):
        k = round(pct_tenths * n / 1000)
        if k < 0 or k > n:
            continue
        if round(1000 * k / n) == pct_tenths:
            out.append((k, n))
            if len(out) >= count:
                break
    return out


def wilson(k: int, n: int, z: float = 1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def equal_split_factor() -> float:
    """Nếu 3 can thiệp tăng tốc (vocab nhỏ, lượng tử 8-bit, speculative
    decoding theo template) đóng góp bằng nhau theo nhân, mỗi cái là bao
    nhiêu lần. Abstract chỉ cho tích, không cho từng thừa số."""
    return float(latency_speedup()) ** (1 / 3)


def expected_time_per_success(p: Fraction) -> Fraction:
    """Đồ chơi: mọi attempt tốn 0,6s như episode thành công, thử lại tới
    khi thành công. Abstract không cho chi phí episode thất bại."""
    return EPISODE_PODERUA / p


def primitive_compositions() -> int:
    """Số cách chia 9 primitive vào 3 module, mỗi module >= 1."""
    return math.comb(PRIMITIVES - 1, MODULES - 1)
