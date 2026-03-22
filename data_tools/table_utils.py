"""
Markdown table utilities.
"""


def to_markdown_table(
    data: list[dict],
    field_map: dict[str, str] | None = None,
) -> str:
    """
    将JSON对象列表转换为Markdown表格字符串。

    Args:
        data: JSON对象列表
        field_map: 字段映射关系，格式 {字段名: 表头名称}
                  如 {"name": "姓名", "age": "年龄"}
                  同时决定列的顺序
                  若为None，则使用JSON对象的字段名作为表头

    Returns:
        Markdown表格字符串
    """
    if not data:
        return ""

    # 确定列：优先使用field_map的顺序，其次使用第一个对象的字段顺序
    if field_map:
        columns = list(field_map.items())
    else:
        columns = [(k, k) for k in data[0].keys()]

    # 构建表头
    header = "| " + " | ".join(name for _, name in columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"

    # 构建数据行
    rows = []
    for item in data:
        row_values = []
        for field, _ in columns:
            value = item.get(field, "")
            # 处理值中的特殊字符
            str_value = str(value) if value is not None else ""
            str_value = str_value.replace("|", "\\|").replace("\n", " ")
            row_values.append(str_value)
        rows.append("| " + " | ".join(row_values) + " |")

    return "\n".join([header, separator] + rows)


if __name__ == "__main__":
    # 示例用法
    data = [
        {"name": "张三", "age": 25, "city": "北京"},
        {"name": "李四", "age": 30, "city": "上海"},
        {"name": "王五", "age": 28, "city": "北京"},
    ]

    # 无映射
    print(to_markdown_table(data))

    # 有映射
    print(to_markdown_table(data, {"name": "姓名", "city": "城市", "age": "年龄"}))
