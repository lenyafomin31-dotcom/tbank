import re
from collections import defaultdict

# Класс объединения слов в группы
class CV:
    def __init__(self):
        # Словарь для слов и корней группы
        self.s = {}
        
    # Функция поиска корня группы
    def f(self, x):
        if x not in self.s:
            self.s[x] = x
        # Рекурсивный поиск слова
        if self.s[x] != x:
            self.s[x] = self.f(self.s[x])
        return self.s[x]
    
    # Функция объединения двух слов в группу
    def u(self, x, y):
        rx, ry = self.f(x), self.f(y)
        if rx != ry:
            # Лексикографически меньшее слово становится корнем
            if rx < ry:
                self.s[ry] = rx
            else:
                self.s[rx] = ry

# Функция нормализации    
def normal(s):
    return re.sub(r"[^a-z']+", " ",s.lower()).split()

# Функция проверки похожести
def poxoze(w1,w2):
    # Пропуск слов с длиной 1
    if len(w1) == 1 or len(w2) == 1:
        return False
    # Слова одинаковой длины
    if len(w1) == len(w2):
        y = 0
        for i,w in enumerate(w1):
            if w2[i] != w:
                y+=1
        return y == 1
    # Слова с разницей в длине 1
    if abs(len(w1) - len(w2)) == 1:
        if len(w1) < len(w2):
            k, d = w1,w2
        else:
            d, k = w1,w2
        return d[:-1] == k and d[-1] in ('e', 's')
    return False




# Получение данных
K = int(input())
lines = []
while True:
    try:
        line = input()
        # Если пустая строка, то конец текста
        if line == "":
            break
        lines.append(line)
    except EOFError:
        break

# Разбиение на слова и нормализация  
words = []
for line in lines:
    words.extend(normal(line))

# Построение групп
cv = CV()
for i in range(len(words)):
    for j in range(i+1, len(words)):
        # объединение похожих слов
        if poxoze(words[i], words[j]):
            cv.u(words[i], words[j]) 

# Слово : корень группы    
wtg = {w: cv.f(w) for w in words}

# Контекстная частота
gf = defaultdict(int)
for i, w in enumerate(words):
    # Группа текущего слова
    g = wtg[w]
    start = max(0, i-K) # Начало окна
    end = min(len(words), i+K+1) # Конец окна
    for j in range(start, end):
        # Пропускаем само слово
        if j == i:
            continue
        nb = words[j]
        # Cлово учитывается один раз, если есть сосед из группы
        if wtg.get(nb, None) == g:
            gf[g] += 1
            break

# Выбор главного слова
gtw = defaultdict(list)
for w, g in wtg.items():
    gtw[g].append(w)

# Подготовка результотов
results = []
for g, ws in gtw.items():
    freq = gf[g]
    if freq > 0:
        # Лексикографически минимальное слово
        representative = min(ws)
        results.append((freq, representative))

# Сортировка
results.sort(key=lambda x: (-x[0], x[1]))

# Вывод результатов
for freq, rep in results:
    print(f"{rep}: {freq}")
