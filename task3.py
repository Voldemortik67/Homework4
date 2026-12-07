def count_routes(n, blocked):
    if n == 0:# базовый случай: мы на уровне 0, это один маршрут
        return 1
    if n < 0 or n in blocked:# вышли за начало лестницы или попали на закрытую ступень
        return 0
    return count_routes(n - 1, blocked) + count_routes(n - 2, blocked) + count_routes(n - 3, blocked)# на ступень n пришли с одной из трех предыдущих, складываем маршруты

print(count_routes(3, []))
print(count_routes(4, [2]))
print(count_routes(3, [1, 2]))
print(count_routes(0, []))