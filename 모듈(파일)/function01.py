"""
# 함수(function)
#  - 특정 작업을 수행하는 코드 블럭
#  - 재사용하고 프로그램을 모듈화 한다
   - 사용자 정의 함수 : def로 만든 함수

# 함수 정의
def greet(name): # name - 매개 변수
    print(f"{name}님 안녕하세요~")

# 함수 호출
greet("황석영")       # greet(우영우) : 우영우가 변수이지 이름이 아님. 이렇게 쓰면 안 됨

# return값이 있는 함수
def add(x,y):
    return x+y
result=add(10,20)
print(f"결과:{result}")

# 절대값

def myabs(x):
    if x <=0:
        return(-x)
    else:
        return(x)

value=myabs(-5.5)
value1=abs(20)
print(value) 
print(value1)   


# 두 수의 곱을 계산하는 함수
def multi(x,y):b    return x*y

x=float(input("숫자를 입력하세요"))
y=float(input("숫자를 입력하세요"))
value2=multi(x,y)
print(value2)   
print(multi(x,y))
"""

def my_abs(x):
    if x < 0:
        return -x
    else:
        return x

x=float(input("음수를 입력하세요"))
y=float(input("양수를 입력하세요"))
x=my_abs(x)
y=my_abs(y)

print(f"value1 : {x}")
print(f"value2 : {y}")