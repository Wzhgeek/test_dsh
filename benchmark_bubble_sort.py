"""冒泡排序简单基准：随机数据 vs 近似有序数据。

近似有序数据用来验证代码里的"提前退出"优化
（某轮没有任何交换时立即结束，几乎线性完成）。

用法：
    python benchmark_bubble_sort.py
"""

import random
import time

from bubble_sort import bubble_sort


def bench(data: list, repeat: int = 3) -> float:
    """对 data 的副本重复排序 repeat 次，返回最短耗时（秒）。"""
    times = []
    for _ in range(repeat):
        arr = data.copy()  # 每次用新副本，避免对已排序数据计时
        start = time.perf_counter()
        bubble_sort(arr)
        times.append(time.perf_counter() - start)
    return min(times)


def main() -> None:
    rng = random.Random(0)
    sizes = [100, 500, 1000, 2000]

    print(f"{'规模':>6} | {'随机数据':>10} | {'近似有序':>10} | {'加速比':>6}")
    print("-" * 44)
    for n in sizes:
        # 完全随机
        random_data = [rng.randint(0, 10_000) for _ in range(n)]

        # 近似有序：前 90% 有序，最后 10% 打乱
        nearly_sorted = list(range(n))
        tail = nearly_sorted[-max(1, n // 10):]
        rng.shuffle(tail)
        nearly_sorted[-len(tail):] = tail

        t_random = bench(random_data)
        t_nearly = bench(nearly_sorted)
        speedup = t_random / t_nearly if t_nearly > 0 else float("inf")
        print(f"{n:>6} | {t_random:>10.4f}s | {t_nearly:>10.4f}s | {speedup:>6.1f}x")


if __name__ == "__main__":
    main()
