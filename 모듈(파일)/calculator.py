# calculator.py 모듈

def add(x,y): #덧셈
    return x+y

def sub(x,y):#뺄셈
    return x-y

def mul(x,y):#곱셈
    return x*y

def div(x,y):#나눗셈
    if y == 0:
        return "0으로 나눌 수 없습니다"
    return x/y
