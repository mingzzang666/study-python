# 📘 문제 설명
# 한 카페에서는 아르바이트 직원을 관리하기 위해 CafeStaff 클래스를 만들려고 합니다.
# 모든 직원에게 공통적으로 적용되는 정보와, 각 직원마다 개별적으로 관리해야 할 정보가 있습니다.
# 또한 일한 시간에 따라 급여를 계산할 수 있어야 합니다.
# ✅ 구현 요구사항
# 🔹 클래스 변수 (공통)
# hourly_pay: 시급 (기본값 12000원)
# total_staffs: 전체 직원 수
# 🔹 인스턴스 변수 (개별)
# name: 직원 이름
# branch: 근무 지점 (기본값 '홍대점')
# total_wage: 누적 급여 총액 (초기값 0)
# 🔹 메서드
# calculate_pay(hours, bonus=0)
# 일한 시간(hours)과 선택적 상여금(bonus, 기본값 0)을 합산해 급여를 계산
# 계산된 급여를 total_wage에 누적 저장

class CafeStaff:
    hourly_pay= 12000
    total_staffs= 0

    def __init__(self, name, branch='홍대점'):
        self.name = name
        self.branch = branch
        self.total_wage = 0
    def calc_wage(self, hour, bonus=0):
        caculate_pay = CafeStaff.hourly_pay * hour + bonus
        self.total_wage += caculate_pay


