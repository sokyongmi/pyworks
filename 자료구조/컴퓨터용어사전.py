import tkinter as tk


dic = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
    "CPU": "컴퓨터의 중앙처리장치",
    "함수": "특정 작업을 수행하는 코드의 집합",
    "RAM": "컴퓨터의 주기억 장치",
}


def search_word(event=None):
    word = word_entry.get().strip().upper()
    if word in dic:
        result_text.set(dic[word])
    else:
        result_text.set("사전에 없는 단어입니다.")


root = tk.Tk()
root.title("컴퓨터 용어 사전")
root.geometry("420x220")
root.resizable(False, False)

tk.Label(root, text="컴퓨터 용어 사전", font=("맑은 고딕", 18, "bold")).pack(pady=(20, 12))

search_frame = tk.Frame(root)
search_frame.pack()

word_entry = tk.Entry(search_frame, width=28, font=("맑은 고딕", 12))
word_entry.pack(side=tk.LEFT, padx=(0, 8))
word_entry.bind("<Return>", search_word)

tk.Button(search_frame, text="검색", command=search_word, font=("맑은 고딕", 10)).pack(side=tk.LEFT)

result_text = tk.StringVar(value="검색할 단어를 입력하세요.")
tk.Label(
    root,
    textvariable=result_text,
    font=("맑은 고딕", 11),
    wraplength=380,
    justify=tk.CENTER,
).pack(pady=24)

word_entry.focus_set()
root.mainloop()
