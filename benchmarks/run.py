"""7 bảng phân tích census abstract arXiv:2612.45377."""
from fractions import Fraction

import poderua_lab as P


def pct(x: Fraction) -> str:
    return f"{float(x) * 100:.2f}%"


def main() -> None:
    print("== 1. Độ trễ: 1,17 -> 0,22 s/lượt; episode thành công 0,6 vs 4,1 s ==")
    print(f"speedup/lượt {P.latency_speedup()} = {float(P.latency_speedup()):.3f}x, "
          f"cắt {pct(P.latency_cut())}")
    print(f"speedup/episode {P.episode_speedup()} = {float(P.episode_speedup()):.3f}x, "
          f"cắt {pct(1 - P.EPISODE_PODERUA / P.EPISODE_VLA)}")
    print(f"lượt/episode thành công hàm ý: {P.implied_turns_per_success()} "
          f"= {float(P.implied_turns_per_success()):.3f}")
    print(f"ngân sách lượt trước khi vượt 4,1s: sau tăng tốc "
          f"{float(P.turn_budget(P.LATENCY_AFTER)):.2f}, trước "
          f"{float(P.turn_budget(P.LATENCY_BEFORE)):.2f}")
    print(f"3 can thiệp chia đều theo nhân: mỗi cái {P.equal_split_factor():.3f}x "
          f"(abstract chỉ cho tích)")

    print("\n== 2. LIBERO 90,2% -> LIBERO-PRO 58,7% (baseline <= 50,0%) ==")
    print(f"rơi {float(P.LIBERO-P.LIBERO_PRO)*100:.1f} điểm phần trăm; retention {P.retention()} "
          f"= {pct(P.retention())}; thất bại nhân {P.failure_multiplier()} "
          f"= {float(P.failure_multiplier()):.3f}x")
    print(f"OR thành công LIBERO vs PRO: {float(P.odds(P.LIBERO) / P.odds(P.LIBERO_PRO)):.3f}")
    print(f"chênh tuyệt đối vs baseline tốt nhất: >= {float(P.LIBERO_PRO-P.PRO_BASELINE_MAX)*100:.1f} điểm phần trăm")
    print(f"nhưng retention tương đối của baseline cao hơn PodeRUA nếu điểm "
          f"LIBERO của nó < {pct(P.baseline_retention_threshold())} (khi PRO = 50,0%)")

    print("\n== 3. RoboDojo 30,1% vs pi_0.5 6,9% ==")
    print(f"chênh {float(P.ROBODOJO-P.ROBODOJO_PI)*100:.1f} điểm phần trăm; tỉ lệ "
          f"{P.ROBODOJO / P.ROBODOJO_PI} = {float(P.ROBODOJO / P.ROBODOJO_PI):.3f}x; "
          f"OR {float(P.odds(P.ROBODOJO) / P.odds(P.ROBODOJO_PI)):.3f}")
    print(f"thất bại {pct(1 - P.ROBODOJO)} vs {pct(1 - P.ROBODOJO_PI)}: "
          f"cả hai đều thất bại đa số")

    print("\n== 4. Franka thật 84,4% trên 3 task: pháp y mẫu số ==")
    for k, n in P.smallest_denominators(844):
        lo, hi = P.wilson(k, n)
        print(f"  {k}/{n} = {100 * k / n:.3f}%  Wilson95 [{lo * 100:.1f}%; {hi * 100:.1f}%]")
    print("abstract không nêu số trial hay phân phối theo 3 task")

    print("\n== 5. Pháp y mẫu số mọi tỉ lệ trong abstract ==")
    for name, tenths in [("LIBERO 90,2", 902), ("LIBERO-PRO 58,7", 587),
                         ("RoboDojo 30,1", 301), ("pi_0.5 6,9", 69),
                         ("Franka 84,4", 844)]:
        print(f"  {name}%: (k,n) nhỏ nhất {P.smallest_denominators(tenths)}")

    print("\n== 6. Census cấu trúc ==")
    print(f"{P.TASKS} task (abstract không nói 82 gồm những suite nào, "
          f"trọng số theo task hay episode)")
    print(f"{P.PRIMITIVES} primitive / {P.MODULES} module: trung bình "
          f"{P.PRIMITIVES // P.MODULES}/module, {P.primitive_compositions()} "
          f"cách chia khả thi mỗi module >= 1")
    print(f"model {P.PARAMS_B}B lượng tử 8-bit ~ {P.PARAMS_B} GB trọng số "
          f"(đồ chơi 1 byte/tham số, chưa tính overhead)")

    print("\n== 7. Đồ chơi chi phí kỳ vọng mỗi thành công (mọi attempt 0,6s) ==")
    for name, p in [("LIBERO", P.LIBERO), ("LIBERO-PRO", P.LIBERO_PRO),
                    ("RoboDojo", P.ROBODOJO), ("Franka", P.FRANKA)]:
        print(f"  {name}: {float(P.expected_time_per_success(p)):.3f} s/thành công")
    print("abstract chỉ cho inference của episode THÀNH CÔNG; episode thất "
          "bại tốn bao nhiêu không nêu")


if __name__ == "__main__":
    main()
