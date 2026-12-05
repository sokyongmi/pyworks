
from tkinter import *

def click():
   # print("버튼이 눌렸습니다")
    lbl.config(text="안녕하세요")
root=Tk()

root.title("버튼 이벤트")
root.geometry("250x150")
Button(root, text="확인", command=click).pack(padx=20, pady=20)
lbl=Label(root, text="") # 결과를 표시할 빈 라벨
lbl.pack()

root.mainloop()