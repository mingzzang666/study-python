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