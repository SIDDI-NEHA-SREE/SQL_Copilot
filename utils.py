import re

def split_requests(text: str):
    # Newline is the preferred separator. Semicolons are treated as separators only
    # when the input is plain-language prose, not when likely SQL text is present.
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    if len(lines) > 1:
        return lines
    line = lines[0] if lines else ""
    if ";" in line and not re.search(r"\b(select|insert|update|delete|create|alter|drop)\b", line, re.I):
        return [x.strip() for x in line.split(";") if x.strip()]
    return [line] if line else []

def make_sql_file(results, dialect):
    body = [f"-- SQL Copilot export | Dialect: {dialect}", "-- Review and test before running.", ""]
    for i, item in enumerate(results, 1):
        body.extend([f"-- {i}. {item['request']}", item.get("sql") or f"-- ERROR: {item.get('error','No SQL generated')}", ""])
    return "\n".join(body)
