# 📘 문제 설명
# 레스토랑에서는 여러 메뉴의 가격과 주문 수를 관리합니다.
# 각 메뉴는 이름, 가격, 판매 개수를 가지고 있으며,
# 레스토랑은 메뉴를 등록하고 전체 매출을 계산합니다.
# ✅ 구현 요구사항
# 🔹 Menu 클래스
# name: 메뉴 이름
# price: 단가
# sold: 판매 수량 (기본값 0)
# sell(count) → 판매 수량 증가
# 🔹 Restaurant 클래스
# name: 레스토랑 이름
# menus: 등록된 메뉴 리스트
# add_menu(menu) → 메뉴 등록
# get_total_sales() → 전체 매출 계산
# show_menus() → 메뉴 이름 출력

class Menu:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.sold = 0

    def sell(self, count):
        self.sold += count


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menus = []

    def add_menu(self, menu):
        self.menus.append(menu)

    def get_total_sales(self):
        total = 0
        for menu in self.menus:
            total += menu.price * menu.sold
        return total

    def show_menus(self):
        print(f"[{self.name}] 등록된 메뉴 목록:")
        for menu in self.menus:
            print(f"- {menu.name} (가격: {menu.price}원, 판매: {menu.sold}개)")




# 실행 예시
m1 = Menu("햄버거", 5000)
m2 = Menu("감자튀김", 2000)
m3 = Menu("콜라", 1500)

r1 = Restaurant("맥스버거")

r1.add_menu(m1)
r1.add_menu(m2)
r1.add_menu(m3)

m1.sell(3)
m2.sell(5)
m3.sell(4)

print("총 매출:", r1.get_total_sales(), "원")
r1.show_menus()