# 🧾 1️⃣ 문제: Bank와 Account
# 📘 문제 설명
# 은행에서는 여러 고객의 계좌를 관리하려고 합니다.
# 각 계좌는 예금주 이름, 잔액을 가지고 있으며,
# 은행은 고객의 계좌를 추가하고, 전체 예금액을 계산할 수 있어야 합니다.
# ✅ 구현 요구사항
# 🔹 Account 클래스
# 인스턴스 변수
# owner: 예금주 이름
# balance: 잔액 (초기값 0)
# 메서드
# deposit(amount) → 잔액을 증가
# withdraw(amount) → 잔액을 감소 (단, 잔액보다 큰 금액은 출금 불가)
# 🔹 Bank 클래스
# 인스턴스 변수
# name: 은행 이름
# accounts: 계좌 목록
# 메서드
# add_account(account) → 계좌 추가
# get_total_balance() → 모든 계좌 잔액 합계 반환
# show_accounts() → 모든 예금주 이름 출력

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount}원이 입금되었습니다. 현재 잔액: {self.balance}원")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount}원이 출금되었습니다. 남은 잔액: {self.balance}원")
        else:
            print(f"잔액이 부족합니다. (현재 잔액: {self.balance}원)")


class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def get_total_balance(self):
        total = 0
        for account in self.accounts:
            total += account.balance
        return total

    def show_accounts(self):
        for account in self.accounts:
            print(account.owner)

A1 = Account("홍길동", 200000)
B1 = Bank("하나")
A1.deposit(2000000)
B1.get_total_balance()
B1.add_account(A1)
B1.show_accounts()
