# 랜덤 모듈 임포트(random.py)
# random()-0과 1사이 실수, randint(), choice()
# 시드 설정 - 한 번 무작위로 설정

import random
"""
random.seed(11)  ## 11-아무 숫자
print(random.random())

# 1부터 10사이의 정수 (난수, 무작위)
print(random.randint(1,10))
"""
# 동전 던지기

coin=random.randint(0,1)

if coin==0:
    print("앞면")
else:
    print("뒷면")

# 리스트에서 랜덤하게 선택

fruits =["딸기","사과","배","감","포도"]

print(random.choice(fruits))

cars=["소나타","그랜저","티코","산타페","제네시스","팰리세이드"]
print(random.choice(cars))