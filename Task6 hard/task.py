import random


class GuessingGame:
    def __init__(self, complexity: int, history: bool, username: str | None) -> None:
        self.attempt = 0
        self.history = history
        self.complexity = complexity
        self.username = username

    def game(self):
        """
        Запрашиваем сгенерированное число и начинаем игру пока пользователь не отгадает
        число, после победы вызываем функцию с историей и выводим поздравление и
        количество попыток. Если пользователь вводит не число, перехватываем ошибку
        и уведомляем о ней.
        :return:
        """
        number = self.number_generator()
        try:
            while True:
                self.attempt += 1
                user_number = int(input('Введи число: '))
                if user_number == number:
                    self.save_score()
                    print(f'Поздравляю, ты выиграл за {self.attempt} попыток!')
                    break
                elif user_number > number:
                    print('Меньше.')
                else:
                    print('Больше.')
        except ValueError:
            print('Ошибка, введи число!!!')

    def number_generator(self):
        """
        Принимает ранее заданную сложность и генерирует число
        :return: int or None - возвращаем сгенерированное число.
        """
        if self.complexity == 1:
            number = random.randint(1, 10)
            return number
        elif self.complexity == 2:
            number = random.randint(1, 500)
            return number
        elif self.complexity == 3:
            number = random.randint(1, 1000)
            return number
        return None

    def save_score(self):
        """
        Проверяем делаем ли мы запись, если да, то получаем количество попыток и
        никнейм пользователя, после чего записываем результат.
        """
        if self.history:
            with open('history_game.txt', 'a', encoding='UTF-8') as file:
                file.write(
                    str(f'{self.username}, сложность - {self.complexity}, за '
                        f'{self.attempt} попыток.') + '\n')


def choice_complexity():
    """
    Спрашиваем на какой сложности хочет играть пользователь и отправляем данные
    в функцию main для дальнейшей игры. Если пользователь вводит не число,
    перехватываем ошибку и уведомляем о ней
    :return: int - выбранная сложность
    """
    while True:
        try:
            complexity = int(input(f'А теперь выбери сложность для начала игры!'
                                   '\n1) Лёгкая сложность. \n2) Средняя сложность.'
                                   '\n3) Сложная сложность. \nКак определишься, '
                                   'введи номер сложности: '))
            if complexity == 1 or complexity == 2 or complexity == 3:
                return complexity
            else:
                print('Выбери из предложенного списка.')
        except ValueError:
            print('Введите предложенное число для определения сложности.')


def choice_recording_history():
    """
    Спрашиваем, хочет ли пользователь вести историю игр, если да, то запрашиваем
    никнейм и отправляем полученные результаты в функцию main для дальнейшей игры.
    Если пользователь вводит не предоставленный вариант, перехватываем ошибку и
    уведомляем о ней
    :return: bool, str - сделать запись и никнейм или bool - не делать запись
    """
    while True:
        try:
            history = input(
                'Хочешь вести историю попыток и игр хочешь? Просто напиши да или нет: ')
            if history.lower() == 'да':
                username = input('Укажи свой никнейм для записи: ')
                return True, username
            else:
                return False, None
        except ValueError:
            print('Напиши да или нет!')


def main():
    """
    Стартовое меню, спрашиваем что именно хочет пользователь, если играть, то
    вызываем функции отвечающие за настройки игры, если историю игр, то выводим
    историю, в ином случае закрываем игру. Если игра началась, то отправляем
    полученные данные в класс отвечающий за игру и начинаем.
    """
    start = input('Приветствую! Добро пожаловать в игру угадай-ка!\n'
                  '1) Если хочешь играть, то пиши готов и погнали!\n'
                  '2) Если хочешь посмотреть историю, то пиши история.\n')
    if start.lower() == 'готов':
        recording_history = choice_recording_history()
        guessing_game = GuessingGame(complexity=choice_complexity(), history=
        recording_history[0], username=recording_history[1])
        guessing_game.game()
    elif start.lower() == 'история':
        try:
            with open('history_game.txt', 'r', encoding='UTF-8') as file:
                for line in file:
                    print(line)
        except FileNotFoundError:
            print('Истории игр ещё нет.(')
    else:
        print('Хорошо, увидимся позже!')


if __name__ == '__main__':
    main()
