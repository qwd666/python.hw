# ## Zero task

# Написать простую консольную утилиту для обработки текстов (например, подсчет частоты слов в файле).


import sys

def analyze_word_frequency(filename):
  print(f"Word frequency from file({filename}):")
  file_content = open(filename, 'r').read()

  dict = {}
  for word in file_content.split():
    if word in dict:
      dict[word] += 1
    else:
      dict[word] = 1
  for word, frequency in sorted(dict.items(), key=lambda x: x[1], reverse=True)[0:9]:
    print(f"{word}:", frequency)

  return 0

analyze_word_frequency(sys.argv[1])

