# csv-stats

读取 `sales.csv`，按部门汇总销售额，按合计从大到小输出，并写入 `summary.txt`。

## 怎么跑

需要 Python 3.12 和本目录下的 `.venv` 虚拟环境。

    .\.venv\Scripts\python.exe analyze.py

## 输出

    appliance      4556.00
    digital        3196.00
    book            317.80

    rows=12 top=appliance

## 文件说明

- `analyze.py`：主程序，按部门汇总并输出报表
- `mini.py`：最小版本（12 行，方便入门阅读）
- `num_demo.py`：for / if 遍历与筛选练习
- `day2.py`：字符串与数字的区别练习
- `sales.csv`：示例数据（12 条销售记录）

## 技术点

Python 3.12 · csv.DictReader · Decimal 精确计算 · pathlib · f-string 格式化 · Git

-作者：周楠