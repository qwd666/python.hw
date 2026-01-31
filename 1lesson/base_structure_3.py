# ## Базовые структуры 3

# Напишите две функции, которые преобразуют римскую цифру в целочисленное значение и из него.
# Для каждой функции будут проверены значения с несколькими римскими цифрами.

# Современные римские цифры пишутся путем выражения каждой цифры отдельно, начиная с самой
# левой цифры и пропуска любой цифры со значением ноль.

# В римских цифрах:
# - `1990` отображается: 1000=M, 900=CM, 90=XC; в результате `MCMXC`
# - `2008` записывается как 2000=MM, 8=VIII; или `MMVIII
# - `1666` использует каждый римский символ в порядке убывания: `MDCLXVI`.

# Ограничения:

# - Входной диапазон: `1 <= n < 4000`
# - Цифра 4 представлена как `IV`

# Примеры:
# ```
# to roman:
# 2000 -> "MM"
# 1666 -> "MDCLXVI"
#   86 -> "LXXXVI"
#    1 -> "I"
# ```
# ```
# from roman:
# "MM"      -> 2000
# "MDCLXVI" -> 1666
# "LXXXVI"  ->   86
# "I"       ->    1
# ```

# Help:
# ```
# +--------+-------+
# | Symbol | Value |
# +--------+-------+
# |    M   |  1000 |
# |   CM   |   900 |
# |    D   |   500 |
# |   CD   |   400 |
# |    C   |   100 |
# |   XC   |    90 |
# |    L   |    50 |
# |   XL   |    40 |
# |    X   |    10 |
# |   IX   |     9 |
# |    V   |     5 |
# |   IV   |     4 |
# |    I   |     1 |
# +--------+-------+
# ```


import sys

MAPPING = {
  'M': 1000,
  'CM': 900,
  'D': 500,
  'CD': 400,
  'C': 100,
  'XC': 90,
  'L': 50,
  'XL': 40,
  'X': 10,
  'IX': 9,
  'V': 5,
  'IV': 4,
  'I': 1,
}

def to_roman(input):
  result = ''
  for roman_sym, dec in MAPPING.items():
    result += input // dec * roman_sym
    input = input % dec

  return print(result)

def from_roman(input):
  result = 0
  for value in list(input):
    result += MAPPING[value]

  return print(result)


def __main__():
  input = sys.argv[1]
  if input.isdigit():
    to_roman(int(input))
  else:
    from_roman(input)

__main__()