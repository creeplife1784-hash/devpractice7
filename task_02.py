visitors = [101, 102, 101, 103, 104, 102, 105, 101]

uniq_visitors = set(visitors)
value_uniq_visitors = len(uniq_visitors)
print(f"Уникальных посетителей: {value_uniq_visitors}")
var = 103 in uniq_visitors
if var:
    print(f"Посетитель '{103}' найден")
else:
    print(f"Посетитель {103} не найден")
uniq_visitors.add(106)
uniq_visitors.remove(104)
print()
print("Новое множество:")
print(uniq_visitors)
