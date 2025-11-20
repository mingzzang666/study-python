# 🧮 2️⃣ 문제: Course와 Student
# 📘 문제 설명
# 한 학교에서는 수업별로 학생들의 성적을 관리하려고 합니다.
# 각 학생은 이름과 점수를 가지고 있으며,
# 각 과목은 여러 학생을 등록하고 평균 점수를 계산합니다.
# ✅ 구현 요구사항
# 🔹 Student 클래스
# name: 이름
# score: 점수 (기본값 0)
# update_score(score) → 점수 갱신
# 🔹 Course 클래스
# name: 과목명
# students: 등록 학생 리스트
# add_student(student) → 학생 추가
# get_average() → 전체 평균 점수 계산
# show_students() → 학생 이름 출력

class Student:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def update_score(self, score):
        self.score = score

class Course:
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

s1 = Student("소희")
s2 = Student("민희")
c1 = Course("기계")
c2 = Course("전자")
c1.add_student(s1)
c2.add_student(s2)

s1.update_score(70)
s2.update_score(95)
print(c1.get_average())
