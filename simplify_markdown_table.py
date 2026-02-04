#!/usr/bin/env python3
import re
import sys


def normalize_cell(cell):
    """Normalize whitespace inside a cell."""
    cleaned = cell.strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    cleaned = re.sub(r"\(\s+", "(", cleaned)
    cleaned = re.sub(r"\s+\)", ")", cleaned)
    return cleaned


def simplify_markdown_table(md_content):
    """
    将复杂的ASCII表格转换为简洁的Markdown表格
    """
    lines = md_content.split("\n")
    simplified_lines = []
    in_table = False
    table_rows = []

    for line in lines:
        # 检测表格边框线（包含+和-的行）
        if re.match(r"^[\+\-| ]+$", line):
            if "+" in line:  # 表格边框
                if table_rows:  # 处理已收集的表格行
                    simplified_lines.extend(convert_table_rows(table_rows))
                    table_rows = []
                continue
            elif "|" in line and "---" in line:  # 标准Markdown表格分隔线
                simplified_lines.append(line)
                continue
        elif "|" in line:  # 表格数据行
            # 清理多余的空白
            clean_line = "|" + "|".join(
                normalize_cell(cell) for cell in line.strip("|").split("|")
            ) + "|"
            table_rows.append(clean_line)
        else:
            if table_rows:
                simplified_lines.extend(convert_table_rows(table_rows))
                table_rows = []
            simplified_lines.append(line)

    if table_rows:
        simplified_lines.extend(convert_table_rows(table_rows))

    return "\n".join(simplified_lines)


def convert_table_rows(rows):
    """将收集的表格行转换为标准格式"""
    if len(rows) < 2:
        return rows

    # 确定列数
    col_count = rows[0].count("|") - 1

    # 创建表头分隔线
    separator = "|" + " | ".join(["---"] * col_count) + "|"

    return [rows[0], separator] + rows[1:]


# 使用示例
if __name__ == "__main__":
    input_file = (
        sys.argv[1]
        if len(sys.argv) > 1
        else r"C:\code\PythonProject\Table-单次给药-血常规检查_安全性分析集.md"
    )
    output_file = (
        sys.argv[2]
        if len(sys.argv) > 2
        else r"C:\code\PythonProject\Table-单次给药-血常规检查_安全性分析集_clean.md"
    )

    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    simplified = simplify_markdown_table(content)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(simplified)

    print(f"转换完成！原始字符数: {len(content)}，简化后: {len(simplified)}")
    print(
        f"字符数减少: {len(content) - len(simplified)} (约{((len(content) - len(simplified)) / len(content) * 100):.1f}%)"
    )
