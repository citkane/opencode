from incidents import investigation, report
from incidents import template  # noqa: F401  registers the domain's REASONING headers


def save_report(time: int, session: str, branch: str, git: str, trace_db: str, host: str,
                face: str, summary: str, timeline: list[str], files: list[str]) -> dict[str, str]:
    return report.create(time, session, branch, git, trace_db, host, face, summary, timeline, files)


def update_report(uid: int, pending: bool) -> dict[str, str] | str:
    return report.set_pending(uid, pending)


def fetch_report(uid: int) -> dict | str:
    return report.fetch(uid)


def save_investigation(report_uid: int, face: str, conclusion: str, proof: list[str],
                       clues: list[str], patterns: list[str], verdict: bool) -> dict[str, str]:
    return investigation.create(report_uid, face, conclusion, proof, clues, patterns, verdict)
