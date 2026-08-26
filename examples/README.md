# 配套示例

章节中的计算器片段统一使用 `safe_calculate`，实现位于 [`agent_loop.py`](agent_loop.py)。它只接受数字和有限的二元运算，拒绝函数调用、属性访问和任意代码执行。其他章节若引用该名称，请在项目中使用：

```python
from examples import safe_calculate
```

示例不绑定具体模型供应商，便于先测试运行时边界，再接入 SDK。
