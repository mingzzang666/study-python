# 📘 문제 설명
# 호텔은 여러 투숙객의 숙박 요금과 숙박일 수를 관리합니다.
# 각 투숙객은 이름과 숙박일 수, 숙박 요금을 가지고 있습니다.
# (하루 숙박 요금은 100000원으로 고정)
# ✅ 구현 요구사항
# 🔹 Guest 클래스
# name: 투숙객 이름
# days: 숙박일 수 (기본값 0)
# total_fee: 숙박 요금 (기본값 0)
# stay(days) → 숙박일 수 추가 및 숙박 요금 누적
# 🔹 Hotel 클래스
# name: 호텔 이름
# guests: 투숙객 리스트
# add_guest(guest) → 투숙객 등록
# get_total_fee() → 전체 숙박 요금 합계 반환
# show_guests() → 모든 투숙객 이름 출력

class Guest:
    def __init__(self, name):
        self.name = name
        self.days = 0
        self.total_fee = 0

    def stay(self, days):
        self.days += days
        self.total_fee = self.days * 100000

class Hotel:
    def __init__(self, name):
        self.name = name
        self.guests = []

    def add_guest(self, guest):
        self.guests.append(guest)

    def get_total_fee(self):
        total_fee = 0
        for guest in self.guests:
            total_fee += guest.total_fee
        return total_fee

    def show_guests(self):
        for guest in self.guests:
            print(guest.name)


g1 = Guest("지희")
g2 = Guest("민우")
h1 = Hotel("이화")

h1.add_guest(g1)
h1.add_guest(g2)

g1.stay(3)
g1.stay(2)
g2.stay(1)

h1.show_guests()
print("전체 숙박 요금 합계:", h1.get_total_fee(), "원")