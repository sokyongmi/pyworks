# 입력 처리 - input(입력할 내용)
# print("이름을 입력하세요")
'''
#  name= input("이름을 입력하세요 : ") # 사용자 입력
number = int(input("숫자를 입력하세요 : "))
print(f"입력받은 숫자에 1을 더하면 {number+1}입니다")


print("="*100)
print("="*20)
# 사각형의 넓이 구하기
가로=float(input("사각형의 가로 길이 : "))
세로=float(input("사각형의 세로 길이 : "))
넓이 = 가로 * 세로
print(f"사각형 넓이는 가로({가로}) * 세로({세로}) = 넓이({넓이})입니다") 
'''

radius = float(input("원지름 몇 cm입니까?:"))
area = 3.14*radius**2
print(f"원지름이 {radius} cm인 원의 넓이는 {area} cm^2 입니다")
