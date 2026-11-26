def is_leap_year(year):
    """
    Функция для вычисления является ли заданный год високосным.
    :param year: Принимает число, которое ввёл пользователь.
    :return: Возвращает True если год високосный и False если нет.
    """
    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
        return True
    return False


if __name__ == '__main__':
    try:
        user_year = int(input('Введите год: '))
        result = is_leap_year(user_year)
        print(result)
    except ValueError:
        print('Ошибка: нужно ввести целое число.')
