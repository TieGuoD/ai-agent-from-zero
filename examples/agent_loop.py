"""一个不依赖供应商 SDK 的最小 Agent 运行时示例。

示例把“模型决策”和“工具执行”分开，重点演示预算、状态和失败边界。
真实项目只需要替换 ``policy``，不要把用户输入直接交给 ``eval`` 或 shell。
"""

from __future__ import annotations

import argparse
import operator
import re
from dataclasses import dataclass, field
from typing import Callable


@dataclass
class State:
    task: str
    events: list[str] = field(default_factory=list)
    steps: int = 0


def calculate(expression: str) -> str:
    """只支持两个整数的加减乘除，拒绝任意代码。"""
    match = re.fullmatch(r"\s*(-?\d+)\s*([+\-*/])\s*(-?\d+)\s*", expression)
    if not match:
        raise ValueError("仅支持形如 '2 + 3' 的整数表达式")
    left, symbol, right = int(match.group(1)), match.group(2), int(match.group(3))
    if symbol == "+":
        return str(operator.add(left, right))
    if symbol == "-":
        return str(operator.sub(left, right))
    if symbol == "*":
        return str(operator.mul(left, right))
    if right == 0:
        raise ValueError("除数不能为 0")
    return str(left // right)


Tool = Callable[[str], str]


def policy(task: str) -> tuple[str, str | None]:
    """用确定性策略模拟一次模型决策；生产环境可替换为结构化模型输出。"""
    if re.search(r"\d\s*[+\-*/]\s*-?\d", task):
        expression = re.search(r"-?\d+\s*[+\-*/]\s*-?\d", task)
        return "calculate", expression.group(0) if expression else None
    return "final", f"我无法在示例工具集中处理：{task}"


def run(task: str, tools: dict[str, Tool], max_steps: int = 4) -> tuple[str, State]:
    state = State(task=task)
    for _ in range(max_steps):
        state.steps += 1
        action, argument = policy(task)
        state.events.append(f"decision:{action}")
        if action == "final":
            return argument or "", state
        tool = tools.get(action)
        if tool is None:
            state.events.append("error:unknown_tool")
            return "工具不存在，已安全停止。", state
        try:
            result = tool(argument or "")
        except Exception as exc:  # noqa: BLE001 - 示例将内部错误转为安全结果
            state.events.append(f"error:{type(exc).__name__}")
            return f"工具执行失败：{exc}", state
        state.events.append("tool.completed")
        return f"结果：{result}", state
    state.events.append("error:budget_exhausted")
    return "达到最大步数，已安全停止。", state


def main() -> None:
    parser = argparse.ArgumentParser(description="最小、可测试的 Agent loop")
    parser.add_argument("--task", required=True, help="例如：计算 2 + 3")
    args = parser.parse_args()
    answer, state = run(args.task, {"calculate": calculate})
    print(answer)
    print(f"steps={state.steps} events={','.join(state.events)}")


if __name__ == "__main__":
    main()
