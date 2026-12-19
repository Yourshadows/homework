"Пузырьки"
import random
import statistics
import time


def make_data():
    random.seed(42)
    base = [random.randint(0, 9999) for _ in range(5000)]
    data = {
        "A_random": base,
        "B_sorted": sorted(base),
        "C_reverse": sorted(base, reverse=True),
        "E_dups": [random.randint(0, 49) for _ in range(5000)],
    }
    d = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(d) - 2)
        d[i], d[i + 1] = d[i + 1], d[i]
    data["D_nearly"] = d
    return {k: data[k].copy() for k in ("A_random", "B_sorted", "C_reverse", "D_nearly", "E_dups")}


def bubble_sort(a):
    "Наивная версия. Возвращает новую копию и счётчики сравнений/обменов."
    result = a.copy()
    n = len(result)
    cmp_count = swap_count = 0
    for end in range(n - 1, 0, -1):
        for i in range(end):
            cmp_count += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swap_count += 1
    return result, cmp_count, swap_count


def bubble_sort_early_exit(a):
    "Базовый пузырёк с завершением после прохода без обменов."
    result = a.copy()
    n = len(result)
    cmp_count = swap_count = 0
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            cmp_count += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swap_count += 1
                swapped = True
        if not swapped:
            break
    return result, cmp_count, swap_count


def bubble_sort_last_swap(a):
    "После прохода продолжает только до позиции последнего обмена."
    result = a.copy()
    n = len(result)
    cmp_count = swap_count = 0
    end = n - 1
    while end > 0:
        last_swap = 0
        for i in range(end):
            cmp_count += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swap_count += 1
                last_swap = i
        end = last_swap
    return result, cmp_count, swap_count


def timed_run(function, values, repeats=3):
    samples = []
    result = None
    for _ in range(repeats):
        start = time.perf_counter()
        result = function(values.copy())
        samples.append(time.perf_counter() - start)
    return result, statistics.median(samples)


def main():
    data = make_data()
    functions = {
        "base": bubble_sort,
        "early": bubble_sort_early_exit,
        "last_swap": bubble_sort_last_swap,
    }
    n = len(next(iter(data.values())))
    expected_cmp = n * (n - 1) // 2

    print("Самопроверка (фактический результат совпал с sorted):")
    for name, values in data.items():
        assert bubble_sort(values)[0] == sorted(values)
        print(f"{name}: OK")

    print(f"Ожидаемые сравнения наивной версии: n(n-1)/2 = {expected_cmp:,}".replace(",", " "))
    print("\nМетод | Набор | Сравнения | Обмены | Медиана, с")
    for method, function in functions.items():
        for name, values in data.items():
            (result, comparisons, swaps), seconds = timed_run(function, values)
            assert result == sorted(values)
            print(f"{method} | {name} | {comparisons} | {swaps} | {seconds:.6f}")


if __name__ == "__main__":
    main()
