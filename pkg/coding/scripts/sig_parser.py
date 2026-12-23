"""Parse Go function signatures from question pages and translate to Go/Python/JS/Java."""

from __future__ import annotations

import re
from pathlib import Path

FUNC_RE = re.compile(
    r"^func\s+(?:\(([^)]+)\)\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)\s*(.*)$"
)
STRUCT_RE = re.compile(r"^type\s+([A-Z][A-Za-z0-9_]*)\s+struct\s*\{(.*?)\n\}", re.MULTILINE | re.DOTALL)
ALIAS_RE = re.compile(r"^type\s+([A-Z][A-Za-z0-9_]*)\s+([a-zA-Z0-9_\[\]\*\.]+)\s*$", re.MULTILINE)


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
    if t == "error":
        return "Optional[Exception]"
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


def _strip_type_modifiers(t: str) -> str:
    t = t.strip()
    while t.startswith("*") or t.startswith("[]"):
        if t.startswith("*"):
            t = t[1:].strip()
        elif t.startswith("[]"):
            t = t[2:].strip()
    m = re.match(r"^\[\d+\](.+)$", t)
    if m:
        return _strip_type_modifiers(m.group(1))
    if "[" in t and t.endswith("]"):
        t = t[: t.index("[")]
    return t.split(".")[-1]


def _scan_go_types(qdir: Path | None) -> dict[str, dict]:
    if qdir is None or not qdir.is_dir():
        return {}
    found: dict[str, dict] = {}
    for go_file in sorted(qdir.glob("*.go")):
        name = go_file.name
        if name == "main.go" or name.endswith("_test.go") or name.startswith("example"):
            continue
        src = go_file.read_text(encoding="utf-8")
        for m in STRUCT_RE.finditer(src):
            sname, body = m.group(1), m.group(2)
            fields: list[tuple[str, str]] = []
            for raw_line in body.splitlines():
                line = raw_line.split("//", 1)[0].strip()
                if not line:
                    continue
                parts = line.split()
                if len(parts) >= 2 and parts[0][0].isupper():
                    fields.append((parts[0], " ".join(parts[1:])))
            found[sname] = {"kind": "struct", "name": sname, "fields": fields}
        for m in ALIAS_RE.finditer(src):
            aname, base = m.group(1), m.group(2)
            if base != "struct" and aname not in found:
                found[aname] = {"kind": "alias", "name": aname, "base": base}
    return found


BUILTIN_TYPE_DEFS: dict[str, dict[str, str]] = {
    "TreeNode": {
        "go": "type TreeNode struct {\n\tVal   int\n\tLeft  *TreeNode\n\tRight *TreeNode\n}",
        "python": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right",
        "js": "class TreeNode {\n  constructor(val = 0, left = null, right = null) {\n    this.val = val;\n    this.left = left;\n    this.right = right;\n  }\n}",
        "java": "class TreeNode {\n    int val;\n    TreeNode left;\n    TreeNode right;\n    TreeNode() {}\n    TreeNode(int val) { this.val = val; }\n    TreeNode(int val, TreeNode left, TreeNode right) {\n        this.val = val;\n        this.left = left;\n        this.right = right;\n    }\n}",
    },
    "TreeNodeGeneric": {
        "go": "type TreeNode[T any] struct {\n\tVal   T\n\tLeft  *TreeNode[T]\n\tRight *TreeNode[T]\n}",
        "python": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right",
        "js": "class TreeNode {\n  constructor(val = 0, left = null, right = null) {\n    this.val = val;\n    this.left = left;\n    this.right = right;\n  }\n}",
        "java": "class TreeNode {\n    int val;\n    TreeNode left;\n    TreeNode right;\n    TreeNode() {}\n    TreeNode(int val) { this.val = val; }\n    TreeNode(int val, TreeNode left, TreeNode right) {\n        this.val = val;\n        this.left = left;\n        this.right = right;\n    }\n}",
    },
    "ListNode": {
        "go": "type ListNode struct {\n\tVal  int\n\tNext *ListNode\n}",
        "python": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next",
        "js": "class ListNode {\n  constructor(val = 0, next = null) {\n    this.val = val;\n    this.next = next;\n  }\n}",
        "java": "class ListNode {\n    int val;\n    ListNode next;\n    ListNode() {}\n    ListNode(int val) { this.val = val; }\n    ListNode(int val, ListNode next) {\n        this.val = val;\n        this.next = next;\n    }\n}",
    },
}


def _render_local_type_def(
    info: dict, is_receiver: bool, local_types: dict[str, dict]
) -> dict[str, str]:
    name = info["name"]
    if info["kind"] == "alias":
        base = info["base"]
        return {
            "go": f"type {name} {base}",
            "python": f"{name} = {go_to_py_type(base)}",
            "js": f"// {name}: {go_to_js_type(base)}",
            "java": f"// {name}: {go_to_java_type(base)}",
        }
    fields = info.get("fields", [])
    if is_receiver or not fields:
        return {
            "go": f"type {name} struct {{\n\t\n}}",
            "python": f"class {name}:\n    pass",
            "js": f"class {name} {{\n  \n}}",
            "java": f"class {name} {{\n    \n}}",
        }
    go_fields = "\n".join(f"\t{fname} {ftype}" for fname, ftype in fields)

    def _py_field_default(ftype: str) -> str:
        if ftype.startswith("[]") or ftype.startswith("map["):
            return "None"
        return default_placeholder_for_lang(ftype, "python", local_types)

    def _js_field_default(ftype: str) -> str:
        if ftype.startswith("[]"):
            return "[]"
        if ftype.startswith("map["):
            return "{}"
        return default_placeholder_for_lang(ftype, "js", local_types)

    py_params = ", ".join(
        f"{to_snake(fname)}: {go_to_py_type(ftype)} = {_py_field_default(ftype)}"
        for fname, ftype in fields
    )
    py_assigns = "\n".join(f"        self.{to_snake(fname)} = {to_snake(fname)}" for fname, _ in fields)
    js_params = ", ".join(
        f"{to_camel(fname)} = {_js_field_default(ftype)}"
        for fname, ftype in fields
    )
    js_assigns = "\n".join(f"    this.{to_camel(fname)} = {to_camel(fname)};" for fname, _ in fields)
    java_fields = "\n".join(f"    {go_to_java_type(ftype)} {to_camel(fname)};" for fname, ftype in fields)
    java_ctor_params = ", ".join(f"{go_to_java_type(ftype)} {to_camel(fname)}" for fname, ftype in fields)
    java_assigns = "\n".join(f"        this.{to_camel(fname)} = {to_camel(fname)};" for fname, _ in fields)
    return {
        "go": f"type {name} struct {{\n{go_fields}\n}}",
        "python": f"class {name}:\n    def __init__(self, {py_params}):\n{py_assigns}",
        "js": f"class {name} {{\n  constructor({js_params}) {{\n{js_assigns}\n  }}\n}}",
        "java": (
            f"class {name} {{\n{java_fields}\n"
            f"    {name}() {{}}\n"
            f"    {name}({java_ctor_params}) {{\n{java_assigns}\n    }}\n}}"
        ),
    }


def _collect_type_defs(
    raw_types: list[str],
    recv_type: str,
    local_types: dict[str, dict],
) -> dict[str, str]:
    ordered: list[str] = []
    seen: set[str] = set()

    def visit(raw_t: str) -> None:
        raw_t = raw_t.strip()
        if not raw_t:
            return
        if "ds.TreeNode[" in raw_t:
            if "TreeNodeGeneric" not in seen:
                seen.add("TreeNodeGeneric")
                ordered.append("TreeNodeGeneric")
            return
        base = _strip_type_modifiers(raw_t)
        if base in ("TreeNode", "ListNode"):
            if base not in seen:
                seen.add(base)
                ordered.append(base)
            return
        if base in local_types and base not in seen:
            seen.add(base)
            info = local_types[base]
            if info["kind"] == "struct" and base != recv_type:
                for _, ftype in info.get("fields", []):
                    visit(ftype)
            ordered.append(base)
        elif base == recv_type and base and base not in seen:
            seen.add(base)
            ordered.append(base)

    if recv_type:
        visit(recv_type)
    for rt in raw_types:
        visit(rt)

    if not ordered:
        return {}

    predefined_blocks: dict[str, list[str]] = {"go": [], "python": [], "js": [], "java": []}
    recv_blocks: dict[str, list[str]] = {"go": [], "python": [], "js": [], "java": []}
    for key in ordered:
        is_recv = key == recv_type
        if key in BUILTIN_TYPE_DEFS:
            tdef = BUILTIN_TYPE_DEFS[key]
        else:
            info = local_types.get(key, {"kind": "struct", "name": key, "fields": []})
            tdef = _render_local_type_def(info, is_receiver=is_recv, local_types=local_types)
        target = recv_blocks if is_recv else predefined_blocks
        for lang_key in ("go", "python", "js", "java"):
            target[lang_key].append(tdef[lang_key])

    result: dict[str, str] = {}
    for lang_key in ("go", "python", "js", "java"):
        parts: list[str] = []
        if predefined_blocks[lang_key]:
            label = "Predefined structures:" if len(predefined_blocks[lang_key]) > 1 else "Predefined structure:"
            comment = f"# {label}" if lang_key == "python" else f"// {label}"
            parts.append(comment + "\n" + "\n\n".join(predefined_blocks[lang_key]))
        if recv_blocks[lang_key]:
            parts.append("\n\n".join(recv_blocks[lang_key]))
        if parts:
            result[lang_key] = "\n\n".join(parts)
    return result


def default_placeholder_for_lang(
    t: str,
    lang: str,
    local_types: dict[str, dict],
    depth: int = 0,
) -> str:
    t = t.strip()
    if t in ("int", "int32", "int64", "uint", "uint64"):
        return "0"
    if t in ("float32", "float64"):
        return "0.0"
    if t == "byte":
        return "'a'" if lang == "go" else ("(byte) 0" if lang == "java" else "0")
    if t == "rune":
        return "'a'"
    if t == "bool":
        return "True" if lang == "python" else "true"
    if t == "string":
        return '"example"'
    if t == "io.Writer":
        return {"go": "&bytes.Buffer{}", "python": "io.StringIO()", "js": "[]", "java": "new StringWriter()"}[lang]
    if "ds.TreeNode[" in t:
        return {
            "go": "&ds.TreeNode[int]{Val: 1, Left: &ds.TreeNode[int]{Val: 2}, Right: &ds.TreeNode[int]{Val: 3}}",
            "python": "TreeNode(1, TreeNode(2), TreeNode(3))",
            "js": "new TreeNode(1, new TreeNode(2), new TreeNode(3))",
            "java": "new TreeNode(1, new TreeNode(2), new TreeNode(3))",
        }[lang]
    if "TreeNode" in t:
        return {
            "go": "&TreeNode{Val: 1, Left: &TreeNode{Val: 2}, Right: &TreeNode{Val: 3}}",
            "python": "TreeNode(1, TreeNode(2), TreeNode(3))",
            "js": "new TreeNode(1, new TreeNode(2), new TreeNode(3))",
            "java": "new TreeNode(1, new TreeNode(2), new TreeNode(3))",
        }[lang]
    if "ListNode" in t:
        return {
            "go": "&ListNode{Val: 1, Next: &ListNode{Val: 2, Next: &ListNode{Val: 3}}}",
            "python": "ListNode(1, ListNode(2, ListNode(3)))",
            "js": "new ListNode(1, new ListNode(2, new ListNode(3)))",
            "java": "new ListNode(1, new ListNode(2, new ListNode(3)))",
        }[lang]
    if t.startswith("[][]"):
        inner = t[4:]
        if inner == "byte":
            return {"go": "[][]byte{{'a', 'b'}}", "python": '[["a", "b"]]', "js": '[["a", "b"]]', "java": "new byte[][]{{'a', 'b'}}"}[lang]
        if inner == "string":
            return 'new String[][]{{"a", "b"}}' if lang == "java" else '[["a", "b"]]'
        return "new int[][]{{1, 2}, {3, 4}}" if lang == "java" else "[[1, 2], [3, 4]]"
    if t.startswith("[][2]string"):
        return 'new String[][]{{"a", "b"}}' if lang == "java" else '[["a", "b"]]'
    if t.startswith("[]"):
        elem = t[2:]
        if elem == "string":
            return 'new String[]{"a", "b"}' if lang == "java" else '["a", "b"]'
        if elem == "byte":
            return {"go": "[]byte{'a', 'b'}", "python": '["a", "b"]', "js": '["a", "b"]', "java": "new byte[]{'a', 'b'}"}[lang]
        base_elem = _strip_type_modifiers(elem)
        if base_elem in local_types and depth < 2:
            elem_val = default_placeholder_for_lang(elem, lang, local_types, depth + 1)
            if lang == "go":
                return f"[]{elem}{{{elem_val}}}"
            if lang == "java":
                return f"new {base_elem}[]{{{elem_val}}}"
            return f"[{elem_val}]"
        return "new int[]{1, 2, 3}" if lang == "java" else "[1, 2, 3]"

    base = _strip_type_modifiers(t)
    if base in local_types and depth < 3:
        info = local_types[base]
        if info["kind"] == "alias":
            base_val = default_placeholder_for_lang(info["base"], lang, local_types, depth + 1)
            return f"{base}({base_val})" if lang == "go" else base_val
        fields = info.get("fields", [])
        if lang == "go":
            prefix = "&" if t.startswith("*") else ""
            fvals = ", ".join(
                f"{fname}: {default_placeholder_for_lang(ftype, lang, local_types, depth + 1)}"
                for fname, ftype in fields
            )
            return f"{prefix}{base}{{{fvals}}}"
        if lang == "python":
            fvals = ", ".join(
                f"{to_snake(fname)}={default_placeholder_for_lang(ftype, lang, local_types, depth + 1)}"
                for fname, ftype in fields
            )
            return f"{base}({fvals})"
        fvals = ", ".join(
            default_placeholder_for_lang(ftype, lang, local_types, depth + 1)
            for _, ftype in fields
        )
        return f"new {base}({fvals})"
    return "val"


def default_placeholder(t: str) -> str:
    return default_placeholder_for_lang(t, "go", {})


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


def _extract_return_types(ret: str) -> list[str]:
    ret = ret.split("//", 1)[0].strip()
    if not ret:
        return []
    if ret.startswith("(") and ret.endswith(")"):
        parts = split_top_level(ret[1:-1], ",")
        return [p.split()[-1] for p in parts if p.strip()]
    return [ret]


def extract_signatures(readme_body: str, qdir: Path | None = None) -> list[dict]:
    local_types = _scan_go_types(qdir)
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
            clean_ret = raw_ret.split("//", 1)[0].strip()
            params = parse_params(raw_params)
            for p in params:
                p["placeholders"] = {
                    lk: default_placeholder_for_lang(p["goType"], lk, local_types)
                    for lk in ("go", "python", "js", "java")
                }
                p["placeholder"] = p["placeholders"]["go"]

            recv_type = _strip_type_modifiers(recv.split()[-1]) if recv else ""
            ret_types = _extract_return_types(clean_ret)
            all_raw_types = [p["goType"] for p in params] + ret_types
            type_defs = _collect_type_defs(all_raw_types, recv_type, local_types)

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
                    "typeDefs": type_defs,
                    "signatures": {
                        "go": line,
                        "python": f"def {py_name}({py_params}) -> {_format_return_py(clean_ret)}:",
                        "js": f"function {js_name}({js_params})",
                        "java": f"public {_format_return_java(clean_ret)} {java_name}({java_params})",
                    },
                }
            )
        if sigs:
            break
    return sigs


def extract_signatures_from_go_files(qdir: Path) -> list[dict]:
    """Extract exported top-level function/method signatures directly from qdir/*.go."""
    lines: list[str] = []
    for go_file in sorted(qdir.glob("*.go")):
        if go_file.name == "main.go" or go_file.name.endswith("_test.go"):
            continue
        for raw_line in go_file.read_text(encoding="utf-8").splitlines():
            if not raw_line.startswith("func "):
                continue
            sig_line = raw_line.split("{", 1)[0].strip()
            fm = FUNC_RE.match(sig_line)
            if not fm:
                continue
            recv, name, _, _ = fm.groups()
            if not name or not name[0].isupper():
                continue
            if name.startswith(("Test", "Benchmark", "Example", "Fuzz")):
                continue
            if recv:
                recv_type = _strip_type_modifiers(recv.split()[-1])
                if not recv_type or not recv_type[0].isupper():
                    continue
            lines.append(sig_line)
    if not lines:
        return []
    return extract_signatures(f"```go\n" + "\n".join(lines) + "\n```", qdir)
