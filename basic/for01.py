# 반복문 - for
# range(시작값, 종료값)
''' 
print(range(0,5))

# list()-리스트(여러개의 자료 저장)함수
print(list(range(1,10,)))


# 안녕하세요 10번 출력

for x in range(1,11,2):
    print(f"안녕하세요~~{x}")

# 숫자 1부터 10까지 출력

for y in range(1,11):
    print(y)    
   
# 숫자 1부터 10까지 홀수만 출력
for y in range(2,11,2):
    print(y)   

for y in range(1,11):
    if y//6==0:
        print(y)
print("="*20)     
'''
total=0
for i in range(1,101):
    if i%4==0:
        total = total+i
    else:
        total=total

print(total)    