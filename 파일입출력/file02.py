# 파일 쓰기 : with open() as f
# f.close()를 사용하지 않는다

with open("output/file2.txt","w", encoding="utf-8") as f:
    f.write("Hello World\n")
    f.write("겨울비가 온다 !! \n")

# 파일 추가 쓰기
with open("output/file2.txt","a", encoding="utf-8") as f:
    f.write("한 줄 추가\n")
"""
# 파일 읽기
try:
    with open("output/file2.txt","r", encoding="utf-8") as f:
    print(f.read())
except FileNotFoundError:
    print("파일이 존재하지 않습니다")
"""
# 구구단 쓰기

with open("output/gugu.txt","w", encoding="utf-8") as f:
    for dan in range(2, 10):
        for i in range(1,10):
            f.write(f"{dan} x {i} = {dan*i}\n")   
        f.write('\n') # 줄 바꿈    

# 파일
# 텍스트 파일 vs 바이너리 파일(사진,음성,영상)
# w, r, a      vw, vr, va        