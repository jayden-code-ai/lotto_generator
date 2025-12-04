import tkinter as tk
from tkinter import ttk
import random

# 번호별 출현 횟수(너가 제공한 데이터)
freq = {
    1:196, 2:185, 3:198, 4:193, 5:175, 6:195,
    7:197, 8:177, 9:156, 10:184, 11:188, 12:203,
    13:201, 14:191, 15:187, 16:192, 17:199, 18:190,
    19:187, 20:195, 21:188, 22:160, 23:164, 24:192,
    25:168, 26:193, 27:202, 28:175, 29:168, 30:185,
    31:191, 32:175, 33:202, 34:204, 35:187, 36:183,
    37:194, 38:194, 39:187, 40:192, 41:162, 42:176,
    43:197, 44:182, 45:190
}

# 가중치 기반 로또번호 생성 함수
def weighted_lotto():
    numbers = list(freq.keys())
    weights = list(freq.values())

    result = []
    # 중복 없이 6개 뽑기
    while len(result) < 6:
        pick = random.choices(numbers, weights)[0]
        if pick not in result:
            result.append(pick)

    return sorted(result)

# 버튼 클릭 시 호출되는 함수
def generate_numbers():
    output.delete(0, tk.END)  # 기존 출력 삭제
    count = int(entry_count.get())

    for i in range(count):
        nums = weighted_lotto()
        output.insert(tk.END, f"추천 {i+1}: {nums}")

# GUI 구성
root = tk.Tk()
root.title("가중치 기반 로또 번호 추천기 (int_tiger ver.)")
root.geometry("450x400")

# 제목 레이블
label_title = tk.Label(root, text="🎯 로또 번호 추천기", font=("Arial", 16, "bold"))
label_title.pack(pady=10)

# 게임 수 입력
frame = tk.Frame(root)
frame.pack(pady=5)

label_count = tk.Label(frame, text="추천 게임 수:")
label_count.pack(side="left")

entry_count = tk.Entry(frame, width=5)
entry_count.insert(0, "5")  # 기본값
entry_count.pack(side="left", padx=5)

# 생성 버튼
btn = tk.Button(root, text="번호 생성하기", command=generate_numbers, bg="#4CAF50", fg="white")
btn.pack(pady=10)

# 출력 리스트박스
output = tk.Listbox(root, width=50, height=15)
output.pack(pady=10)

root.mainloop()
