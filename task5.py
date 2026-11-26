def sum_of_digits(number):
    """
    Функция принимает число, после преобразует в строку, циклом проходим по этой
     строке и суммирует результат переводя всё снова в число

    :param number: Принимает число.
    :return: Возвращает результат сложения.
    """
    return sum(int(digit) for digit in str(abs(number)))


if __name__ == '__main__':
    print(sum_of_digits(12345))
