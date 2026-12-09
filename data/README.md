# 模拟 AI 眼镜公司数据库（镜界科技，虚构）

供第 2.6 课起的 SQL 练习使用。全部是程序生成的虚构数据。

- `ai_glasses.sql`：建库脚本（7 张表：products、sales、bom、inventory、expenses、vouchers、assets）
- `gen.py`：生成脚本

Python 里使用：

```python
import sqlite3
conn = sqlite3.connect("glasses.db")
conn.executescript(open("ai_glasses.sql", encoding="utf-8").read())
```
