import timeit
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def bm_search(text, pattern):
    m, n = len(pattern), len(text)
    if m == 0 or n == 0 or m > n:
        return -1
    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i
    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return s
        s += max(1, j - bad_char.get(text[s + j], -1))
    return -1

def compute_lps(pattern, lps):
    length, i = 0, 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

def kmp_search(text, pattern):
    m, n = len(pattern), len(text)
    if m == 0 or n == 0 or m > n:
        return -1
    lps = [0] * m
    compute_lps(pattern, lps)
    i = j = 0
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == m:
            return i - j
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

def rk_search(text, pattern):
    m, n = len(pattern), len(text)
    if m == 0 or n == 0 or m > n:
        return -1
    d, q, p, t, h = 256, 101, 0, 0, 1
    for i in range(m - 1):
        h = (h * d) % q
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q
    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t += q
    return -1

def measure_time(func, text, pattern):
    result = func(text, pattern)
    time = timeit.timeit(lambda: func(text, pattern), number=100) / 100
    return result, time

def main():
    with open(os.path.join(BASE_DIR, 'data', 'стаття 1.txt'), 'r', encoding='1251') as f:
        text1 = f.read()
    with open(os.path.join(BASE_DIR, 'data', 'стаття 2.txt'), 'r', encoding='utf-8') as f:
        text2 = f.read()

    pattern1 = "жадібний алгоритм"
    pattern2 = "розгорнутий список"
    fake_pattern = "квантовий нейроінтерфейс"

    for text_name, text in [("Стаття 1", text1), ("Стаття 2", text2)]:
        print(f"\n=== {text_name} ===")
        for pattern in [pattern1, pattern2, fake_pattern]:
            print(f"\nПошук: '{pattern}'")
            for func in [bm_search, kmp_search, rk_search]:
                result, t = measure_time(func, text, pattern)
                print(f"  {func.__name__}: результат={result}, час={t:.6f} с")

if __name__ == "__main__":
    main()