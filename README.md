# Data Tools

JSON数据处理工具包，提供分组统计、字段过滤、Markdown表格生成等功能。

## 安装

```bash
pip install -e .
```

## 模块说明

### data_utils - 数据聚合与统计

```python
from data_tools import aggregate

data = [
    {"category": "A", "region": "北", "amount": 100},
    {"category": "A", "region": "北", "amount": 200},
    {"category": "B", "region": "南", "amount": 150},
]

# 按category分组，求和与计数
aggregate(data, group_by=["category"], aggregations={"amount": {"sum": "total", "count": "cnt"}})
# [{'category': 'A', 'total': 300, 'cnt': 2}, {'category': 'B', 'total': 150, 'cnt': 1}]

# 支持的聚合函数: count, sum, avg, max, min

# 纯排序
aggregate(data, sort_by=[{"field": "amount", "order": "desc"}])

# 分组后排序
aggregate(data, group_by=["region"], aggregations={"amount": {"sum": "total"}},
          sort_by=[{"field": "total", "order": "desc"}])
```

### filter_utils - 字段过滤

```python
from data_tools import filter_fields

data = [{"name": "张三", "age": 25, "city": "北京", "score": 90}]

# 只保留指定字段
filter_fields(data, ["name", "age"])
# [{"name": "张三", "age": 25}]

# 传入空列表或None返回原数据
filter_fields(data, [])
# [{"name": "张三", "age": 25, "city": "北京", "score": 90}]
```

### table_utils - Markdown表格生成

```python
from data_tools import to_markdown_table

data = [
    {"name": "张三", "age": 25, "city": "北京"},
    {"name": "李四", "age": 30, "city": "上海"},
]

# 无映射，使用字段名作为表头
to_markdown_table(data)
# | name | age | city |
# | --- | --- | --- |
# | 张三 | 25 | 北京 |
# | 李四 | 30 | 上海 |

# 使用field_map自定义表头和列顺序
to_markdown_table(data, {"name": "姓名", "city": "城市", "age": "年龄"})
# | 姓名 | 城市 | 年龄 |
# | --- | --- | --- |
# | 张三 | 北京 | 25 |
# | 李四 | 上海 | 30 |
```

## 导出列表

| 函数 | 模块 | 说明 |
|------|------|------|
| `aggregate` | data_utils | 分组统计与排序 |
| `filter_fields` | filter_utils | 字段过滤 |
| `to_markdown_table` | table_utils | 生成Markdown表格 |
