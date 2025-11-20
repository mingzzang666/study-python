# 🧍‍♀️ 3️⃣ 문제: Gym과 Member
# 📘 문제 설명
# 헬스장에서는 회원의 운동 시간과 총 이용 요금을 관리합니다.
# 회원은 이름과 누적 운동 시간, 총 요금을 가지며,
# 헬스장은 전체 회원의 총 운동 시간과 수입을 계산합니다.
# ✅ 구현 요구사항
# 🔹 Member 클래스
# name: 회원 이름
# total_hours: 누적 운동 시간 (기본값 0)
# total_fee: 누적 이용 요금 (기본값 0)
# exercise(hours) → 시간만큼 운동 후 요금 계산 (1시간당 8000원)
# 🔹 Gym 클래스
# name: 헬스장 이름
# members: 회원 리스트
# add_member(member) → 회원 등록
# get_total_fee() → 전체 회원 총 이용 요금 계산
# show_members() → 회원 이름 출력

class Member:
    def __init__(self, name):
        self.name = name
        self.total_hours = 0
        self.total_fee = 0


    def exercise_fee(self,hours):
        self.total_hours += hours
        self.total_fee += 8000 * hours


class Gym:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self,member):
        self.members.append(member)

    def get_total_fee(self):
        total_fee = 0
        for member in self.members:
            total_fee += member.total_fee
        return total_fee



m1 = Member('민수')
g1 = Gym('문화체육관')
g1.add_member(m1)
m1.exercise_fee(6)

print(g1.get_total_fee())
