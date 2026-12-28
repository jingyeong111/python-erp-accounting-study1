from accounts import ACCOUNTS

JOURNAL = []  # 분개장 (검증 통과한 전표들이 쌓이는 곳)

def add_entry(date, desc, lines):
    # lines = [(계정코드, "D" 또는 "C", 금액), ...]
    debit = sum(amt for _, side, amt in lines if side == "D")
    credit = sum(amt for _, side, amt in lines if side == "C")

    # 핵심 검증: 대차평균의 원리!
    if debit != credit:
        raise ValueError(f"대차 불일치! 차변 {debit:,}원 ≠ 대변 {credit:,}원")

    JOURNAL.append({"date": date, "desc": desc, "lines": lines})
    print(f"[저장 완료] {date} | {desc} ({debit:,}원)")

# 거래 1: 자본금 1,000만 원 현금 출자
add_entry("2026-12-01", "자본금 출자", [
    ("1010", "D", 10_000_000),  # 현금 증가 (차변)
    ("3010", "C", 10_000_000),  # 자본금 증가 (대변)
])

# 거래 2: 현금 매출 300만 원
add_entry("2026-12-05", "상품 현금 매출", [
    ("1010", "D", 3_000_000),   # 현금 증가 (차변)
    ("4010", "C", 3_000_000),   # 매출 증가 (대변)
])

# 거래 3: 급여 100만 원 현금 지급 (영업활동 -)
add_entry("2026-12-10", "직원 급여 지급", [
    ("5010", "D", 1_000_000),
    ("1010", "C", 1_000_000),
])

# 거래 4: 외상 매출 200만 원 (현금 안 움직임!)
add_entry("2026-12-15", "상품 외상 매출", [
    ("1030", "D", 2_000_000),
    ("4010", "C", 2_000_000),
])

# 거래 5: 노트북(비품) 150만 원 현금 구입 (투자활동 -)
add_entry("2026-12-20", "업무용 노트북 구입", [
    ("1200", "D", 1_500_000),
    ("1010", "C", 1_500_000),
])

# 분개장 출력
print("\n=== 분개장 ===")
for i, entry in enumerate(JOURNAL, 1):
    print(f"전표#{i} ({entry['date']}) {entry['desc']}")
    for code, side, amt in entry["lines"]:
        label = "차변" if side == "D" else "대변"
        print(f"   {label} | {ACCOUNTS[code]['name']} | {amt:,}원")
        