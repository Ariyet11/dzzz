import random


class Question:
    def __init__(self, text, answers):
        self.text = text
        self.answers = [a.lower() for a in answers]

    def check(self, user_answer):
        return user_answer.strip().lower() in self.answers

    @property
    def correct(self):
        return self.answers[0]


class Quiz:
    def __init__(self, questions, rounds=5):
        self.questions = questions
        self.rounds = rounds
        self.score = 0
        self.mistakes = []

    def ask(self, number, question):
        print(f"\nВопрос {number}/{self.rounds}: {question.text}")
        while True:
            answer = input("Ваш ответ: ").strip()
            if answer:
                return answer
            print("Пустой ответ. Попробуйте ещё раз.")

    def play_round(self, number, question):
        answer = self.ask(number, question)
        if question.check(answer):
            self.score += 1
            print("Верно!")
        else:
            print(f"Неверно. Правильный ответ: {question.correct}")
            self.mistakes.append((question.text, answer, question.correct))

    def get_grade(self, percent):
        if percent == 100:
            return "Отлично!"
        if percent >= 60:
            return "Хорошо!"
        return "Нужно повторить материал."

    def show_result(self):
        percent = self.score / self.rounds * 100
        print(f"\nТы набрал {self.score} из {self.rounds}")
        print(f"Процент: {percent:.2f}%")
        print(self.get_grade(percent))
        if self.mistakes:
            print("\nРазбор ошибок:")
            for text, wrong, right in self.mistakes:
                print(f"- {text} Вы: {wrong} | Надо: {right}")

    def reset(self):
        self.score = 0
        self.mistakes = []

    def start(self):
        print("=== ВИКТОРИНА ПО PYTHON ===")
        while True:
            self.reset()
            chosen = random.sample(self.questions, self.rounds)
            for number, question in enumerate(chosen, 1):
                self.play_round(number, question)
            self.show_result()
            again = input("\nСыграть ещё раз? (да/нет): ").strip().lower()
            if again not in ("да", "д", "yes", "y"):
                print("Пока!")
                break


if __name__ == "__main__":
    questions = [
        Question("Какой тип у числа 5?", ["int", "integer"]),
        Question("Какой командой выводим текст?", ["print", "print()"]),
        Question("Как обозначается пустое значение в Python?", ["None"]),
        Question("Какая функция возвращает длину списка?", ["len", "len()"]),
        Question("Какой тип данных хранит пары ключ-значение?", ["dict", "словарь"]),
        Question("Какой командой читаем ввод пользователя?", ["input", "input()"]),
        Question("Каким ключевым словом объявляем функцию?", ["def"]),
    ]
    Quiz(questions).start()
