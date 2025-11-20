# 🐍 Python 기초 정리

## 📘 Python이란?
> 컴퓨터와 소통하기 위한 프로그래밍 언어이며,  
> 문법이 간결하고 생산성이 높아 많은 분야에서 사용된다.

**✔ 사용 분야**
- GUI 개발
- 웹 개발
- 데이터 분석
- 머신러닝 & AI

---

## 📦 일반 프로그램 vs Python 프로그램

### 🖥 일반 프로그램
```
프로그램 → OS → 하드웨어
```
- 이식성이 좋지 않다.

### 🐍 Python 프로그램
```
프로그램 → PVM → OS → 하드웨어
```
- Python은 이식성이 좋다.

---

## 🔤 변수와 자료형

### 📌 변수(Variable)
저장공간. 예:
```python
x = 10
```

### 📌 자료형(Type) — 동적 타이핑
| 자료형 | 예시 |
|-------|------|
| int | 0, 10, -20 |
| float | 0.5, -3.14 |
| str | "Python", 'A' |
| list | [1, 2, 3] |
| tuple | (1, 2), (1,) |
| dict | {"key": "value"} |
| set | {1, 2, 3} |
| bool | True / False |

---

## 📝 변수명 규칙 & 표기법

### 변수명 규칙
- 문자로 시작  
- 특수문자 X (`_`만 가능)  
- 공백 X  
- 소문자 권장  
- 의미 있는 단어 사용

### 표기법
| 방식 | 설명 | 예 |
|------|------|----|
| PascalCase | 클래스명 | `StudentInfo` |
| camelCase | 자바에서 주로 사용 | `studentAge` |
| snake_case | 파이썬 변수/함수 | `user_name` |
| kebab-case | HTML/CSS | `menu-item` |

---

## 🔡 서식문자 & 형변환

### 서식문자
```python
"%d" % 10
"%f" % 3.14
"%s" % "Python"
```

### 형변환
- int(), float(), str(), bool()
- bin(), oct(), hex()

---

## ➗ 연산자 정리

### 1) 산술 연산자
| 연산자 | 의미 |
|--------|------|
| + | 더하기 |
| - | 빼기 |
| * | 곱하기 |
| / | 나누기 |
| ** | 제곱 |
| // | 몫 |
| % | 나머지 |

### 2) 대입 연산자
```python
data += 10   # data = data + 10
```

### 3) 비교 연산자
==, !=, >, <, >=, <=

### 4) 논리 연산자
and, or, not

### 5) 멤버 연산자
```python
2 in [1,2,3]
"a" in "abc"
```

### 6) 식별 연산자 (is)
주소 비교
```python
a is b
```
---
## 🔁 제어문(Control Statement)

### 조건문(if)
```python
if 조건:
    실행문
elif 조건:
    실행문
else:
    실행문
```
### 반복문
#### for
```python
for i in range(start, end, step):
     실행
```
#### while
```python
while 조건:
    실행
```
---
## 📚 리스트(list)

### 선언
```python
datas = [1,2,3]
datas = [0] * 5
datas = list(range(1,6))
```
### 추가/삽입
```python
datas.append(4)
datas.insert(1, 1.5)
```
### 삭제
```python
datas.remove(값)
del datas[1]
datas.clear()
```
### 검색
```python
datas.index(값)
```

### 수정
```python
datas[0] = 새값
```
---
## 🔒 튜플(tuple)
- immutable(불변)
```python
t = (1,2,3)
t2 = (1,)
```
---

## 🔑 딕셔너리(dict)

### 선언
```python
user = {"name": "kim", "age": 20}
```

### 추가/수정
```python
user["age"] = 21
user.update({"score": 100})
```

### 삭제
```python
del user["name"]
```

---

## 🧩 함수(Function)

### 선언
```python
def 함수명(매개변수):
    실행문
    return 값
```

### 목적
>- 재사용  
>- 코드 간결화  

---

## 📦 모듈 & 패키지

### 모듈
```python
import 모듈명
from 모듈명 import 함수
```

### 패키지
- 폴더로 관리
- `__init__.py`가 있으면 패키지로 인식

---
