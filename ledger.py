from accounts import ACCOUNTS
from journal import JOURNAL

def pad(text, width):
    # 한글=2칸, 영어/공백=1칸으로 실제 폭 계산
    return text + " " * (width - len(text.encode("euc-kr")))

def print_ledger(target_code):
    info = ACCOUNTS[target_code]
    balance = 0
    print(f"\n=== 계정별 원장: {info['name']}({target_code}) ===")
    for entry in JOURNAL:
        for code, side, amt in entry["lines"]:
            if code != target_code:
                continue
            if side == info["normal"]:
                balance += amt
            else:
                balance -= amt
            label = "차변" if side == "D" else "대변"
            print(f"{entry['date']} | {pad(entry['desc'], 14)} | {label} {amt:>10,}원 | 잔액 {balance:>10,}원")

def print_trial_balance():
    totals = {}
    for entry in JOURNAL:
        for code, side, amt in entry["lines"]:
            if code not in totals:
                totals[code] = [0, 0]
            if side == "D":
                totals[code][0] += amt
            else:
                totals[code][1] += amt

    print("\n=== 합계시산표 ===")
    total_d = total_c = 0
    for code, (d, c) in totals.items():
        total_d += d
        total_c += c
        print(f"{pad(ACCOUNTS[code]['name'], 8)} | 차변 {d:>10,}원 | 대변 {c:>10,}원")
    print(f"{pad('합계', 8)} | 차변 {total_d:>10,}원 | 대변 {total_c:>10,}원  (일치? {total_d == total_c})")

print_ledger("1010")
print_trial_balance()
