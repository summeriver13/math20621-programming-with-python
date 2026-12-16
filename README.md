# MATH20621 Programming with Python

曼彻斯特大学 MATH20621 Programming with Python 课程的题解与复习资料。原题 PDF 仅保存在本地，不入库；仓库收录按主题整理的笔记和习题解答。

## 目录

- [syntax](syntax/README.md)：Python 语法、文件读写、异常处理与 `math` 标准库
- [algorithms](algorithms/README.md)：题型与算法模式、复杂度、易错点和扩展设计
- [data-structures](data-structures/README.md)：数据类型、容器操作、栈与模拟环形结构
- [exercises](exercises/README.md)：习题项目，当前收录 2026-7 随堂测试 3 套练习卷

## 约定

- `syntax/`、`algorithms/`、`data-structures/`：按主题维护复习笔记
- `exercises/`：按学年和考核组织习题，每套试卷一个目录，包含 `README.md`（题目摘要、分值、思路与易错点）和 `solution.py`（完整可运行解答）

原题 PDF 保持在仓库根目录，由 `.gitignore` 忽略。运行单套解答：

```bash
uv run --no-project python exercises/2026-7/in-class-test/practice-paper-1/solution.py
```

## 同类课程仓库参考

以下非官方仓库同样围绕曼彻斯特大学 MATH20621 Programming with Python，可作为课程作业形式和仓库组织的参考：

- [Derrickdc02/MATH20621-coursework](https://github.com/Derrickdc02/MATH20621-coursework)：三次 coursework 与说明文档
- [conkabfc/math20621](https://github.com/conkabfc/math20621)：按周整理的 Python 练习脚本
- [AnotherAlexHere2/MATH20621](https://github.com/AnotherAlexHere2/MATH20621)：第 2 周练习脚本
- [j20x8n/MATH20621](https://github.com/j20x8n/MATH20621)：coursework 题目说明
- [YechengChu/MATH20621_2019_cw](https://github.com/YechengChu/MATH20621_2019_cw)：Connect4 课程作业

这些仓库以课程作业或练习代码为主；本仓库侧重按语法、算法和数据结构整理的复习笔记及三套练习卷题解。
