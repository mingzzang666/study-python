# 📘 문제 설명
# 배달 대행 업체에서 라이더 정보를 관리하려고 합니다.
# 라이더의 이름, 지역, 근무 횟수, 누적 수익을 관리할 수 있어야 합니다.
# ✅ 구현 요구사항
# 클래스 변수
# pay_per_delivery: 배달 1건당 수익 (기본값 5000원)
# total_riders: 전체 라이더 수
# 인스턴스 변수
# name: 라이더 이름
# region: 담당 지역 (기본값 '서울')
# total_income: 누적 수익 (초기값 0)
# 메서드
# deliveries(count, tip=0)
# → count * pay_per_delivery + tip을 계산해 total_income에 누적

class Delivery:
    pay_per_delivery = 5000
    total_riders = 0

    def __init__(self, name, region = '서울'):
        self.name = name
        self.region = region
        self.total_income = 0
        Delivery.total_riders += 1

    def deliveries(self, count, tip=0):
        deliveries = count * Delivery.pay_per_delivery + tip
        self.total_income += deliveries