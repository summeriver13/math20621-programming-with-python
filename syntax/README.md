# Python 语法

依据 MATH20621 练习材料整理。内容覆盖练习中实际用到的 Python 语法、文件读写、异常处理和标准库；配套题目见 [习题项目](../exercises/README.md)。

## 函数和模块

- `def` 定义函数
- 位置参数和默认参数，例如 `def geometric_sum(a, r, n=10)`
- `return` 返回布尔值、数字、字符串、列表
- 函数调用和嵌套调用
- `import math`、`import copy`
- 注释 `#` 和三引号文档字符串
- `if __name__ == "__main__"` 只用于本地自测，不是题目要求

## 变量、运算符和表达式

- 赋值和重新赋值
- 算术运算：`+`、`-`、`*`、`/`、`//`、`%`、`**`
- 比较运算：`==`、`!=`、`<`、`<=`、`>`、`>=`
- 逻辑运算：`and`、`or`、`not`
- 成员判断：`in`、`not in`
- 下标访问：`small[n]`、`words[i]`、`row[c]`
- 切片：`letters[::-1]`、`people[:i] + people[i+1:]`
- 增强赋值：`+=`、`//=` 等
- 字符串、列表、字典字面量

## 流程控制

- `if`、`elif`、`else`
- `for` 遍历字符串、列表、字典、`range(...)`
- `while` 循环
- 嵌套循环，例如二维列表遍历、异位词分组
- `continue` 跳过无效数据
- 在循环中维护下标，例如 `i = (i + k - 1) % len(people)`
- 提前 `return`

## 字符串

- 单引号、双引号、三引号字符串
- 遍历字符：`for c in text`
- `c.isalpha()` 判断字母
- `c.lower()` 转小写
- `text.split()` 按空白分词
- `' '.join(...)` 拼接字符串
- 切片反转：`text[::-1]`
- `len(text)`
- 字符串不可变，不能原地修改字符

## 文件读写

```python
with open(filename, mode='r', encoding='utf8') as f:
    for line in f:
        try:
            value = float(line)
        except ValueError:
            continue
```

- `open()` 支持文件名、模式和编码参数
- `with ... as ...` 自动关闭文件
- 文件对象可以直接逐行迭代
- 题目以读取为主；测试代码中出现过 `mode='w'` 和 `f.write(...)`

## 异常处理

```python
try:
    value = float(line)
except ValueError:
    continue

raise ValueError("n is out of range")
```

题目要求非法输入抛出 `ValueError` 时，必须主动检查，不能让它变成 `KeyError`、`IndexError` 或静默失败。

## 内置函数和标准库

- `len()`、`range()`、`sorted()`、`sum()`、`float()`、`list()`、`print()`
- `math.pi` 等数学常量和函数
- `copy.deepcopy()`
- 测试代码使用过元组拆包：`for n, expected in [(0, 'zero'), ...]`

列表、字典和栈的常用操作与性质见 [数据结构](../data-structures/README.md)。

材料中未出现类、继承、装饰器、生成器、lambda、类型注解、异步编程和第三方库；模型解答没有使用列表推导式。

## math 标准库

- `math` 是 Python 自带标准库，不需要安装
- 常用：`math.pi`、`math.sqrt`、`math.floor`、`math.ceil`、`math.pow`、`math.factorial`、`math.isclose`
- 非负数可以用 `a**0.5`；`(-4)**0.5` 得到复数，`math.sqrt(-4)` 抛出 `ValueError`
- `math` 不会消除浮点误差，比较浮点数时可以用 `math.isclose`
- 不要新建名为 `math.py` 的文件，否则会遮蔽标准库
