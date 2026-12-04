import time

from data import db
from data.reasoning_voice import words


def create(report_uid: int, face: str, conclusion: str, proof: list[str],
           clues: list[str], patterns: list[str], verdict: bool) -> dict[str, str]:
    uid = db.insert_node("incidents", "investigation", int(time.time()))
    db.insert_investigation(uid, report_uid, face, conclusion, proof, clues, patterns, verdict)
    db.link(report_uid, uid, "derived-from")  # the DAG edge the schema declares
    return {
        "uid": str(uid),
        "report_uid": str(report_uid),
        "conclusion": conclusion,
        "verdict": words(verdict),
        "face": face,
    }
