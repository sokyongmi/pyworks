# 연산자 - 대입 , 산출, 비교
# 산출 연산자
'''
a=7
b=2
print(a+b, a-b, a*b, a/b)
print(a//b)   # 몫 3
print(a%b)    # 나머지 1
print(a**b)   # 거듭제급 49

# 복합대입연산자 (+=, -=, /=, *=)
# 현재 count에 1을 더하시오
count=10
count +=1   # count = count+1
count *=10  # count = count*10
count /=10  # count = count/10

print("count=", count)

# 실습 8-1
bread= 30
person=4

print(f"한 사람당 {bread//person}개씩 가져갈 수 있습니다")
print(f"나머지는  {bread%person}개 입니다")
'''
# 비교 연산자 (> , >=, <, <=, ==, !=)
x=3
y=-2

print(x > y)
print(x < y)
print(x == y)
print(x != y)


# 논리 연산자 - 비교 구분이 2개 이상일 때 and, or, not
'''
and - 2개 조건이 모두 참일 때 참
or - 2개 조건중 하나이상 참일 때 참
not - 조건의 반대 (not True -> False)
'''

result1= (x>y) and (x<0)

result2= (x>y) or (x==y)

result3 = not ((x>y) or (x==y))
print(f"결과1은 {result1}입니다")
print(f"결과2는 {result2}입니다")
print(f"결과3은 {result3}입니다")

# 문자 더하기(연결 연산자)
str1="안녕"
str2="하세요"
print(str1+str2)

# str() - 숫자를 문자로 바꿔주는 함수
frult = "사과"
count=4
print(frult+ "의 개수 : " + str(count) +"개")

str4=4
str5=str(4)
str6=str5*1

print(str4 == str5)
print(str5 == str6)

'''
# a b 5 -> 기계어 번역
숫자 -> 기계어(2진수,)
순차 구조 (위에서 아래로 한 줄씩 번역)
선택 구조 (choice structure)  - if문()
반복 구조 (Repetetion structure)
'''

