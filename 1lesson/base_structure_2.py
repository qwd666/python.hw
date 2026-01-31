# Дан массив целых чисел, например `[1, 2, 1, 3, 3, 2, 4, 5, 5, 3...]`
# Каждое число в массиве представлено дважды или более, кроме 1 числа.
# Напишите простую функцию, которая находит это число.

# - Ввод: `[1, 2, 3, 3, 4, 3, 4, 4, 1]`
# - Вывод: `2`

def uniq_value(list):
  uniq_value = [value for value in set(list) if list.count(value) == 1][0]

  print(f"Uniq value: {uniq_value} in list: {list}")
  return uniq_value


def __main__():
  list = [1, 2, 3, 3, 4, 3, 4, 4, 1]
  uniq_value(list)


__main__()