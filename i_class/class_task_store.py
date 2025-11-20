# 📘 문제 설명
# 편의점에서는 여러 상품의 가격과 재고를 관리하려고 합니다.
# 각 상품은 이름과 가격, 재고를 가지고 있으며,
# 매장은 전체 재고 수와 총 판매금액을 계산할 수 있어야 합니다.
# ✅ 구현 요구사항
# 🔹 Product 클래스
# 인스턴스 변수
# name: 상품명
# price: 가격
# stock: 재고량
# 메서드
# sell(quantity) → 재고 감소, 판매 금액 반환
# 🔹 Store 클래스
# 인스턴스 변수
# name: 매장 이름
# products: 상품 목록
# total_sales: 총 판매금액
# 메서드
# add_product(product) → 상품 등록
# sell_product(name, quantity) → 해당 상품 판매 및 total_sales에 누적
# show_products() → 모든 상품 이름 출력

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity):
        if quantity > self.stock:
            print(f"{self.name} 재고가 부족합니다! (남은 재고: {self.stock})")
            return 0
        self.stock -= quantity
        return self.price * quantity

class Store:
    def __init__(self, name):
        self.name = name
        self.products = []
        self.total_sales = 0

    def add_product(self, product):
        self.products.append(product)

    def sell_product(self, name, quantity):
        for product in self.products:
            if product.name == name:
                sale_amount = product.sell(quantity)
                self.total_sales += sale_amount
                if sale_amount > 0:
                    print(f"{name} {quantity}개 판매 완료! 판매 금액: {sale_amount}원")
                return
        print(f"{name} 상품을 찾을 수 없습니다.")

    def show_products(self):
        print(f"[{self.name}] 상품 목록:")
        for product in self.products:
            print(f"- {product.name} (재고: {product.stock}개, 가격: {product.price}원)")



p1 = Product("콜라", 2000, 10)
p2 = Product("사이다", 1500, 8)

store = Store("편한마트")

store.add_product(p1)
store.add_product(p2)

store.sell_product("콜라", 3)
store.sell_product("사이다", 5)
store.sell_product("환타", 2)

print("총 매출액:", store.total_sales)
store.show_products()