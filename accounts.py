ACCOUNTS = {
    "1010": {"name": "현금", "category": "자산", "normal": "D", "is_cash": True},
    "3010": {"name": "자본금", "category": "자본", "normal": "C"},
    "4010": {"name": "매출", "category": "수익", "normal": "C"},
    "5010": {"name": "급여", "category": "비용", "normal": "D"},
    "1030": {"name": "외상매출금", "category": "자산", "normal": "D"},
    "1200": {"name": "비품", "category": "자산", "normal": "D"},
}

for code, info in ACCOUNTS.items():
    print(code, info["category"], info["name"])
    