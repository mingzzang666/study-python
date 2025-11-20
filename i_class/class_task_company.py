# 📘 문제 설명
# 한 회사에서는 직원의 월급 정보를 관리하려고 합니다.
# 직원은 이름과 직급에 따라 월급이 다르고, 회사는 전체 급여 총액을 계산합니다.
# ✅ 구현 요구사항
# 🔹 Employee 클래스
# 인스턴스 변수
# name: 이름
# position: 직급 (기본값 '사원')
# salary: 급여 (기본값 0)
# 메서드
# set_salary(amount) → 급여 설정
# 🔹 Company 클래스
# 인스턴스 변수
# name: 회사 이름
# employees: 직원 목록
# total_salary: 총 급여 합계 (초기값 0)
# 메서드
# add_employee(emp) → 직원 등록
# calculate_total_salary() → 모든 직원 급여 합계 계산
# show_employees() → 모든 직원 이름 출력

class Employee:
    def __init__(self, name, position = '사원'):
        self.name = name
        self.position = position
        self.salary = 0

    def set_salary(self, amount):
        self.salary = amount


class Company:
    def __init__(self, name):
        self.name = name
        self.employees = []
        self.total_salary = 0

    def add_employee(self, employee):
        self.employees.append(employee)


    def calculate_total_salary(self):
        total_salary = 0
        for employee in self.employees:
            total_salary += employee.salary
            self.total_salary = total_salary

    def show_employees(self):
        for employee in self.employees:
            print(employee.name)


e1 = Employee('김아무개', '대리')
e2 = Employee('박아무개', '과장')

e1.set_salary(3000000)
e2.set_salary(4000000)

c1 = Company('쿨리마켓')

c1.add_employee(e1)
c1.add_employee(e2)

c1.calculate_total_salary()

print("전체 급여 총액:", c1.total_salary)
c1.show_employees()


