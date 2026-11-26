def fizz_buzz():
    """
    Выводит числа от 1 до 100 с заменой некоторых чисел на слова.

    Правила замены:
    - Если число кратно 3, выводится "Fizz".
    - Если число кратно 5, выводится "Buzz".
    - Если число кратно и 3, и 5 (то есть 15), выводится "FizzBuzz".
    - В остальных случаях выводится само число.

    :return: None. Функция только печатает результат в консоль.
    """
    for number in range(1, 101):
        if number % 3 == 0 and number % 5 == 0:
            print('FizzBuzz')
        elif number % 3 == 0:
            print('Fizz')
        elif number % 5 == 0:
            print('Buzz')
        else:
            print(number)


if __name__ == '__main__':
    fizz_buzz()
