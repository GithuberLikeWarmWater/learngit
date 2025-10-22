"""
爬楼梯（Climbing Stairs）的经典动态规划解法。

问题（常见版本）：
- 一共有 n 个台阶，每次可以爬 1 或 2 个台阶，问共有多少种不同的爬法？
- 递推关系：f(n) = f(n-1) + f(n-2)
- 边界：f(0) = 1, f(1) = 1

本文件提供：
1) count_ways_to_climb(n): 针对允许步长为 {1,2} 的 O(n) 时间、O(1) 额外空间解法。
2) count_ways_with_allowed_steps(n, allowed_steps): 通用版，允许自定义步长集合（例如 {1,3,5}）。
3) 命令行用法，便于快速试算。

用法示例：
- 只允许 1 和 2 步：
    python climbing_stairs.py 5          # 输出 8

- 自定义允许步长：
    python climbing_stairs.py 7 --steps 1,3,5   # 输出 12
"""
from __future__ import annotations

from typing import Iterable, Sequence


def count_ways_to_climb(total_steps: int) -> int:
    """计算在每次可爬 1 或 2 个台阶时，从 0 到 total_steps 的不同爬法数量。

    使用自底向上的动态规划，且仅保留最近两个状态，空间 O(1)。

    参数：
        total_steps: 台阶总数，必须为非负整数。

    返回：
        不同爬法数量。

    异常：
        ValueError: 当 total_steps 为负时抛出。
    """
    if total_steps < 0:
        raise ValueError("total_steps 必须是非负整数")

    # f(0) = 1（不动也算一种方式），f(1) = 1
    if total_steps <= 1:
        return 1

    ways_for_two_steps_behind = 1  # f(0)
    ways_for_one_step_behind = 1   # f(1)

    for current_steps in range(2, total_steps + 1):
        current_ways = ways_for_one_step_behind + ways_for_two_steps_behind  # f(n-1) + f(n-2)
        ways_for_two_steps_behind, ways_for_one_step_behind = (
            ways_for_one_step_behind,
            current_ways,
        )

    return ways_for_one_step_behind


def count_ways_with_allowed_steps(total_steps: int, allowed_steps: Sequence[int]) -> int:
    """计算给定允许步长集合时的不同爬法数量（通用版）。

    自底向上的 DP：dp[i] 表示爬到 i 阶的方案数，
    dp[i] = sum(dp[i - s]) 对所有 s ∈ allowed_steps 且 i - s >= 0。

    参数：
        total_steps: 台阶总数，必须为非负整数。
        allowed_steps: 允许的一步步长集合（每个值需为正整数），例如 [1, 2] 或 [1, 3, 5]。

    返回：
        不同爬法数量。

    异常：
        ValueError: 当 total_steps 为负，或 allowed_steps 为空，或包含非正整数时抛出。
    """
    if total_steps < 0:
        raise ValueError("total_steps 必须是非负整数")
    if not allowed_steps:
        raise ValueError("allowed_steps 不能为空")

    normalized_steps = sorted(set(int(s) for s in allowed_steps))
    if any(s <= 0 for s in normalized_steps):
        raise ValueError("allowed_steps 中的步长必须为正整数")

    # dp[0] = 1：不动也算一种方式
    dp = [0] * (total_steps + 1)
    dp[0] = 1

    for stairs in range(1, total_steps + 1):
        total_ways_for_current = 0
        for step in normalized_steps:
            prev = stairs - step
            if prev < 0:
                # 当前 step 太大，后续更大步长也不可用（因 normalized_steps 已排序）
                break
            total_ways_for_current += dp[prev]
        dp[stairs] = total_ways_for_current

    return dp[total_steps]


def _parse_allowed_steps(argument: str) -> Sequence[int]:
    parts = [p.strip() for p in argument.split(",") if p.strip()]
    try:
        return [int(p) for p in parts]
    except Exception as exc:  # noqa: BLE001 - 简短 CLI 转换容错
        raise ValueError(f"无法解析 --steps 参数: {argument}") from exc


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="爬楼梯动态规划：计算不同爬法数量")
    parser.add_argument("n", type=int, help="台阶数（n >= 0）")
    parser.add_argument(
        "--steps",
        type=str,
        default="1,2",
        help="允许步长，逗号分隔。如 '1,2' 或 '1,3,5'（默认：1,2）",
    )

    args = parser.parse_args()
    total_steps: int = args.n
    allowed_steps_str: str = args.steps

    allowed_steps = _parse_allowed_steps(allowed_steps_str)

    if set(allowed_steps) == {1, 2}:
        result = count_ways_to_climb(total_steps)
    else:
        result = count_ways_with_allowed_steps(total_steps, allowed_steps)

    print(result)


if __name__ == "__main__":
    main()
