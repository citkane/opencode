from pathlib import Path

from data import db
from data.reasoning_voice import decode_block, has_section, render_block

NAME = "REASONING.md"


# the file's operations, addressed by domain

def path(domain: str) -> Path:
    return db.ROOT / domain / NAME


def exists(domain: str) -> bool:
    return path(domain).exists()


# create the file from its sections; an existing file is untouched
def scaffold(domain: str, sections: list[str]) -> Path:
    target = path(domain)
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(_render([(name, []) for name in sections]))
    return target


def section_names(domain: str) -> list[str]:
    return [name for name, _ in _load(domain)[0]]


def issues(domain: str) -> list[str]:
    return _load(domain)[1]


# every snippet uid the file carries, in file order
def uids(domain: str) -> list[int]:
    out: list[int] = []
    for section, blocks in _load(domain)[0]:
        for block in blocks:
            uid = _uid_of(domain, section, block)
            if uid is not None:
                out.append(uid)
    return out


def snippets(domain: str) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for section, blocks in _load(domain)[0]:
        for block in blocks:
            hit = _snippet(domain, section, block)
            if hit is not None:
                out.setdefault(section, []).append(hit)
    return out


def find(domain: str, uid: int) -> dict | None:
    for section, blocks in _load(domain)[0]:
        for block in blocks:
            hit = _snippet(domain, section, block)
            if hit is not None and hit["uid"] == uid:
                return hit
    return None


# add the snippet, or replace the one the section carries for the uid
def add(domain: str, section: str, uid: int, data: dict[str, str | bool]) -> None:
    sections, _ = _load(domain)
    block = render_block(domain, section, str(uid), data)
    for i, (name, blocks) in enumerate(sections):
        if name == section:
            sections[i] = (name, [b for b in blocks if _uid_of(domain, section, b) != uid] + [block])
            break
    else:
        sections.append((section, [block]))
    _save(domain, sections)


# delete the snippets for the uids; the uids actually removed, in request order
def delete(domain: str, uids: list[int]) -> list[int]:
    sections, _ = _load(domain)
    gone: list[int] = []
    for i, (section, blocks) in enumerate(sections):
        kept = []
        for block in blocks:
            uid = _uid_of(domain, section, block)
            if uid is not None and uid in uids:
                if uid not in gone:
                    gone.append(uid)
                continue
            kept.append(block)
        sections[i] = (section, kept)
    if gone:
        _save(domain, sections)
    return [u for u in dict.fromkeys(uids) if u in set(gone)]


def append_sections(domain: str, names: list[str]) -> None:
    sections, _ = _load(domain)
    sections.extend((name, []) for name in names)
    _save(domain, sections)


# the uids whose block does not re-render to itself
def off_template(domain: str) -> list[int]:
    out: list[int] = []
    for section, blocks in _load(domain)[0]:
        for block in blocks:
            hit = _snippet(domain, section, block)
            if hit is None:
                continue
            if render_block(domain, section, str(hit["uid"]), hit["data"]) != block:
                out.append(hit["uid"])
    return out


# whether the file's section names follow the template's order
def in_order(names: list[str], template: list[str]) -> bool:
    it = iter(template)
    return all(n in it for n in names)


# the file's grammar, pure text

# a section is a '# <name>' line and the blocks under it; a block is a '---'-delimited
# span; blank lines are noise. An unclosed block or one before any section is an issue -
# the parse never drops content silently.
def _split(text: str) -> tuple[list[tuple[str, list[str]]], list[str]]:
    sections: list[tuple[str, list[str]]] = []
    issues: list[str] = []
    current = None
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line == "---":
            j = i + 1
            while j < len(lines) and lines[j] != "---":
                j += 1
            if j >= len(lines):
                issues.append(f"the snippet at line {i + 1} is not closed by ---")
                return sections, issues
            if current is None:
                issues.append(f"the snippet at line {i + 1} precedes any section")
            else:
                sections[current][1].append("\n".join(lines[i : j + 1]))
            i = j + 1
            continue
        if line.startswith("# "):
            current = len(sections)
            sections.append((line[2:].strip(), []))
            i += 1
            continue
        issues.append(f"line {i + 1} is not a section header or a snippet")
        i += 1
    return sections, issues


def _render(sections: list[tuple[str, list[str]]]) -> str:
    parts: list[str] = []
    for name, blocks in sections:
        parts.append(f"# {name}\n\n")
        parts.extend(block + "\n\n" for block in blocks)
    return "".join(parts).rstrip("\n") + "\n"


# the units over it

def _load(domain: str) -> tuple[list[tuple[str, list[str]]], list[str]]:
    if not exists(domain):
        return [], []
    return _split(path(domain).read_text())


def _save(domain: str, sections: list[tuple[str, list[str]]]) -> None:
    target = path(domain)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(_render(sections))


# the block's (uid, data); None when the section has no template or the block does not decode
def _snippet(domain: str, section: str, block: str) -> dict | None:
    if not has_section(domain, section):
        return None
    try:
        uid, data = decode_block(domain, section, block)
        return {"uid": int(uid), "data": data}
    except (IndexError, ValueError):
        return None


def _uid_of(domain: str, section: str, block: str) -> int | None:
    hit = _snippet(domain, section, block)
    return hit["uid"] if hit is not None else None
