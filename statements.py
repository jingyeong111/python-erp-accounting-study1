from accounts import ACCOUNTS
from journal import JOURNAL

# 0. 모든 계정의 기말잔액 계산 (정상잔액 방향 기준)
balances = {}
for entry in JOURNAL:
    for code, side, amt in entry["lines"]:
        normal = ACCOUNTS[code]["normal"]
        balances[code] = balances.get(code, 0) + (amt if side == normal else -amt)

def sum_cat(category):
    return sum(v for code, v in balances.items() if ACCOUNTS[code]["category"] == category)

# ① 손익계산서 (Income Statement)
revenue = sum_cat("수익")
expense = sum_cat("비용")
net_income = revenue - expense

print("=== ① 손익계산서 ===")
print(f"수익       : {revenue:>12,}원")
print(f"비용       : {expense:>12,}원")
print(f"당기순이익 : {net_income:>12,}원")

# ② 자본변동표 (Statement of Changes in Equity)
paid_in = sum_cat("자본")
ending_equity = paid_in + net_income

print("\n=== ② 자본변동표 ===")
print(f"기초자본   : {0:>12,}원")
print(f"자본금 출자: {paid_in:>12,}원")
print(f"당기순이익 : {net_income:>12,}원")
print(f"기말자본   : {ending_equity:>12,}원")

# ③ 재무상태표 (Balance Sheet)
assets = sum_cat("자산")
liabilities = sum_cat("부채")

print("\n=== ③ 재무상태표 ===")
print(f"자산 합계  : {assets:>12,}원")
print(f"부채 합계  : {liabilities:>12,}원")
print(f"자본 합계  : {ending_equity:>12,}원")
print(f"자산 == 부채 + 자본 ? {assets == liabilities + ending_equity}")

# ④ 현금흐름표 (Cash Flow - 상대계정 기준 활동 분류)
cf = {"영업": 0, "투자": 0, "재무": 0}
for entry in JOURNAL:
    lines = entry["lines"]
    # 이 전표의 현금 증감(차변 +, 대변 -)
    cash_delta = sum(
        (amt if side == "D" else -amt)
        for code, side, amt in lines
        if ACCOUNTS[code].get("is_cash")
    )
    if cash_delta == 0:
        continue
    # 현금이 아닌 상대계정으로 활동 분류
    counter_cats = [
        ACCOUNTS[code]["category"]
        for code, _, _ in lines
        if not ACCOUNTS[code].get("is_cash")
    ]
    if "자본" in counter_cats or "부채" in counter_cats:
        cf["재무"] += cash_delta
    elif "수익" in counter_cats or "비용" in counter_cats:
        cf["영업"] += cash_delta
    else:
        cf["투자"] += cash_delta

total_cf = sum(cf.values())
cash_on_bs = sum(v for code, v in balances.items() if ACCOUNTS[code].get("is_cash"))

print("\n=== ④ 현금흐름표 ===")
print(f"영업활동   : {cf['영업']:>12,}원")
print(f"투자활동   : {cf['투자']:>12,}원")
print(f"재무활동   : {cf['재무']:>12,}원")
print(f"기말 현금  : {total_cf:>12,}원")
print(f"재무상태표 현금 == 현금흐름표 ? {cash_on_bs == total_cf}")