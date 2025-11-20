# 📘 문제 설명
# 우주 비행 센터는 여러 우주선을 관리합니다.
# 각 우주선은 임무를 수행하며 연료를 소비합니다.
# 연료는 1회 비행 시마다 일정량이 줄어듭니다.
# ✅ 구현 요구사항
# Spaceship 클래스
# name: 우주선 이름
# fuel: 남은 연료량 (기본값 1000)
# fly(distance) → 비행 거리만큼 연료 소모 (1km당 10 단위 소모)
# SpaceCenter 클래스
# name: 센터 이름
# ships: 우주선 리스트
# add_ship(ship) → 우주선 등록
# get_total_fuel() → 모든 우주선의 남은 연료 총합
# show_ships() → 모든 우주선 이름 출력

class Spaceship:
    def __init__(self, name):
        self.name = name
        self.fuel = 1000

    def fly(self, distance):
        self.fuel -= distance * 10

class SpaceCenter:
    def __init__(self, name):
        self.name = name
        self.ships = []

    def add_ship(self, ship):
        self.ships.append(ship)

    def get_total_fuel(self):
        total_fuel = 0
        for ship in self.ships:
            total_fuel += ship.fuel
        return total_fuel

    def show_fuel(self):
        for ship in self.ships:
            print(ship.name)

ship1 = Spaceship("Ship1")
ship2 = Spaceship("Ship2")
ship2.fly(5)

center1 = SpaceCenter("우주센터")
center1.add_ship(ship1)
center1.add_ship(ship2)
print(center1.get_total_fuel())
center1.show_fuel()

