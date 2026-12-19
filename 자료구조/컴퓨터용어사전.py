import json
import os
import tkinter as tk
from tkinter import messagebox

# 등록한 용어를 저장할 파일 (이 프로그램과 같은 폴더에 생성됨)
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "용어사전.json")

# 기본 용어 (영문은 대문자로 통일해서 저장)
dic = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
    "CPU": "컴퓨터의 중앙처리장치",
    "함수": "특정 작업을 수행하는 코드의 집합",
    "RAM": "컴퓨터의 주기억 장치",
}


def load_dic():
    """저장된 용어 파일이 있으면 불러와서 기본 사전에 합친다."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                dic.update(json.load(f))
        except (json.JSONDecodeError, OSError):
            messagebox.showwarning("알림", "저장된 용어 파일을 읽지 못했습니다.\n기본 용어만 사용합니다.")


def save_dic():
    """현재 사전 전체를 파일에 저장한다."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(dic, f, ensure_ascii=False, indent=2)
    except OSError:
        messagebox.showerror("오류", "용어를 파일에 저장하지 못했습니다.")


def search_word(event=None):
    word = word_entry.get().strip().upper()
    if word in dic:
        result_text.set(dic[word])
    else:
        result_text.set("사전에 없는 단어입니다.")


def register_word(event=None):
    word = new_word_entry.get().strip().upper()
    desc = new_desc_entry.get().strip()

    if not word or not desc:
        messagebox.showwarning("입력 확인", "용어와 설명을 모두 입력하세요.")
        return

    if word in dic:
        if not messagebox.askyesno("덮어쓰기", f"'{word}'은(는) 이미 등록되어 있습니다.\n설명을 바꿀까요?"):
            return

    dic[word] = desc
    save_dic()
    new_word_entry.delete(0, tk.END)
    new_desc_entry.delete(0, tk.END)
    result_text.set(f"'{word}' 등록 완료!")
    new_word_entry.focus_set()


load_dic()

root = tk.Tk()
root.title("컴퓨터 용어 사전")
root.geometry("460x380")
root.resizable(False, False)

tk.Label(root, text="컴퓨터 용어 사전", font=("맑은 고딕", 18, "bold")).pack(pady=(20, 12))

# ── 검색 영역 ──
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
    wraplength=420,
    justify=tk.CENTER,
).pack(pady=20)

# ── 등록 영역 ──
register_frame = tk.LabelFrame(root, text="용어 등록", font=("맑은 고딕", 10), padx=10, pady=8)
register_frame.pack(padx=20, fill=tk.X)

tk.Label(register_frame, text="용어", font=("맑은 고딕", 10)).grid(row=0, column=0, sticky="w", pady=3)
new_word_entry = tk.Entry(register_frame, width=36, font=("맑은 고딕", 11))
new_word_entry.grid(row=0, column=1, padx=(8, 0), pady=3)

tk.Label(register_frame, text="설명", font=("맑은 고딕", 10)).grid(row=1, column=0, sticky="w", pady=3)
new_desc_entry = tk.Entry(register_frame, width=36, font=("맑은 고딕", 11))
new_desc_entry.grid(row=1, column=1, padx=(8, 0), pady=3)
new_desc_entry.bind("<Return>", register_word)

tk.Button(register_frame, text="등록", command=register_word, font=("맑은 고딕", 10)).grid(
    row=2, column=0, columnspan=2, pady=(8, 0)
)

word_entry.focus_set()
root.mainloop()
