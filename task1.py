def greeting():
    """
    Запрашиваем имя пользователя и здороваемся с ним.
    :return: Возвращает приветствие и подставляет ранее указанное имя пользователя
    """
    name = input('Введите своё имя: ')
    return f'Привет, {name}!'


def calculator():
    """
    Запрашиваем у пользователя 2 числа, проверяем что было указано 2 числа и начинаем
    проводить математические операции, перед делением проверяем, чтобы вторым числом не
    был 0, если 0, то возвращаем результат и указываем, что деление невозможно,
    если не 0, то выводим результат. Если при вводе чисел были допущены ошибки,
    то отлавливаем и возвращаем ошибку.
    :return: Выводим результат математических операций или уведомление об ошибках
    при вводе.
    """
    try:
        numbers = [int(value) for value in input('Введите 2 числа: ').split()]
        if len(numbers) == 2:
            summ = numbers[0] + numbers[1]
            difference = numbers[0] - numbers[1]
            product = numbers[0] * numbers[1]
            if numbers[1] == 0:
                return f'{summ}, {difference}, {product}, деление на 0 невозможно'
            else:
                quotient = numbers[0] / numbers[1]
                return summ, difference, product, quotient
    except (IndexError, ValueError):
        return 'Неправильный ввод чисел, попробуйте снова.'


def area_rectangle():
    """
    Запрашиваем у пользователя 2 числа, проверяем что было указано 2 числа и начинаем
    проводить математические операции, после возвращаем результат. Если при вводе
    чисел были допущены ошибки, то отлавливаем и возвращаем ошибку.
    :return: Выводим результат математических операций или уведомление об ошибках
    при вводе.
    """
    try:
        length_and_width = [int(value) for value in input(
            'Введите длину и ширину прямоугольника: ').split()]
        if len(length_and_width) == 2:
            square = length_and_width[0] * length_and_width[1]
            perimeter = (length_and_width[0] +
                         length_and_width[1]) * 2
            return square, perimeter
    except (IndexError, ValueError):
        return 'Неправильный ввод чисел, попробуйте снова.'


def temperature_converter():
    """
    Запрашиваем у пользователя число и по формуле высчитываем температуру, после
    возвращаем результат. Если при вводе числа были допущены ошибки, то отлавливаем
    и возвращаем ошибку.
    :return: Выводим результат математических операций или уведомление об ошибках
    при вводе.
    """
    try:
        Celsius = int(input('Введите градусы в цельсиях: '))
        fahrenheit = Celsius * 9 / 5 + 32
        return fahrenheit, Celsius
    except ValueError:
        return 'Неправильный ввод чисел, попробуйте снова.'


def output():
    """
    Функция вызывает другие функции и красиво выводит результат каждой.
    """
    print(greeting())
    res1 = calculator()
    if isinstance(res1, tuple) and len(res1) == 4:
        print(
            f'Сумма: {res1[0]}, Разность: {res1[1]}, Произведение: {res1[2]}, Частное: {res1[3]}')
    else:
        print(res1)
    res2 = area_rectangle()
    if isinstance(res2, tuple) and len(res2) == 2:
        print(f'Площадь: {res2[0]}, Периметр: {res2[1]}')
    else:
        print(res2)
    res3 = temperature_converter()
    if isinstance(res3, tuple) and len(res3) == 2:
        print(f'В Фаренгейтах: {res3[0]}, в Цельсиях: {res3[1]}')


if __name__ == '__main__':
    output()
