"""
JSON filter utilities.
"""


def filter_fields(
    data: list[dict],
    keep_fields: list[str] | None = None,
) -> list[dict]:
    """
    过滤JSON对象列表，只保留指定字段。

    Args:
        data: JSON对象列表
        keep_fields: 需要保留的字段列表，若为None或空列表则返回原数据

    Returns:
        只包含指定字段的JSON对象列表
    """
    if not data:
        return []
    if not keep_fields:
        return data

    return [{k: item[k] for k in keep_fields if k in item} for item in data]


if __name__ == "__main__":
    data = [
        {"name": "张三", "age": 25, "city": "北京", "score": 90},
        {"name": "李四", "age": 30, "city": "上海", "score": 85},
    ]

    print(filter_fields(data, ["name", "age"]))
    print(filter_fields(data, []))
