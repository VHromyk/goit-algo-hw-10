import time

from task1 import find_coins_greedy, find_min_coins
from task2 import run_task2


def run_task1():
    test_amounts = [113, 49, 1000]

    for amount in test_amounts:
        print(f"\nСума: {amount}")

        greedy_result = find_coins_greedy(amount)
        print(f"  Жадібний:  {greedy_result}")

        dp_result = find_min_coins(amount)
        print(f"  ДП:        {dp_result}")

    # Порівняння часу виконання на великій сумі
    large_amount = 10_000
    print(f"\n--- Порівняння швидкості для суми {large_amount} ---")

    start = time.perf_counter()
    for _ in range(1000):
        find_coins_greedy(large_amount)
    greedy_time = time.perf_counter() - start

    start = time.perf_counter()
    find_min_coins(large_amount)
    dp_time = time.perf_counter() - start

    print(f"  Жадібний (1000 викликів): {greedy_time:.4f} с")
    print(f"  ДП (1 виклик):            {dp_time:.4f} с")
    print(
        "\nВисновок: жадібний алгоритм O(k), де k — кількість номіналів (константа)."
        "\n          ДП — O(amount * k), тому значно повільніший для великих сум,"
        "\n          але гарантує мінімальну кількість монет для будь-якого набору номіналів."
        "\n          Для стандартного набору [50,25,10,5,2,1] обидва дають однаковий результат."
    )


if __name__ == "__main__":
    run_task1()

    print("\n" + "=" * 50)
    print("Завдання 2 — Метод Монте-Карло (f(x) = x², [0, 2])")
    print("=" * 50)
    run_task2()
