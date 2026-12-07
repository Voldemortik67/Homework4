def count_digit(number, digit):
    if number < 10:
        if number == digit:# единственная цифра совпала с искомой
            return 1
        return 0
    p = number % 10# последняя цифра числа
    r = number // 10# число без последней цифры
    if p == digit:
        return 1 + count_digit(r, digit)# плюс одно совпадение и считаем дальше в оставшейся части
    return count_digit(r, digit)

print(count_digit(707170, 7))
print(count_digit(12121, 1))
print(count_digit(0, 0))
print(count_digit(1234, 9))