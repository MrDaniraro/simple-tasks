import random


def guess_number():
    """
    Сперва функция генерирует число в заданном диапазоне, после мы запрашиваем внутри
    бесконечного цикла у пользователя число и проверяем, угадал он или нет. Если нет,
    то отправляем ему подсказку и записываем в словарь количество попыток, как только
    пользователь выигрывает, останавливаем цикл и выводим поздравление. Так же в коде
    есть проверка, если пользователь не ввёл число, то отлавливаем ошибку и указываем,
    что нужно вводить числа.
    :return: Возвращает поздравление и количество попыток.
    """
    number = random.randint(1, 100)
    history_attempts = {
        'attempt': 0
    }
    while True:
        try:
            user_number = int(input('Введи число: '))
            history_attempts['attempt'] += 1
            if user_number == number:
                return f'Поздравляю! Вы угадали с {history_attempts['attempt']}-й попытки'
            elif user_number > number:
                print('Меньше!')
            else:
                print('Больше!')
        except ValueError:
            print('Введите число!')

if __name__ == '__main__':
    print(guess_number())
