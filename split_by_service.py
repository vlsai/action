import argparse
import re
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
LOCAL_DEPS_DIR = BASE_DIR / ".deps"
if LOCAL_DEPS_DIR.exists():
    sys.path.insert(0, str(LOCAL_DEPS_DIR))

try:
    from pypdf import PdfReader
except ImportError as exc:
    raise SystemExit(
        "缺少 pypdf 依赖。请先安装到项目目录，例如："
        "python3 -m pip install --target .deps pypdf"
    ) from exc


DEFAULT_PDF_DIR = "pdf"
DEFAULT_OUT_DIR = "huawei-permissions"

ACTION_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9*._/-]*(?::[A-Za-z0-9*._/-]+){2,}$")
API_START_RE = re.compile(r"^(GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)(?:\b|\d)")
ROW_END_RE = re.compile(r"^(?:(-)\s+)?([√×](?:\s+[√×]){3,})$")
CHINESE_RE = re.compile(r"[\u4e00-\u9fff]")
SECTION_TITLE_RE = re.compile(r"^\d+(?:\.\d+){1,3}\s+")
ASCII_FRAGMENT_RE = re.compile(r"^[A-Za-z0-9{}_/?.=&,*-]+$")

HEADER_LINES = {
    "权限",
    "对应的API",
    "接口",
    "授权项",
    "（Action）",
    "依赖的授",
    "依赖的授权项",
    "权项",
    "IAM项",
    "目",
    "(Project)",
    "企业项目",
    "实",
    "例",
    "授",
    "权",
    "标",
    "签",
}

FOOTER_SNIPPETS = (
    "API 参考",
    "文档版本",
    "版权所有",
)

RELATION_KEYWORDS = (
    "API 与授权项的关系",
    "API与授权项的关系",
)

ACCESS_LEVELS = {
    "list",
    "read",
    "write",
    "tagging",
    "permission_management",
    "permissions_management",
    "execute",
}

ACTION_START_RE = re.compile(r"[a-z][A-Za-z0-9._/-]*:")


class ExtractionError(Exception):
    pass


def normalize(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def strip_bullet(text: str) -> str:
    return re.sub(r"^[●•·*-]\s*", "", normalize(text))


def contains_chinese(text: str) -> bool:
    return bool(CHINESE_RE.search(text))


def is_action_token(text: str) -> bool:
    return bool(ACTION_RE.fullmatch(text))


def markdown_escape(text: str) -> str:
    return text.replace("|", r"\|")


def markdown_table(rows: list[dict[str, str]]) -> str:
    headers = ["权限", "API", "Action", "依赖Action"]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| --- | --- | --- | --- |",
    ]
    for row in rows:
        values = [
            markdown_escape(row["permission"]),
            markdown_escape(row["api"]),
            markdown_escape(row["action"]),
            markdown_escape(row["dependency"]),
        ]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def iter_pdf_files(pdf_dir: Path) -> list[Path]:
    return sorted(path for path in pdf_dir.glob("*.pdf") if path.is_file())


def collect_all_lines(reader: PdfReader) -> list[str]:
    lines: list[str] = []
    for page in reader.pages:
        lines.extend(clean_page_lines(page.extract_text() or ""))
    return lines


def clean_page_lines(text: str) -> list[str]:
    lines: list[str] = []
    for raw in text.splitlines():
        line = normalize(raw)
        if not line:
            continue
        if any(snippet in line for snippet in FOOTER_SNIPPETS):
            continue
        if re.fullmatch(r"\d+", line):
            continue
        lines.append(line)
    return lines


def should_skip_line(line: str) -> bool:
    if not line:
        return True
    if line.startswith("权限 对应的API"):
        return True
    if line in HEADER_LINES:
        return True
    if SECTION_TITLE_RE.match(line):
        return True
    if line.startswith("ECS支持的自定义策略授权项如下所示"):
        return True
    if line.startswith("ECS的API通常对应着一个或多个授权项"):
        return True
    return False


def compact_permission(lines: list[str]) -> str:
    pieces = [strip_bullet(line) for line in lines if strip_bullet(line)]
    permission = "".join(pieces)
    first_chinese = CHINESE_RE.search(permission)
    if first_chinese:
        permission = permission[first_chinese.start() :]
    cleanup_prefixes = [
        r"^口+",
        r"^(弹性云服务器限对应的API接口)+",
        r"^(对应的API接口)+",
        r"^(依赖的授权项)+",
        r"^(IAM项目\(Project\)(?:\(Enterprise ?Project\))?)+",
        r"^(项目\(Project\)(?:\(Enterprise ?Project\))?)+",
        r"^(企业项目\(EnterpriseProject\))+\)?",
        r"^(\(Enterprise ?Project\))+\)?",
        r"^(实例授权标签授权)+",
    ]
    changed = True
    while changed:
        changed = False
        for pattern in cleanup_prefixes:
            cleaned = re.sub(pattern, "", permission)
            if cleaned != permission:
                permission = cleaned
                changed = True
    return clean_permission_text(permission)


def clean_permission_text(permission: str) -> str:
    permission = normalize(permission)
    if not permission:
        return permission

    # Strip service/page headings that leak into the description cell.
    permission = re.sub(r".*?授权项\s+描述\s+访问级别.*$", "", permission)
    permission = re.sub(r".*?权限和授权项授权项\s+描述\s+访问级别.*$", "", permission)
    permission = re.sub(r".*?接口参考\s+\d+\s+权限和授权项.*$", "", permission)
    permission = re.sub(r".*?API参考\s+\d+\s+权限和授权项.*$", "", permission)
    permission = re.sub(r".*?支持的授权项如下所示[:：]?\s*", "", permission)

    cleanup_prefixes = [
        r"^云[^。]*授权项\s+描述\s+访问级别.*",
        r"^云[^。]*接口参考\s+\d+\s+权限和授权项.*",
        r"^[A-Za-z][A-Za-z0-9()_\- ]+接口参考\s+\d+\s+权限和授权项.*",
        r"^[A-Za-z][A-Za-z0-9()_\- ]+API参考\s+\d+\s+权限和授权项.*",
    ]
    for pattern in cleanup_prefixes:
        permission = re.sub(pattern, "", permission)

    permission = normalize(permission)
    if permission in HEADER_LINES:
        return ""
    return permission


def compact_api(parts: list[str]) -> str:
    api = "".join(part.replace(" ", "") for part in parts)
    match = API_START_RE.match(api)
    if not match:
        return api
    method = match.group(1)
    rest = api[len(method) :]
    rest = re.sub(r"^\d+", "", rest)
    return f"{method} {rest}"


def consume_api(lines: list[str], start: int) -> tuple[str, int]:
    apis: list[str] = []
    index = start
    while index < len(lines) and API_START_RE.match(lines[index]):
        parts = [strip_bullet(lines[index])]
        index += 1
        while index < len(lines):
            current = strip_bullet(lines[index])
            compact = current.replace(" ", "")
            if API_START_RE.match(current):
                break
            if not compact or contains_chinese(current):
                break
            if ":" in compact:
                break
            if not ASCII_FRAGMENT_RE.fullmatch(compact):
                break
            parts.append(current)
            index += 1
        apis.append(compact_api(parts))
        if index >= len(lines) or not API_START_RE.match(lines[index]):
            break
    return "<br>".join(apis), index


def consume_action(lines: list[str], start: int) -> tuple[str | None, int]:
    buffer = ""
    index = start
    while index < len(lines):
        current = strip_bullet(lines[index])
        compact = current.replace(" ", "")
        if not compact or compact == "-" or contains_chinese(current):
            break
        if not any(ch.isalpha() for ch in compact):
            break
        buffer += compact
        index += 1
        if is_action_token(buffer):
            if index < len(lines):
                next_line = strip_bullet(lines[index])
                next_compact = next_line.replace(" ", "")
                if (
                    next_compact
                    and next_compact != "-"
                    and not contains_chinese(next_line)
                    and ":" not in next_compact
                    and ASCII_FRAGMENT_RE.fullmatch(next_compact)
                ):
                    continue
            return buffer, index
    return None, start + 1


def extract_action_tokens(lines: list[str]) -> list[str]:
    tokens: list[str] = []
    index = 0
    while index < len(lines):
        current = strip_bullet(lines[index])
        compact = current.replace(" ", "")
        if not compact or compact == "-" or contains_chinese(current):
            index += 1
            continue
        if ":" not in compact:
            index += 1
            continue
        token, next_index = consume_action(lines, index)
        if token:
            tokens.append(token)
        index = next_index
    return tokens


def dedupe_preserve_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item in seen:
            continue
        seen.add(item)
        result.append(item)
    return result


def is_access_level(line: str) -> bool:
    return strip_bullet(line).replace(" ", "").lower() in ACCESS_LEVELS


def looks_like_relation_header(line: str) -> bool:
    compact = line.replace(" ", "")
    return "API" in compact and "授权项" in compact and "依赖" in compact


def split_inline_relation_line(line: str) -> list[str]:
    line = normalize(line)
    if not line:
        return []

    line = line.replace("● ", "\n● ")
    parts: list[str] = []
    for fragment in line.splitlines():
        fragment = normalize(fragment)
        if not fragment:
            continue

        if API_START_RE.match(fragment):
            match = ACTION_START_RE.search(fragment)
            if match:
                api_part = normalize(fragment[: match.start()])
                tail = normalize(fragment[match.start() :])
                if api_part:
                    parts.append(api_part)
                fragment = tail
            else:
                parts.append(fragment)
                continue

        fragment = fragment.replace(" -", "\n-").replace("- ", "- ")
        if fragment.startswith("● "):
            fragment = fragment[2:]

        if ACTION_START_RE.search(fragment):
            action_positions = [m.start() for m in ACTION_START_RE.finditer(fragment)]
            if action_positions and action_positions[0] == 0:
                for idx, start in enumerate(action_positions):
                    end = action_positions[idx + 1] if idx + 1 < len(action_positions) else len(fragment)
                    token = normalize(fragment[start:end])
                    if token.endswith("-") and token != "-":
                        token = token[:-1].strip()
                        if token:
                            parts.append(token)
                        parts.append("-")
                    elif token:
                        parts.append(token)
                continue

        for piece in fragment.splitlines():
            piece = normalize(piece)
            if piece:
                parts.append(piece)

    return parts


def parse_relation_action_descriptions(lines: list[str], relation_index: int) -> dict[str, str]:
    start = None
    for idx, line in enumerate(lines[:relation_index]):
        if "支持的授权项" in line:
            start = idx
    if start is None:
        return {}

    descriptions: dict[str, str] = {}
    index = start + 1
    while index < relation_index:
        current = strip_bullet(lines[index])
        compact = current.replace(" ", "")
        if not compact:
            index += 1
            continue
        if ":" not in compact:
            index += 1
            continue
        token, next_index = consume_action(lines[:relation_index], index)
        if not token:
            index += 1
            continue
        probe = next_index
        desc_parts: list[str] = []
        while probe < relation_index:
            candidate = strip_bullet(lines[probe])
            if not candidate:
                probe += 1
                continue
            candidate_compact = candidate.replace(" ", "")
            if is_access_level(candidate):
                break
            if candidate.startswith("API") and "授权项" in candidate:
                break
            if ":" in candidate_compact and not contains_chinese(candidate):
                break
            if contains_chinese(candidate):
                desc_parts.append(candidate)
            probe += 1
        if desc_parts and token not in descriptions:
            descriptions[token] = "".join(desc_parts)
        index = max(probe, next_index)
    return descriptions


def parse_relation_rows(lines: list[str]) -> list[dict[str, str]]:
    relation_index = None
    for idx, line in enumerate(lines):
        if any(keyword in line for keyword in RELATION_KEYWORDS):
            relation_index = idx
            break
    if relation_index is None:
        return []

    descriptions = parse_relation_action_descriptions(lines, relation_index)

    header_index = None
    for idx in range(relation_index, len(lines)):
        if looks_like_relation_header(lines[idx]):
            header_index = idx
            break
    if header_index is None:
        return []

    relation_lines: list[str] = []
    for idx in range(header_index + 1, len(lines)):
        line = lines[idx]
        if SECTION_TITLE_RE.match(line) and relation_lines:
            break
        if any(keyword in line for keyword in RELATION_KEYWORDS):
            continue
        if looks_like_relation_header(line):
            continue
        if any(snippet in line for snippet in FOOTER_SNIPPETS):
            continue
        relation_lines.extend(split_inline_relation_line(line))

    rows: list[dict[str, str]] = []
    current_chunk: list[str] = []

    def flush_chunk() -> None:
        nonlocal current_chunk
        if not current_chunk:
            return
        api, after_api = consume_api(current_chunk, 0)
        tokens = dedupe_preserve_order(extract_action_tokens(current_chunk[after_api:]))
        if tokens:
            action = tokens[0]
            dependencies = "<br>".join(token for token in tokens[1:] if token != action)
            rows.append(
                {
                    "permission": descriptions.get(action, ""),
                    "api": api,
                    "action": action,
                    "dependency": dependencies,
                }
            )
        current_chunk = []

    for line in relation_lines:
        if API_START_RE.match(line):
            flush_chunk()
            current_chunk = [line]
            continue
        if not current_chunk:
            continue
        current_chunk.append(line)

    flush_chunk()

    return rows


def parse_row(block: list[str]) -> dict[str, str] | None:
    lines = [line for line in block if not should_skip_line(line)]
    if not lines:
        return None

    api_index = None
    for index, line in enumerate(lines):
        if API_START_RE.match(line):
            api_index = index
            break
    if api_index is None:
        return None

    permission = compact_permission(lines[:api_index])
    api, after_api = consume_api(lines, api_index)
    tokens = dedupe_preserve_order(extract_action_tokens(lines[after_api:]))
    if not permission or not api or not tokens:
        return None

    action = tokens[0]
    dependencies = "<br>".join(tokens[1:])
    return {
        "permission": permission,
        "api": api,
        "action": action,
        "dependency": dependencies,
    }


def extract_rows_from_permission_table(reader: PdfReader) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    in_table = False
    current_block: list[str] = []

    for page_index in range(len(reader.pages)):
        lines = clean_page_lines(reader.pages[page_index].extract_text() or "")
        for line in lines:
            if line.startswith("权限 对应的API") or line == "权限":
                in_table = True
                current_block = []
                continue
            if not in_table:
                continue
            if should_skip_line(line):
                continue
            row_end_match = ROW_END_RE.fullmatch(line)
            if row_end_match:
                if row_end_match.group(1) == "-":
                    current_block.append("-")
                row = parse_row(current_block)
                if row:
                    rows.append(row)
                current_block = []
                continue
            current_block.append(line)

    if current_block:
        row = parse_row(current_block)
        if row:
            rows.append(row)

    return rows


def looks_like_good_permission_rows(rows: list[dict[str, str]]) -> bool:
    if len(rows) < 5:
        return False
    avg_permission_len = sum(len(row["permission"]) for row in rows[: min(len(rows), 20)]) / min(len(rows), 20)
    return avg_permission_len < 80


def fill_missing_permissions(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    filled: list[dict[str, str]] = []
    for row in rows:
        permission = clean_permission_text(row["permission"]) or row["action"]
        filled.append({**row, "permission": permission})
    return filled


def normalize_output_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    normalized: list[dict[str, str]] = []
    for row in rows:
        normalized.append(
            {
                **row,
                "permission": row["action"],
            }
        )
    return normalized


def extract_rows_from_pdf(pdf_path: Path) -> list[dict[str, str]]:
    reader = PdfReader(str(pdf_path))
    all_lines = collect_all_lines(reader)

    relation_rows = fill_missing_permissions(parse_relation_rows(all_lines))
    permission_rows = extract_rows_from_permission_table(reader)

    if looks_like_good_permission_rows(permission_rows):
        return normalize_output_rows(permission_rows)
    if relation_rows:
        return normalize_output_rows(relation_rows)
    if permission_rows:
        return normalize_output_rows(permission_rows)

    raise ExtractionError("未在 PDF 中找到可解析的权限/API/Action 汇总表。")


def render_success(service: str, source: Path, rows: list[dict[str, str]]) -> str:
    return f"## {service}\n\n来源：{source}\n\n{markdown_table(rows)}\n"


def render_failure(service: str, source: Path, message: str) -> str:
    return f"## {service}\n\n来源：{source}\n\n抓取失败：{message}\n"


def run(pdf_dir: Path, out_dir: Path) -> None:
    pdf_files = iter_pdf_files(pdf_dir)
    if not pdf_files:
        raise SystemExit(f"未在 {pdf_dir} 中找到 PDF 文件。")

    out_dir.mkdir(parents=True, exist_ok=True)
    total = len(pdf_files)
    for index, pdf_path in enumerate(pdf_files, start=1):
        service = pdf_path.stem
        output_path = out_dir / f"{service}.md"
        print(f"[{index}/{total}] {service}", file=sys.stderr, flush=True)
        try:
            rows = extract_rows_from_pdf(pdf_path)
            content = render_success(service, pdf_path, rows)
        except Exception as exc:
            content = render_failure(service, pdf_path, str(exc))
        output_path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="从 pdf/*.pdf 提取 权限 / API / Action / 依赖Action 并写入 Markdown。"
    )
    parser.add_argument("--pdf-dir", default=DEFAULT_PDF_DIR, help="PDF 输入目录。")
    parser.add_argument("--out-dir", default=DEFAULT_OUT_DIR, help="Markdown 输出目录。")
    args = parser.parse_args()
    run(Path(args.pdf_dir), Path(args.out_dir))


if __name__ == "__main__":
    main()
