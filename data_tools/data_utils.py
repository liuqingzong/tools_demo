"""
Data aggregation and grouping utilities.
"""

from typing import Any
from collections import defaultdict


def aggregate(
    data: list[dict],
    group_by: list[str] | None = None,
    aggregations: dict[str, dict[str, str]] | None = None,
    sort_by: list[dict] | None = None,
) -> list[dict]:
    """
    对JSON对象列表进行分组统计和排序。

    Args:
        data: JSON对象列表
        group_by: 分组字段列表，如 ["category", "region"]
        aggregations: 聚合配置，格式为 {字段: {聚合函数: 别名}}
                     如 {"amount": {"sum": "total_amount", "avg": "avg_amount"}, "id": {"count": "cnt"}}
                     支持的聚合函数: count, sum, avg, max, min
        sort_by: 排序配置，格式为 [{"field": "xxx", "order": "asc|desc"}, ...]
                优先级: 先按第一个排序，再按第二个...

    Returns:
        分组统计时: 返回包含分组字段和聚合值的对象列表
        排序时: 返回排序后的原数据列表
    """
    if not data:
        return []

    # 纯排序场景（无分组）
    if not group_by or len(group_by) == 0:
        if sort_by:
            return _sort(data, sort_by)
        return data

    # 分组聚合
    groups = defaultdict(list)
    for item in data:
        key = tuple(item.get(field) for field in group_by)
        groups[key].append(item)

    result = []
    for key, items in groups.items():
        record = {field: key[i] for i, field in enumerate(group_by)}

        if aggregations:
            for field, ops in aggregations.items():
                values = [item.get(field) for item in items if field in item]
                for op, alias in ops.items():
                    record[alias] = _aggregate(values, op)

        result.append(record)

    # 对分组结果进行排序
    if sort_by:
        result = _sort(result, sort_by)

    return result


def _aggregate(values: list[Any], op: str) -> Any:
    """执行单个聚合操作。"""
    if not values:
        return None

    numeric_values = [v for v in values if isinstance(v, (int, float))]
    if op in ("sum", "avg", "max", "min") and not numeric_values:
        return None

    if op == "count":
        return len(values)
    elif op == "sum":
        return sum(numeric_values)
    elif op == "avg":
        return sum(numeric_values) / len(numeric_values)
    elif op == "max":
        return max(numeric_values)
    elif op == "min":
        return min(numeric_values)
    return None


def _sort(data: list[dict], sort_config: list[dict]) -> list[dict]:
    """根据配置对数据进行排序。"""
    def get_sort_key(item):
        keys = []
        for cfg in sort_config:
            field = cfg.get("field")
            order = cfg.get("order", "asc").lower()
            value = item.get(field)
            # 升序时value在前，降序时取反
            keys.append((value, -value) if order == "desc" else (value, value))
        return tuple(keys[0] for keys in keys)

    return sorted(data, key=get_sort_key)


if __name__ == "__main__":
    # 示例用法
    data = [
        {"category": "A", "region": "北", "amount": 100, "name": "x"},
        {"category": "A", "region": "北", "amount": 200, "name": "y"},
        {"category": "A", "region": "南", "amount": 150, "name": "z"},
        {"category": "B", "region": "北", "amount": 300, "name": "w"},
        {"category": "B", "region": "南", "amount": 250, "name": "u"},
    ]

    # 按category分组，求和与计数
    result1 = aggregate(data, group_by=["category"], aggregations={"amount": {"sum": "total_amount", "count": "cnt"}})
    print("按category分组:", result1)

    # 按category+region分组，求和与平均值
    result2 = aggregate(data, group_by=["category", "region"], aggregations={"amount": {"sum": "total", "avg": "average"}})
    print("按category+region分组:", result2)

    # 纯排序
    result3 = aggregate(data, sort_by=[{"field": "amount", "order": "desc"}])
    print("按amount降序:", result3)

    # 分组后排序
    result4 = aggregate(data, group_by=["region"], aggregations={"amount": {"sum": "total"}}, sort_by=[{"field": "total", "order": "desc"}])
    print("按region分组并按total降序:", result4)
