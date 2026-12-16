# 算法

根据 2026-7 的 3 套 [随堂测试练习卷](../exercises/2026-7/in-class-test/README.md) 整理，共 12 道函数题。题目组织见 [习题项目](../exercises/README.md)，语法和数据结构分别见 [Python 语法](../syntax/README.md) 与 [数据结构](../data-structures/README.md)。

## 三套练习卷与算法分类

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

## 题目专项要点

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
