'''
# 1부터 10까지 출력
for i in range(1, 11):
    print(i)

# 1부터 10까지 짝수의 합 출력 
even_sum = 0
for i in range(1, 11):
    if i % 2 == 0:
        even_sum += i
print("짝수의 합 =", even_sum)

'''
# if문
# 나이가 15세이상 이면 "관람가 등급"

age=17

if age>=15:
    print("관람가 등급")
print(f"나이는 {age}입니다")    