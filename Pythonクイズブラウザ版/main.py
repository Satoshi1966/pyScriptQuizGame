from pyscript import document

# 問題は辞書、問題集全体はリストで管理する
questions = [
    {"text": "Pythonで文字を表示する関数は？",
     "choices": ["print()", "input()", "len()"], "answer": "1",
     "explanation": "print()は文字や数値を画面に表示します。"},
    {"text": "リストの要素数を調べる関数は？",
     "choices": ["str()", "len()", "int()"], "answer": "2",
     "explanation": "len()はリストの要素数などを調べます。"},
    {"text": "条件によって処理を分けるときに使うものは？",
     "choices": ["for", "def", "if"], "answer": "3",
     "explanation": "ifは条件によって実行する処理を分けます。"},
    {"text": "関数を定義するときに使うものは？",
     "choices": ["def", "class", "return"], "answer": "1",
     "explanation": "defに続けて関数名と処理を書きます。"},
    {"text": "クラスから作られた個々のオブジェクトを何と呼ぶ？",
     "choices": ["引数", "インスタンス", "繰り返し"], "answer": "2",
     "explanation": "クラスをもとに作られたものをインスタンスと呼びます。"}
]

# クリックとクリックの間も状態を保持する
current_questions = []
current_index = 0
score = 0
wrong_questions = []
answered = False
review_mode = False


def element(id_name):
    """HTMLのidを指定して要素を取得する"""
    return document.getElementById(id_name)


def run_quiz(question_list, review=False):
    """クイズを開始し、状態を初期化する"""
    global current_questions, current_index, score, wrong_questions, review_mode
    current_questions = list(question_list)
    current_index = 0
    score = 0
    wrong_questions = []
    review_mode = review
    element("result").hidden = True
    if not current_questions:
        element("quiz").hidden = True
        element("loading").textContent = "問題が登録されていません。"
        element("loading").hidden = False
        return
    element("loading").hidden = True
    element("quiz").hidden = False
    ask_question()


def ask_question():
    """現在の問題と選択肢を画面に表示する"""
    global answered
    answered = False
    question = current_questions[current_index]
    mode = "復習" if review_mode else "クイズ"
    element("number").textContent = f"{mode} 第{current_index + 1}問 / {len(current_questions)}問"
    element("score").textContent = f"正解：{score}問"
    element("progress").max = len(current_questions)
    element("progress").value = current_index
    element("question").textContent = question["text"]
    for index, choice in enumerate(question["choices"], start=1):
        button = element(f"choice{index}")
        button.textContent = f"{index}：{choice}"
        button.disabled = False
        button.className = ""
    element("feedback").hidden = True
    element("next").hidden = True


def input_answer(answer):
    """クリックされた選択肢を判定する"""
    global score, answered
    if answered or answer not in ["1", "2", "3"] or current_index >= len(current_questions):
        return
    answered = True
    question = current_questions[current_index]
    correct = question["answer"]
    if answer == correct:
        score += 1
        message = "正解！"
    else:
        wrong_questions.append(question)
        correct_text = question["choices"][int(correct) - 1]
        message = f"不正解。正解は{correct}：{correct_text}"
    for index in range(1, 4):
        button = element(f"choice{index}")
        button.disabled = True
        if str(index) == correct:
            button.className = "correct"
        elif str(index) == answer:
            button.className = "incorrect"
    element("score").textContent = f"正解：{score}問"
    element("progress").value = current_index + 1
    element("feedback").textContent = f"{message}\n解説：{question['explanation']}"
    element("feedback").hidden = False
    element("next").textContent = "結果を見る" if current_index + 1 == len(current_questions) else "次の問題へ"
    element("next").hidden = False


# HTMLのpy-clickから呼ばれる関数（eventはクリック情報）
def answer1(event):
    input_answer("1")


def answer2(event):
    input_answer("2")


def answer3(event):
    input_answer("3")


def next_question(event):
    global current_index, answered
    if not answered:
        return
    answered = False
    current_index += 1
    if current_index < len(current_questions):
        ask_question()
    else:
        show_result(score, len(current_questions))


def show_result(score, total):
    """正解数、正答率、評価を表示する"""
    rate = score / total * 100
    element("quiz").hidden = True
    element("result").hidden = False
    element("result_title").textContent = "復習結果" if review_mode else "クイズ結果"
    element("rate").textContent = f"{rate:.0f}%"
    element("summary").textContent = f"{total}問中、{score}問正解"
    if score == total:
        message = "全問正解です！"
    elif rate >= 60:
        message = "あと少し！ 間違えた問題を確認しましょう。"
    else:
        message = "解説を読んで、もう一度挑戦しましょう。"
    element("message").textContent = message
    element("review").hidden = not bool(wrong_questions)


def review_quiz(event):
    if wrong_questions:
        run_quiz(wrong_questions, review=True)


def restart_quiz(event):
    run_quiz(questions)


def main():
    run_quiz(questions)


main()
