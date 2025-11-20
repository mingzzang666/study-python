# 📘 문제 설명
# 주차장은 여러 차량의 주차 정보를 관리합니다.
# 각 차량은 번호판과 주차 시간을 가지고 있으며,
# 주차장은 전체 주차 요금 합계를 계산할 수 있습니다.
# (시간당 요금은 2000원으로 고정)
# ✅ 구현 요구사항
# 🔹 Car 클래스
# plate: 차량 번호
# hours: 주차 시간 (기본값 0)
# fee: 주차 요금 (기본값 0)
# park(hours) → 주차 시간 추가, 요금 계산 (hours * 2000)
# 🔹 ParkingLot 클래스
# name: 주차장 이름
# cars: 등록 차량 리스트
# add_car(car) → 차량 등록
# get_total_fee() → 전체 차량 주차 요금 합계 반환

class Car:
    def __init__(self, plate):
        self.plate = plate
        self.hours = 0
        self.fee = 0

    def park(self, hours):
        self.hours += hours
        self.fee = hours * 2000


class ParkingLot:
    def __init__(self, name):
        self.name = name
        self.cars = []

    def add_car(self, car):
        self.cars.append(car)

    def get_total_fee(self):
        total_fee = 0
        for car in self.cars:
            total_fee += car.fee
        return total_fee
    
