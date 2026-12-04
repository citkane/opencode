from data import db
from data.reasoning_voice import words
from voice import not_found


def create(time: int, session: str, branch: str, git: str, trace_db: str, host: str,
           face: str, summary: str, timeline: list[str], files: list[str]) -> dict[str, str]:
    uid = db.insert_node("incidents", "report", time)
    db.insert_report(uid, time, session, branch, git, trace_db, host, face, summary, timeline, files)
    return {
        "uid": str(uid),
        "time": str(time),
        "summary": summary,
        "face": face,
        "pending": words(True),
    }


def set_pending(uid: int, pending: bool) -> dict[str, str] | str:
    fields = db.report_fields(uid)
    if fields is None:
        return not_found("report", str(uid))
    db.set_report_pending(uid, pending)
    return {**fields, "pending": words(pending)}


def fetch(uid: int) -> dict | str:
    row = db.report_row(uid)
    if row is None:
        return not_found("report", str(uid))
    return row
