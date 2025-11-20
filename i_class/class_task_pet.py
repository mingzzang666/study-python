# 🐶 문제 1: PetHotel 클래스
# 📘 문제 설명
# 반려동물 호텔에서는 반려동물의 숙박 비용을 계산하려고 합니다.
# 모든 동물에게 공통적으로 적용되는 숙박 요금이 있으며,
# 각 동물마다 이름, 종류, 숙박 일수를 관리해야 합니다.
# ✅ 구현 요구사항
# 클래스 변수
# price_per_day: 하루 숙박 요금 (기본값 30000원)
# total_pets: 전체 등록된 반려동물 수
# 인스턴스 변수
# name: 반려동물 이름
# species: 동물 종류 (기본값 '강아지')
# total_cost: 누적 숙박 비용 (초기값 0)
# 메서드
# calculate_cost(days, extra_fee=0) → days * price_per_day + extra_fee 를 total_cost에 누적

class PetHotel:
    price_per_day = 30000
    total_pets = 0

    def __init__(self, name, species='강아지'):
        self.name = name
        self.species = species
        self.total_cost = 0
        PetHotel.total_pets += 1

    def calculate_cost(self, days, extra_fee=0):
        self.total_cost += PetHotel.price_per_day * days + extra_fee

pet1 = PetHotel('뭉이')
pet1.calculate_cost(3,4000)
print(pet1.total_cost)

