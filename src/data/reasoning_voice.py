# the REASONING file's messages, and its snippet template

from voice import error, not_found, success


# the endpoint's messages

def file_absent(domain: str) -> str:
    return not_found("REASONING file", domain)


def file_unstructured(domain: str) -> str:
    return f"{domain}'s REASONING file is not its template's structure"


def section_invalid(domain: str, section: str) -> str:
    return error("write_snippet", f"section {section} is not in {domain}'s template")


def sections_appended(domain: str, sections: list[str]) -> str:
    return f"missing section(s) {', '.join(sections)} appended"


def snippet_off_template(domain: str, uid: int) -> str:
    return f"snippet {uid} in {domain} is not its (domain, section) template's"


def snippet_written(domain: str, uid: int) -> str:
    return success(f"snippet {uid}", f"written to {domain}")


def snippet_absent(uid: int) -> str:
    return not_found("snippet", str(uid))


def file_audited(domain: str) -> str:
    return success(f"REASONING file {domain}", "audited")


# the audit's report: one voice for the whole - the error voice when unfixed errors
# stand, else the success voice; the fixed list says what the audit corrected in place
def audit_report(domain: str, errors: list[str], fixed: list[str]) -> str:
    if errors:
        report = "; ".join(errors)
        if fixed:
            report += "; fixed: " + "; ".join(fixed)
        return error("audit", report)
    base = file_audited(domain)
    if fixed:
        base += "; fixed: " + "; ".join(fixed)
    return base


# the snippet template: per (domain, section), the block's uid label and its fields in
# declared order; the domain's own module provides them
_CONTINUATION = "  "

_TEMPLATES: dict[tuple[str, str], tuple[str, tuple[tuple[str, str], ...]]] = {}


def register_template(domain: str, section: str, uid_label: str,
                      fields: tuple[tuple[str, str], ...]) -> None:
    _TEMPLATES[(domain, section)] = (uid_label, fields)


def has_section(domain: str, section: str) -> bool:
    return (domain, section) in _TEMPLATES


# the word form of a template value: booleans are the words true / false
def words(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def render_block(domain: str, section: str, uid: str, data: dict[str, str | bool]) -> str:
    uid_label, fields = _TEMPLATES[(domain, section)]
    lines = [f"{uid_label}: {uid}"]
    for label, key in fields:
        value = words(data.get(key, ""))
        if value:
            lines.append(f"{label}: " + ("\n" + _CONTINUATION).join(value.split("\n")))
    return "---\n" + "\n".join(lines) + "\n---"


def decode_block(domain: str, section: str, text: str) -> tuple[str, dict]:
    uid_label, fields = _TEMPLATES[(domain, section)]
    lines = text.strip().splitlines()
    if lines[0].strip() == "---":
        lines = lines[1:]
    if lines[-1].strip() == "---":
        lines = lines[:-1]
    uid = lines[0].split(uid_label + ": ", 1)[1]
    data = {key: "" for _, key in fields}
    current = None
    for line in lines[1:]:
        if line.startswith(_CONTINUATION):
            if current is not None:
                data[current] += "\n" + line[len(_CONTINUATION):]
            continue
        for label, key in fields:
            prefix = label + ": "
            if line.startswith(prefix):
                data[key] = line[len(prefix):]
                current = key
                break
        else:
            if current is not None:
                data[current] += "\n" + line
    return uid, data
