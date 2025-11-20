# 📘 문제 설명
# 택시 회사는 운전기사의 운행 거리와 수입을 기록하려고 합니다.
# 모든 기사에게 공통 요금(1km당 금액)이 적용되며, 각 기사별 누적 수입을 관리합니다.
# ✅ 구현 요구사항
# 클래스 변수
# fare_per_km: 1km당 요금 (기본값 1200원)
# total_drivers: 전체 기사 수
# 인스턴스 변수
# name: 기사 이름
# region: 운행 지역 (기본값 '서울')
# total_income: 누적 수입 (초기값 0)
# 메서드
# drive(distance, tip=0) → distance * fare_per_km + tip 을 total_income에 누적

class TaxiDriver:
    fare_per_km = 1200
    total_drivers = 0

    def __init__(self, name, region = '서울'):
        self.name = name
        self.region = region
        self.total_income = 0
        TaxiDriver.total_drivers += 1

    def drive(self, distance, tip = 0):
        self.total_income += TaxiDriver.fare_per_km * distance + tip

tm1 = TaxiDriver('철수')
tm1.drive(distance = 10)
print(tm1.total_income)


# 🔹 TaxiCompany 클래스
# 인스턴스 변수
# name: 회사 이름
# drivers: 등록된 기사 목록 (리스트로 관리)
# company_income: 회사 총 수입 (초기값 0)
# 메서드
# add_driver(driver) → 운전기사 객체를 drivers 목록에 추가
# calculate_total_income() → 모든 기사들의 total_income 합계를 계산해 company_income에 저장
# show_drivers() → 등록된 모든 기사의 이름 출력
from lib2to3.pgen2 import driver


class TaxiCompany:
    def __init__(self, name):
        self.name = name
        self.drivers = []
        self.company_income = 0

    def add_driver(self, driver):
        self.drivers.append(driver)

    def calculate_total_income(self):
        total_income = 0
        for driver in self.drivers:
            total_income += driver.total_income
        self.company_income = total_income

    def show_drivers(self):
        for driver in self.drivers:
            print(driver.name)


c1 = TaxiCompany("서울택시")
d1 = TaxiDriver("철수")
d2 = TaxiDriver("영희", "부산")

c1.add_driver(d1)
c1.add_driver(d2)

d1.drive(10)
d2.drive(8, 5000)

c1.calculate_total_income()
print(c1.company_income)
c1.show_drivers()
