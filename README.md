# python-uk

MATH20621 Python 题解仓库。原题 PDF 仅保存在本地，不入库；仓库收录整理后的题解与要点。

## 目录

- [2026-7/in-class-test](2026-7/in-class-test/README.md)：随堂测试练习卷 1–3
  - [study-notes.md](2026-7/in-class-test/study-notes.md)：考试范围推测、算法分类、Python 语法与数据结构总结

## 约定

每套试卷一个目录：

- `README.md`：题目摘要、分值、思路与易错点
- `solution.py`：完整可运行解答

原题 PDF 保持在仓库根目录，由 `.gitignore` 忽略。运行单套解答：

```bash
uv run --no-project python 2026-7/in-class-test/practice-paper-1/solution.py
```
