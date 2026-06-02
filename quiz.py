"""
Python 知識問答遊戲 (Quiz Game)
用來練習 Python 基礎知識的互動問答
"""

import random
import time

# ── 題庫 ──────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "Python 中，哪個函式可以取得使用者輸入？",
        "options":  ["A. scan()", "B. input()", "C. read()", "D. get()"],
        "answer":   "B",
        "explain":  "input() 是 Python 內建函式，會等待使用者輸入並回傳字串。"
    },
    {
        "question": "下列哪個是 Python 的串列（list）？",
        "options":  ["A. (1, 2, 3)", "B. {1, 2, 3}", "C. [1, 2, 3]", "D. {'a': 1}"],
        "answer":   "C",
        "explain":  "串列用中括號 [] 表示，小括號是 tuple，大括號是 set 或 dict。"
    },
    {
        "question": "print(type(3.14)) 會輸出什麼？",
        "options":  ["A. <class 'int'>", "B. <class 'str'>", "C. <class 'float'>", "D. <class 'double'>"],
        "answer":   "C",
        "explain":  "3.14 是浮點數，Python 中浮點數的型別是 float。"
    },
    {
        "question": "以下哪個是正確的 Python 註解方式？",
        "options":  ["A. // 這是註解", "B. /* 這是註解 */", "C. # 這是註解", "D. <!-- 這是註解 -->"],
        "answer":   "C",
        "explain":  "Python 使用 # 作為單行註解符號。"
    },
    {
        "question": "len([1, 2, 3, 4, 5]) 的結果是？",
        "options":  ["A. 4", "B. 5", "C. 6", "D. 錯誤"],
        "answer":   "B",
        "explain":  "len() 回傳序列的元素數量，此串列有 5 個元素。"
    },
    {
        "question": "Python 中，如何建立一個空字典？",
        "options":  ["A. []", "B. ()", "C. {}", "D. <>"],
        "answer":   "C",
        "explain":  "空字典用 {} 或 dict() 建立，注意空集合要用 set()。"
    },
    {
        "question": "range(3) 產生的值是？",
        "options":  ["A. 1, 2, 3", "B. 0, 1, 2, 3", "C. 0, 1, 2", "D. 1, 2"],
        "answer":   "C",
        "explain":  "range(n) 從 0 開始，到 n-1 結束，不包含 n。"
    },
    {
        "question": "下列哪個關鍵字用來定義函式？",
        "options":  ["A. func", "B. def", "C. function", "D. define"],
        "answer":   "B",
        "explain":  "Python 使用 def 關鍵字定義函式，例如：def my_func():"
    },
    {
        "question": "字串 'Hello'[1] 的結果是？",
        "options":  ["A. H", "B. e", "C. l", "D. He"],
        "answer":   "B",
        "explain":  "索引從 0 開始，[0] = 'H'，[1] = 'e'，[2] = 'l'。"
    },
    {
        "question": "Python 中，True 和 False 屬於哪種資料型別？",
        "options":  ["A. int", "B. str", "C. bool", "D. bit"],
        "answer":   "C",
        "explain":  "True 和 False 是布林值（bool），在 Python 中 bool 是 int 的子類別。"
    },
]

# ── 遊戲邏輯 ──────────────────────────────────────────
def play_quiz(num_questions=5):
    print("=" * 52)
    print("  🎮 Python 知識問答遊戲 Quiz Game")
    print("=" * 52)
    print(f"\n共 {num_questions} 題，答對得 1 分，回答後會顯示解說。\n")
    input("準備好了嗎？按 Enter 開始！")

    questions = random.sample(QUESTIONS, min(num_questions, len(QUESTIONS)))
    score = 0
    results = []

    for i, q in enumerate(questions, 1):
        print(f"\n{'─' * 52}")
        print(f"  第 {i} 題 / 共 {num_questions} 題")
        print(f"\n  {q['question']}\n")
        for opt in q["options"]:
            print(f"    {opt}")
        
        start = time.time()
        while True:
            ans = input("\n  你的答案（A/B/C/D）：").strip().upper()
            if ans in ["A", "B", "C", "D"]:
                break
            print("  請輸入 A、B、C 或 D！")
        
        elapsed = round(time.time() - start, 1)
        correct = ans == q["answer"]

        if correct:
            score += 1
            print(f"\n  ✅ 答對了！（用時 {elapsed} 秒）")
        else:
            print(f"\n  ❌ 答錯了！正確答案是 {q['answer']}（用時 {elapsed} 秒）")
        
        print(f"  💡 解說：{q['explain']}")
        results.append({"q": q["question"], "correct": correct, "your": ans, "ans": q["answer"]})

    # 結果統計
    print(f"\n{'═' * 52}")
    print(f"  🏆 遊戲結束！得分：{score} / {num_questions}")
    
    if score == num_questions:
        print("  🎉 全對！你是 Python 高手！")
    elif score >= num_questions * 0.8:
        print("  😊 答得不錯，繼續加油！")
    elif score >= num_questions * 0.6:
        print("  🙂 還可以，多練習幾次！")
    else:
        print("  📚 建議多複習 Python 基礎喔！")
    
    print(f"{'═' * 52}\n")
    return score


def main():
    while True:
        try:
            n = int(input("要玩幾題？（1~10，預設 5）：").strip() or "5")
            n = max(1, min(10, n))
        except ValueError:
            n = 5

        play_quiz(n)

        again = input("再玩一次嗎？(y/n，預設 n)：").strip().lower()
        if again != "y":
            print("\n感謝遊玩，繼續學習 Python 加油！👋\n")
            break


if __name__ == "__main__":
    main()
