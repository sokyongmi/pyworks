# 하루 물 마시기 목표는 8잔이에요.
goal_cups = 8

# 지금까지 마신 잔 수를 0으로 시작해요.
cups_drank = 0

# 9시부터 17시까지 반복해요.
for hour in range(9, 15):
    # 물 한 잔을 마셨으니 잔 수를 1 올려요.
    cups_drank = cups_drank + 1

    # 몇 시에 몇 잔째를 마셨는지 보여 줘요.
    print(f"{hour}시: {cups_drank}잔째 마셨어요.")

# 목표 잔 수와 비교해서 결과를 알려 줘요.
if cups_drank >= goal_cups:
    print("목표 달성!")
else:
    print("아직 목표에 도달하지 못했어요.")
