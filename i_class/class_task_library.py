# 📘 문제 설명
# 도서관에서는 회원별로 대출 도서 수와 연체료를 관리하려고 합니다.
# ✅ 구현 요구사항
# 클래스 변수
# late_fee_per_day: 하루 연체료 (기본값 500원)
# total_members: 전체 회원 수
# 인스턴스 변수
# name: 회원 이름
# borrowed_books: 대출한 책 수 (초기값 0)
# late_fee: 누적 연체료 (초기값 0)
# 메서드
# borrow_book(count=1) → 대출 도서 수 증가
# return_book(late_days=0) → 연체일수 × 연체료 계산 후 late_fee에 누적

class Library:
    late_fee_per_day = 500
    total_members = 0

    def __init__(self, name):
        self.name = name
        self.borrowed_books = 0
        self.late_fee = 0

    def borrow_book(self, count = 1):
        self.borrowed_books += count
    def return_book(self, late_days = 0):
        self.late_fee += late_days * Library.late_fee_per_day


m1 = Library('민호')
m1.borrow_book(5)
m1.return_book(5)
print(m1.late_fee)
