# 함수(function) - 클래스 안에서 사용하면 메서드(method)

# 함수 정의 : 호출해서 사용

def message():
    print("응원합니다")

# 두 수의 합을 구하는 함수
def add(x, y):
    return x+y

message()
print(add(10,20))

# 절차 지향 방식
color="빨강"
def drive(c):
    print(c,"자동차가 달립니다")

drive(color)  
drive("파랑")
