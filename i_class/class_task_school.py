# 📘 문제 설명
# 학교에서는 여러 학생의 정보를 관리하려고 합니다.
# 각 학생의 이름과 점수를 기록하고, 학교 전체 평균 점수를 계산하는 프로그램을 만드세요.
# ✅ 구현 요구사항
# 🔹 Student 클래스
# 인스턴스 변수
# name: 학생 이름
# score: 점수 (초기값 0)
# 메서드
# update_score(score) → 학생의 점수를 갱신
# 🔹 School 클래스
# 인스턴스 변수
# name: 학교 이름
# students: 학생 목록 (리스트로 관리)
# 메서드
# add_student(student) → 학생을 등록
# get_average() → 등록된 모든 학생의 평균 점수 계산
# show_students() → 모든 학생의 이름 출력

class Student:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def update_score(self, score):
        self.score = score

class School:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_average(self):
        total_score = 0
        for student in self.students:
            total_score += student.score
        return total_score / len(self.students)


    def show_students(self):
        for student in self.students:
            print(student.name)



# 실행 예시
s1 = Student("민수")
s2 = Student("지수")

school = School("하늘고")

school.add_student(s1)
school.add_student(s2)

s1.update_score(85)
s2.update_score(95)

print(school.get_average())
school.show_students()