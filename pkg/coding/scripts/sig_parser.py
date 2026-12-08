"""Parse Go function signatures from question READMEs and translate to Go/Python/JS/Java."""

from __future__ import annotations

import re

FUNC_RE = re.compile(
    r"^func\s+(?:\(([^)]+)\)\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)\s*(.*)$"
)


def to_snake(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def to_camel(name: str) -> str:
    if not name:
        return name
    return name[0].lower() + name[1:]


def split_top_level(text: str, sep: str = ",") -> list[str]:
    parts: list[str] = []
    cur: list[str] = []
    depth = 0
    for ch in text:
        if ch in "([{<":
            depth += 1
        elif ch in ")]}>":
            depth = max(0, depth - 1)
        if ch == sep and depth == 0:
            item = "".join(cur).strip()
            if item:
                parts.append(item)
            cur = []
        else:
            cur.append(ch)
    tail = "".join(cur).strip()
    if tail:
        parts.append(tail)
    return parts


def parse_params(raw_params: str) -> list[dict]:
    raw_params = raw_params.strip()
    if not raw_params:
        return []
    groups = split_top_level(raw_params, ",")
    parsed: list[tuple[list[str], str]] = []
    pending_names: list[str] = []
    for grp in groups:
        tokens = grp.split()
        if len(tokens) == 1:
            pending_names.append(tokens[0])
        else:
            name = tokens[0]
            gtype = " ".join(tokens[1:])
            names = pending_names + [name]
            pending_names = []
            parsed.append((names, gtype))
    if pending_names:
        for nm in pending_names:
            parsed.append(([nm], "any"))

    result: list[dict] = []
    for names, gtype in parsed:
        for nm in names:
            result.append(
                {
                    "name": nm,
                    "goType": gtype,
                    "pyType": go_to_py_type(gtype),
                    "jsType": go_to_js_type(gtype),
                    "javaType": go_to_java_type(gtype),
                    "placeholder": default_placeholder(gtype),
                }
            )
    return result


def go_to_py_type(t: str) -> str:
    t = t.strip()
    if t in ("int", "int32", "int64", "uint", "uint64", "byte", "rune"):
        return "int"
    if t in ("float32", "float64"):
        return "float"
    if t == "bool":
        return "bool"
    if t == "string":
        return "str"
    if t.startswith("[][]"):
        return f"list[list[{go_to_py_type(t[4:])}]]"
    if t.startswith("[]"):
        return f"list[{go_to_py_type(t[2:])}]"
    if t.startswith("map["):
        inner = t[4:]
        k, _, v = inner.partition("]")
        return f"dict[{go_to_py_type(k)}, {go_to_py_type(v)}]"
    clean = t.lstrip("*").split(".")[-1]
    return f"Optional[{clean}]" if t.startswith("*") else clean


def go_to_js_type(t: str) -> str:
    t = t.strip()
    if t in ("int", "int32", "int64", "uint", "uint64", "float32", "float64", "byte", "rune"):
        return "number"
    if t == "bool":
        return "boolean"
    if t == "string":
        return "string"
    if t.startswith("[][]"):
        return f"{go_to_js_type(t[4:])}[][]"
    if t.startswith("[]"):
        return f"{go_to_js_type(t[2:])}[]"
    if t.startswith("map["):
        return "Object"
    return t.lstrip("*").split(".")[-1]


def go_to_java_type(t: str) -> str:
    t = t.strip()
    if t in ("int", "int32"):
        return "int"
    if t in ("int64", "uint64"):
        return "long"
    if t in ("float32", "float64"):
        return "double"
    if t == "bool":
        return "boolean"
    if t == "string":
        return "String"
    if t == "byte":
        return "byte"
    if t == "rune":
        return "char"
    if t.startswith("[][]"):
        return f"{go_to_java_type(t[4:])}[][]"
    if t.startswith("[]"):
        return f"{go_to_java_type(t[2:])}[]"
    if t.startswith("map["):
        inner = t[4:]
        k, _, v = inner.partition("]")
        return f"Map<{_java_boxed(go_to_java_type(k))}, {_java_boxed(go_to_java_type(v))}>"
    return t.lstrip("*").split(".")[-1]


def _java_boxed(jt: str) -> str:
    return {
        "int": "Integer",
        "long": "Long",
        "double": "Double",
        "boolean": "Boolean",
        "byte": "Byte",
        "char": "Character",
    }.get(jt, jt)


def default_placeholder(t: str) -> str:
    t = t.strip()
    if t in ("int", "int32", "int64", "uint", "uint64"):
        return "0"
    if t in ("float32", "float64"):
        return "0.0"
    if t == "bool":
        return "true"
    if t == "string":
        return '"example"'
    if t.startswith("[][]"):
        return "[[1, 2], [3, 4]]"
    if t in ("[]string",):
        return '["a", "b"]'
    if t.startswith("[]"):
        return "[1, 2, 3]"
    if "TreeNode" in t:
        return "[1, 2, 3]"
    if "ListNode" in t:
        return "[1, 2, 3]"
    return "val"


def _format_return_py(ret: str) -> str:
    ret = ret.strip()
    if not ret:
        return "None"
    if ret.startswith("(") and ret.endswith(")"):
        parts = split_top_level(ret[1:-1], ",")
        return f"tuple[{', '.join(go_to_py_type(p.split()[-1]) for p in parts)}]"
    return go_to_py_type(ret)


def _format_return_java(ret: str) -> str:
    ret = ret.strip()
    if not ret:
        return "void"
    if ret.startswith("(") and ret.endswith(")"):
        parts = split_top_level(ret[1:-1], ",")
        return go_to_java_type(parts[0].split()[-1])
    return go_to_java_type(ret)


def extract_signatures(readme_body: str) -> list[dict]:
    sigs: list[dict] = []
    for m in re.finditer(r"```go\s*\n(.*?)```", readme_body, re.DOTALL):
        block = m.group(1)
        if "func " not in block:
            continue
        for raw_line in block.splitlines():
            line = raw_line.strip()
            fm = FUNC_RE.match(line)
            if not fm:
                continue
            recv, name, raw_params, raw_ret = fm.groups()
            params = parse_params(raw_params)
            py_name = to_snake(name)
            js_name = to_camel(name)
            java_name = to_camel(name)

            py_params = ", ".join(f"{to_snake(p['name'])}: {p['pyType']}" for p in params)
            if recv:
                py_params = f"self, {py_params}" if py_params else "self"
            js_params = ", ".join(to_camel(p["name"]) for p in params)
            java_params = ", ".join(f"{p['javaType']} {to_camel(p['name'])}" for p in params)

            sigs.append(
                {
                    "name": name,
                    "pyName": py_name,
                    "jsName": js_name,
                    "javaName": java_name,
                    "recv": recv or "",
                    "params": params,
                    "signatures": {
                        "go": line,
                        "python": f"def {py_name}({py_params}) -> {_format_return_py(raw_ret)}:",
                        "js": f"function {js_name}({js_params})",
                        "java": f"public {_format_return_java(raw_ret)} {java_name}({java_params})",
                    },
                }
            )
        if sigs:
            break
    return sigs
