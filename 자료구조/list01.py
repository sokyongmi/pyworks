''' 리스트 
       -여러개의 데이터를 저장하는 자료구조
       -순서가 있다(0번부터 시작)

cart="라면"  # 변수
carts=["라면","달걀","토마토"] # 리스트

print(cart)
print(carts)  #['라면', '달걀', '토마토']

print(carts[0])  # 라면
print(carts[1])  # 달걀
print(carts[2])  # 토마토
print(carts[-1])  # 토마토

carts=["라면","달걀","토마토"] # 리스트
for item in carts:
    print(item)



seasons =[]  # 빈 리스트

# 요소 추가 함수 - append()

seasons.append("봄") 
seasons.append("여름")
seasons.append("가을")
seasons.append("겨울")

# 전체 요소 출력
for item in seasons:
       print(item)


# 숫자를 저장하는 리스트
floor = 9  # 변수

floors =[3,5,9] # 리스트
print(floor)

print(floors[2])  #9

# 리스트의 요소로 4를 추가
#floors.append(4) [3, 5, 9, 4]
floors.insert(1, 4) # 두번째 자리에 4를 추가, 첫번째가 0부터 시작
print(floors)

# for문 사용-전체 출력
for floor in floors:
    # print(floor)  # 아래로 순서대로 출력
    print(floor, end=' ') # 옆으로 출력, 공백 처리
'''
# 빈 리스트 생성
results=[] # 빈 리스트
results.append("가위")
results.append("바위")
results.append("보")

for result in results:
    print(result)