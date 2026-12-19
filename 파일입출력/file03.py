with open("output/file3.txt","w",encoding="utf-8") as f:
    f.write("Hello!! World \n")
    f.write("안녕하세요?\n")
    f.write("python을 배워보자\n")
    f.write("250\n")

with open("output/file3.txt","r",encoding="utf-8") as f:    
    print(f.read())


