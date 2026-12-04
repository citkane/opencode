import sqlite3

from data import db, reasoning, reasoning_voice
from data.data_voice import edge_linked, link_failed, node_absent, node_stale, relation_invalid
from data.reasoning_voice import (
    audit_report,
    file_absent,
    file_unstructured,
    has_section,
    section_invalid,
    sections_appended,
    snippet_absent,
    snippet_off_template,
    snippet_written,
)
from voice import error


# the database

def link_decision(parent_uid: int, child_uid: int, relation: str) -> str:
    if relation not in db.RELATIONS:
        return relation_invalid(relation)
    try:
        db.link(parent_uid, child_uid, relation)
    except sqlite3.IntegrityError:
        return link_failed(parent_uid, child_uid)
    return edge_linked(parent_uid, child_uid, relation)


def get_descendants(uid: int) -> list[int]:
    return db.descendants(uid)


def get_ancestors(uid: int) -> list[int]:
    return db.ancestors(uid)


# the stale mechanism

def diff_stale(domain: str) -> list[int]:
    present = reasoning.uids(domain)
    marked = db.stale_by_uid(present, domain)
    return [uid for uid in present if marked.get(uid, False)]


def retire_decisions(uids: list[int]) -> dict[str, list[int]]:
    closure = {uid for seed in uids for uid in db.descendants(seed)}
    db.mark_stale(sorted(closure))
    out: dict[str, list[int]] = {}
    for uid, domain in db.domain_by_uid(sorted(closure)).items():
        out.setdefault(domain, []).append(uid)
    return out


# the REASONING file

def register_template(domain: str, section: str, uid_label: str,
                      fields: tuple[tuple[str, str], ...]) -> None:
    reasoning_voice.register_template(domain, section, uid_label, fields)


def scaffold(domain: str, sections: list[str]) -> str:
    return str(reasoning.scaffold(domain, sections))


def get_snippets(domain: str) -> dict[str, list[dict]]:
    return reasoning.snippets(domain)


def get_snippet(domain: str, uid: int) -> dict | str:
    hit = reasoning.find(domain, uid)
    return hit if hit is not None else snippet_absent(uid)


def write_snippet(domain: str, section: str, uid: int, data: dict[str, str | bool]) -> str:
    if not reasoning.exists(domain):
        return file_absent(domain)
    if not has_section(domain, section):
        return section_invalid(domain, section)
    if reasoning.issues(domain):
        return error("write_snippet", file_unstructured(domain))
    reasoning.add(domain, section, uid, data)
    return snippet_written(domain, uid)


def delete_snippets(domain: str, uids: list[int]) -> list[int] | str:
    if not reasoning.exists(domain):
        return file_absent(domain)
    if reasoning.issues(domain):
        return error("delete_snippets", file_unstructured(domain))
    return reasoning.delete(domain, uids)


def audit_file(domain: str, sections: list[str]) -> str:
    if not reasoning.exists(domain):
        return file_absent(domain)
    # a structurally damaged file is voiced, not fixed: an in-place edit would rewrite
    # content the parse does not trust
    if reasoning.issues(domain):
        return audit_report(domain, [file_unstructured(domain)], [])
    errors: list[str] = []
    fixed: list[str] = []
    names = reasoning.section_names(domain)
    if not reasoning.in_order(names, sections):
        errors.append(file_unstructured(domain))
    missing = [section for section in sections if section not in names]
    if missing:
        reasoning.append_sections(domain, missing)
        fixed.append(sections_appended(domain, missing))
    for uid in reasoning.off_template(domain):
        errors.append(snippet_off_template(domain, uid))
    present = reasoning.uids(domain)
    marked = db.stale_by_uid(present, domain)
    for uid in present:
        if uid not in marked:
            errors.append(node_absent(domain, uid))
        elif marked[uid]:
            errors.append(node_stale(domain, uid))
    return audit_report(domain, errors, fixed)
