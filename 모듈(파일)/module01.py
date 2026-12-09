"""
# 달력
import calendar

# 2026년 전체 달력

calendar.prcal(2025)
calendar.prmonth(2026, 11)

# 2026년 11월  달력

calendar.prmonth(2026,11)

# 날짜와 시간 - datetime, date
# from datetime import datetime  # from 모듈이름 import 모듈이름
from datetime import date  # from 모듈이름 import 모듈이름
from datetime import datetime
# now = datetime.now()
# print(now)
now=datetime.now()
today=date.today()
print(f"지금: {now}")
print("오늘:" ,today)

# 10.9일 한글날 출력
from datetime import date
the_day=date(2026,10,9)
print("한글날:", the_day)
"""
# 날짜 차이계산
from datetime import date
the_day=date(2026,12,25)
today=date.today()
date_diff=the_day - today
print(f"크리스마스까지 {date_diff.days}일 남았습니다")

