def count_numbers(data):
    total = 0
    for item in data:# просматриваем элементы текущего списка
        if isinstance(item, list):
            total = total + count_numbers(item)# считаем числа внутри него рекурсивно
        else:
            total = total + 1# элемент это число, учитываем его
    return total

print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))