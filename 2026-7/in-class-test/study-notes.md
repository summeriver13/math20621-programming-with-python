# MATH20621 随堂测试复习笔记

依据 2026-7 的 3 套练习卷整理。原题 PDF 只保存在本地，不随仓库提交；每套题的摘要见对应目录的 `README.md`。以下范围是根据现有材料做的推测，不是官方大纲。

## 1. 考试形式与范围推测

三套练习卷的结构一致：

- 每套 4 道函数题，共 40 分
- 分值固定为 5 + 8 + 12 + 15
- 题目给出函数名、参数、返回类型和例子，要求返回结果而不是打印
- 通常不需要 `input()`、命令行交互或完整程序入口
- 标准答案注释说明：考试不需要写注释，不需要写自测和测试代码，这些不评分

高概率考试范围：

1. 函数接口：`def`、位置参数、默认参数、返回值、准确函数名
2. 基础类型：`int`、`float`、`bool`、`str`、`list`、嵌套列表、`dict`
3. 运算和条件：算术运算、`//`、`%`、`**`、比较、`and`/`or`/`not`、`if/elif/else`
4. 循环：`for`、`while`、嵌套循环、`continue`、提前 `return`
5. 字符串：遍历、切片、`isalpha`、`lower`、`split`、`join`
6. 容器：列表追加和切片、嵌套列表复制、字典分组、排序和并列处理
7. 文件：`open`、`with`、逐行读取、`float()` 转换、无效行跳过
8. 异常：`try/except ValueError`、按题目要求 `raise ValueError`
9. 标准库 `math` 和 `copy`，其中 `copy.deepcopy` 用于二维列表
10. 常见算法模式：公式计算、规则分支、哈希分组、贪心、栈和模拟

## 2. 三套练习卷与算法分类

| 试卷 | 题号 | 函数 | 算法模式 | 核心做法 | 复杂度 |
| --- | --- | --- | --- | --- | --- |
| Paper 1 | 1 | `cone_volume` | 公式直接计算 | 圆锥体积公式，使用 `math.pi` | O(1) |
| Paper 1 | 2 | `is_palindrome` | 字符串处理 | 只保留字母、转小写、反转比较 | O(n) |
| Paper 1 | 3 | `anagram_groups` | 哈希分组 | 排序后的字母串作字典键，按原顺序收集 | O(n·k log k) |
| Paper 1 | 4 | `number_to_words` | 规则编码、查表 | 基础词字典加百位、十位组合规则，越界抛异常 | 0–999 为 O(1) |
| Paper 2 | 1 | `geometric_sum` | 公式直接计算 | 等比数列求和公式，默认参数 `n=10` | O(1) |
| Paper 2 | 2 | `mean_reading` | 文件遍历、容错统计 | 逐行读取，`try/except ValueError`，累加求平均 | O(文件行数) |
| Paper 2 | 3 | `wrap_text` | 贪心分组 | 按空格分词，尽量往当前行放单词 | O(字符数) |
| Paper 2 | 4 | `balanced` | 栈 | 左括号入栈，右括号检查栈顶 | O(n) |
| Paper 3 | 1 | `is_leap_year` | 条件规则、取模 | 按整除条件返回布尔值 | O(1) |
| Paper 3 | 2 | `clip` | 二维数组遍历、复制 | 深拷贝后逐格裁剪，不修改原列表 | O(R×C) |
| Paper 3 | 3 | `top_students` | 字典聚合、排序 | 求平均分，找并列最高分，姓名排序 | O(总成绩数 + s log s) |
| Paper 3 | 4 | `elimination_order` | 模拟 | 列表加下标取模，删除出列者 | O(n²) |

按分值理解题型：

- 5 分：公式直接翻译或简单规则判断
- 8 分：基础数据遍历、字符串过滤、文件读取和边界处理
- 12 分：列表或字典的组合操作，强调输出顺序和过滤条件
- 15 分：规则拆分、栈或状态模拟

归纳出的 10 类问题：公式计算、条件判断和取模、字符串处理、哈希分组、字典查表、文件容错统计、贪心、栈、二维列表处理、模拟。

目前材料没有出现：递归、二分查找、动态规划、树、图、广度优先搜索、深度优先搜索、双指针。排序不要求手写，直接使用 `sorted` 或 `list.sort`。

## 3. Python 语法清单

### 函数和模块

- `def` 定义函数
- 位置参数和默认参数，例如 `def geometric_sum(a, r, n=10)`
- `return` 返回布尔值、数字、字符串、列表
- 函数调用和嵌套调用
- `import math`、`import copy`
- 注释 `#` 和三引号文档字符串
- `if __name__ == "__main__"` 只用于本地自测，不是题目要求

### 变量、运算符和表达式

- 赋值和重新赋值
- 算术运算：`+`、`-`、`*`、`/`、`//`、`%`、`**`
- 比较运算：`==`、`!=`、`<`、`<=`、`>`、`>=`
- 逻辑运算：`and`、`or`、`not`
- 成员判断：`in`、`not in`
- 下标访问：`small[n]`、`words[i]`、`row[c]`
- 切片：`letters[::-1]`、`people[:i] + people[i+1:]`
- 增强赋值：`+=`、`//=` 等
- 字符串、列表、字典字面量

### 流程控制

- `if`、`elif`、`else`
- `for` 遍历字符串、列表、字典、`range(...)`
- `while` 循环
- 嵌套循环，例如二维列表遍历、异位词分组
- `continue` 跳过无效数据
- 在循环中维护下标，例如 `i = (i + k - 1) % len(people)`
- 提前 `return`

### 字符串

- 单引号、双引号、三引号字符串
- 遍历字符：`for c in text`
- `c.isalpha()` 判断字母
- `c.lower()` 转小写
- `text.split()` 按空白分词
- `' '.join(...)` 拼接字符串
- 切片反转：`text[::-1]`
- `len(text)`
- 字符串不可变，不能原地修改字符

### 列表和字典

```python
groups = []
groups.append(word)
words[i]
sorted(words)
list(range(1, n + 1))

groups = {}
if key in groups:
    groups[key].append(word)
else:
    groups[key] = [word]

for key in groups:
    ...

for name, student_marks in marks.items():
    ...

match = {')': '(', ']': '[', '}': '{'}
```

- 字典用键访问值，用 `in` 判断键是否存在
- 字典值可以是列表，例如异位词组、学生成绩列表
- `dict.items()` 遍历键值对
- 字典保持插入顺序，分组结果能按首次出现顺序输出
- 列表末尾可以当栈使用

### 文件读写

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

### 异常处理

```python
try:
    value = float(line)
except ValueError:
    continue

raise ValueError("n is out of range")
```

题目要求非法输入抛出 `ValueError` 时，必须主动检查，不能让它变成 `KeyError`、`IndexError` 或静默失败。

### 内置函数和标准库

- `len()`、`range()`、`sorted()`、`sum()`、`float()`、`list()`、`print()`
- `math.pi` 等数学常量和函数
- `copy.deepcopy()`
- 测试代码使用过元组拆包：`for n, expected in [(0, 'zero'), ...]`

材料中未出现类、继承、装饰器、生成器、lambda、类型注解、异步编程和第三方库；模型解答没有使用列表推导式。

## 4. 数据结构清单

| 数据结构 | 题目中的用途 | 主要操作 |
| --- | --- | --- |
| `int` | 数字拆分、取模、计数、索引 | `//`、`%`、`+`、比较 |
| `float` | 数学公式、文件读数、平均值 | 算术运算、`float()` 转换 |
| `bool` | 回文、括号匹配、闰年判断 | 表达式直接作为返回值 |
| `str` | 回文、括号、文本折行、数字转英文 | 遍历、切片、`split`、`join`、`isalpha`、`lower` |
| `list` | 单词列表、分组结果、行列表、人员圈 | 下标、切片、`append`、拼接、排序、遍历 |
| `dict` | 异位词分组、数字词表、学生成绩 | 查键、赋值、`in`、`items()`、遍历 |
| 嵌套列表 | 二维网格、分组结果 | 双层遍历、深拷贝、原地赋值 |
| `tuple` | 自测用例中的成对数据 | 解包 |
| 文件对象 | 逐行读取读数 | 迭代、上下文管理 |
| 列表实现的栈 | 括号匹配 | 末尾 `append`、检查末尾、删除末尾 |
| 逻辑环形结构 | 约瑟夫环 | 列表加取模模拟，不是真的循环链表 |

关键性质和复杂度：

- 列表是有序可变序列；下标和末尾追加快，按下标删除、切片、拼接和成员判断较慢
- 嵌套列表使用 `[:]` 或 `list()` 只是浅拷贝，内部行仍然共享；需要独立副本时用 `copy.deepcopy`
- 字典是键值映射，平均查找和插入为常数级；Python 3.7+ 保持插入顺序
- 字符串不可变；循环里反复 `+=` 在长文本下可能变慢，大量拼接可用列表收集后再 `join`
- 栈直接用列表末尾操作即可，不必自己定义类
- 约瑟夫环用列表模拟时，每次删除都会移动元素，总时间复杂度为 O(n²)，题目规模下可以接受

## 5. 题目专项要点

### 异位词分组

- 用排序后的字母串作为字典键，例如 `''.join(sorted(word))`
- 按输入顺序遍历单词，字典值列表自然保持组内顺序
- 只返回长度至少为 2 的组
- 字典插入顺序保证组间按首次出现顺序排列
- 嵌套扫描写法会重复产生同一组，还会包含单个词的组；输入单词本身不应带额外空格
- 高概率考点包括准确函数名 `anagram_groups`、参数 `words` 和返回类型

### 数字转英文

规则必须先拆清楚：

- 0–19 直接查字典
- 20–99：整十数查字典；非整十数为“整十数 + 连字符 + 个位数”
- 100–999：`<百位数> hundred`；后两位非零时加 `and` 和两位数字的写法
- 100 输出 `one hundred`，105 输出 `one hundred and five`
- 小于 0 或大于 999 时抛出 `ValueError`

字典只保存基础词汇（0–19 和整十数），不要把 0–999 的完整答案写成一个巨大字典。

扩展到更大的整数时，可以按每三位一组处理：

```python
ONES = {
    0: "zero", 1: "one", 2: "two", 3: "three", 4: "four",
    5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
    10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen",
    14: "fourteen", 15: "fifteen", 16: "sixteen",
    17: "seventeen", 18: "eighteen", 19: "nineteen",
}

TENS = {
    2: "twenty", 3: "thirty", 4: "forty", 5: "fifty",
    6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety",
}

SCALES = (
    "", "thousand", "million", "billion", "trillion", "quadrillion",
    "quintillion", "sextillion", "septillion", "octillion", "nonillion",
    "decillion",
)


def _under_100(n):
    if n < 20:
        return ONES[n]
    prefix = TENS[n // 10]
    if n % 10 == 0:
        return prefix
    return prefix + "-" + ONES[n % 10]


def _under_1000(n):
    hundreds, rest = divmod(n, 100)
    parts = []
    if hundreds:
        parts.append(ONES[hundreds] + " hundred")
    if rest:
        if hundreds:
            parts.append("and")
        parts.append(_under_100(rest))
    return " ".join(parts)


def number_to_words_large(n):
    if n < 0:
        raise ValueError("negative numbers are not supported")
    if n == 0:
        return ONES[0]

    chunks = []
    scale_index = 0
    while n > 0:
        n, chunk = divmod(n, 1000)
        if chunk:
            if scale_index >= len(SCALES):
                raise ValueError("number is too large")
            scale = SCALES[scale_index]
            words = _under_1000(chunk)
            chunks.append(words + (" " + scale if scale else ""))
        scale_index += 1
    return " ".join(reversed(chunks))
```

- 0 要单独处理
- 被跳过的零组不能输出 `zero`
- 跨组是否加 `and` 需要先固定规则；上例只在组内保留原题规则的 `and`
- 超出量级表范围应明确报错，或改用成熟库实现
- 负数符号应单独处理，不要混进三位分组逻辑

### 约瑟夫环

- 属于模拟和组合算法，不是数论题
- 与“衔尾蛇”概念无关，只是同样使用环形结构
- 关键下标公式：`i = (i + k - 1) % len(people)`
- 删除当前人后，下一轮仍从同一下标继续
- `k` 可能大于当前人数，取模可以处理绕圈
- `n = 0` 返回空列表
- 标准做法是列表加取模；列表删除元素是 O(n)，总共 O(n²)

### math 标准库

- `math` 是 Python 自带标准库，不需要安装
- 常用：`math.pi`、`math.sqrt`、`math.floor`、`math.ceil`、`math.pow`、`math.factorial`、`math.isclose`
- 非负数可以用 `a**0.5`；`(-4)**0.5` 得到复数，`math.sqrt(-4)` 抛出 `ValueError`
- `math` 不会消除浮点误差，比较浮点数时可以用 `math.isclose`
- 不要新建名为 `math.py` 的文件，否则会遮蔽标准库

## 6. 自测与复习建议

优先按考试要求重写三套题，重点检查：

- 函数名、参数名、默认参数和返回类型
- 空字符串、空列表、空字典、没有有效数据等输入
- 非法范围和非法值的 `ValueError`
- 是否修改了题目要求不能修改的原数据
- 分组、排序和并列结果的顺序
- `k` 大于人数、默认参数不传等边界

考试时不必写注释、`main` 或自测函数，先把函数逻辑写对，再检查边界和异常。
