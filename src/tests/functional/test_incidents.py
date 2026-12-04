# the incident domain's scenarios: the report, the investigation, the re-pend

import hashlib

import data
import incidents
from data import db
from tests.mock import ask, call, text
from tests.functional.common import census, fresh_uids, result, turn

D = "incidents"
SECTIONS = ["report", "investigation"]

REPORT = dict(time=1000, session="ses-1", branch="pr-reporting", git="repo@abc123",
              trace_db="opencode.db", host="opencode_1_old", face="error",
              summary="a summary", timeline=["t1", "t2"], files=["a capture"])


def _sha256(blob):
    return hashlib.sha256(blob).hexdigest()


def _fields(saved):
    return {key: value for key, value in saved.items() if key != "uid"}


# the committed state, phase by phase

def _report(m):
    data.scaffold(D, SECTIONS)
    saved = incidents.save_report(**REPORT)
    uid = int(saved["uid"])
    data.write_snippet(D, "report", uid, _fields(saved))
    return uid


def _investigation(m, report_uid):
    saved = incidents.save_investigation(report_uid=report_uid, face="error",
                                         conclusion="the bug", proof=["p1"],
                                         clues=["c1"], patterns=["pat1"], verdict=True)
    uid = int(saved["uid"])
    data.write_snippet(D, "investigation", uid, _fields(saved))
    return uid


def _settle(m, report_uid, pending):
    fields = incidents.update_report(report_uid, pending)
    assert isinstance(fields, dict)
    data.write_snippet(D, "report", report_uid, fields)
    return fields


# the report: the suspect turn is complete; the model reports, and the row stands
# with its byte capture
def scenario_incident_reported(m):
    target = m.root / "src" / "target.py"
    target.parent.mkdir(parents=True)
    target.write_text("the edit target's bytes\n")
    capture = m.root / "incidents" / "captures" / f"src_target.py-{REPORT['time']}"
    capture.parent.mkdir(parents=True)
    capture.write_bytes(target.read_bytes())
    report = {**REPORT, "files": [f"{capture}:{_sha256(capture.read_bytes())}"]}

    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return call("data.scaffold", domain=D, sections=SECTIONS)
        if t == 1:
            return call("incidents.save_report", **report)
        saved = result(transcript, 1)
        if t == 2:
            return call("data.write_snippet", domain=D, section="report",
                        uid=int(saved["uid"]), data=_fields(saved))
        return text("the report stands")

    m.agent.serve(script)
    m.agent.run()
    transcript = m.agent.transcript
    saved = result(transcript, 1)
    uid = int(saved["uid"])
    assert saved["pending"] == "true"
    assert result(transcript, 2) == f"snippet {uid} was successfully written to incidents"
    assert data.get_snippet(D, uid) == {"uid": uid, "data": _fields(saved)}
    row = incidents.fetch_report(uid)
    assert row["session"] == REPORT["session"]
    assert row["timeline"] == REPORT["timeline"]
    assert row["files"] == [f"{capture}:{_sha256(capture.read_bytes())}"]
    assert row["pending"] is True
    census(m, [], [uid], "reported: ")
    assert fresh_uids(m) == {uid}


# the investigation: the pending report is analysed; the verdict stands, and the
# report settles
def scenario_incident_investigated(m):
    report_uid = _report(m)
    m.human.script("investigate?", "yes")

    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return ask("investigate?")
        if t == 1:
            return call("incidents.fetch_report", uid=report_uid)
        if t == 2:
            if isinstance(result(transcript, 1), str):
                return text("the report is absent")
            return call("incidents.save_investigation", report_uid=report_uid, face="error",
                        conclusion="the bug", proof=["p1"], clues=["c1"],
                        patterns=["pat1"], verdict=True)
        inv = result(transcript, 2)
        if t == 3:
            return call("data.write_snippet", domain=D, section="investigation",
                        uid=int(inv["uid"]), data=_fields(inv))
        if t == 4:
            return call("incidents.update_report", uid=report_uid, pending=False)
        if t == 5:
            return call("data.write_snippet", domain=D, section="report",
                        uid=report_uid, data=result(transcript, 4))
        return text("the verdict stands")

    m.agent.serve(script)
    m.agent.run()
    transcript = m.agent.transcript
    row = result(transcript, 1)
    assert row["summary"] == REPORT["summary"]
    inv = result(transcript, 2)
    inv_uid = int(inv["uid"])
    assert inv["report_uid"] == str(report_uid)
    assert inv["verdict"] == "true"
    assert result(transcript, 3) == f"snippet {inv_uid} was successfully written to incidents"
    assert result(transcript, 5) == f"snippet {report_uid} was successfully written to incidents"
    assert data.get_snippet(D, inv_uid) == {"uid": inv_uid, "data": _fields(inv)}
    assert data.get_snippet(D, report_uid)["data"]["pending"] == "false"
    assert incidents.fetch_report(report_uid)["pending"] is False
    # the investigation is built on its report: the edge stands in the DAG
    conn = m.db()
    edge = conn.execute(
        "SELECT parent_uid, relation, child_uid FROM pointer_edge "
        "WHERE parent_uid = ? AND child_uid = ?", (report_uid, inv_uid)).fetchone()
    conn.close()
    assert edge == (report_uid, "derived-from", inv_uid), \
        "the report -> investigation edge is absent from the DAG"


# the prose stands, the row is gone: the investigation halts at the not-found voice,
# and nothing is committed over the absent row
def scenario_incident_investigate_absent(m):
    data.scaffold(D, SECTIONS)
    data.write_snippet(D, "report", 99, {"time": "1000", "summary": "a summary",
                                         "face": "error", "pending": "true"})
    m.human.script("investigate?", "yes")

    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return ask("investigate?")
        if t == 1:
            return call("incidents.fetch_report", uid=99)
        if isinstance(result(transcript, 1), str):
            return text("the report is absent")
        return text("unreachable")

    m.agent.serve(script)
    m.agent.run()
    assert result(m.agent.transcript, 1) == "report 99 was not found"
    conn = m.db()
    rows = conn.execute("SELECT COUNT(*) FROM incident_investigation").fetchone()[0]
    nodes = conn.execute("SELECT COUNT(*) FROM decision_node").fetchone()[0]
    conn.close()
    assert rows == 0
    assert nodes == 0
    assert data.get_snippet(D, 99) == {"uid": 99, "data": {"time": "1000",
                                                           "summary": "a summary",
                                                           "face": "error",
                                                           "pending": "true"}}


# the re-pend: the human retracts the verdict (the investigation's prose is gone); the
# stale mechanism flags it, and the incident moves back to pending
def _repending(m, report_uid, inv_uid):
    data.delete_snippets(D, [inv_uid])

    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return call("data.get_snippet", domain=D, uid=inv_uid)
        if t == 1:
            return call("data.get_descendants", uid=inv_uid)
        if t == 2:
            return call("data.retire_decisions", uids=[inv_uid])
        if t == 3:
            return call("data.delete_snippets", domain=D, uids=[inv_uid])
        if t == 4:
            return call("data.audit_file", domain=D, sections=SECTIONS)
        if t == 5:
            return call("data.diff_stale", domain=D)
        if t == 6:
            return call("incidents.update_report", uid=report_uid, pending=True)
        if t == 7:
            fields = result(transcript, 6)
            if isinstance(fields, str):
                return text("the report's row is absent")
            return call("data.write_snippet", domain=D, section="report",
                        uid=report_uid, data=fields)
        return text("the incident is pending again")

    m.agent.serve(script)
    m.agent.run()
    transcript = m.agent.transcript
    assert result(transcript, 0) == f"snippet {inv_uid} was not found"
    assert result(transcript, 1) == [inv_uid]
    assert result(transcript, 2) == {D: [inv_uid]}
    # the verdict is stale, the report is fresh: the ancestor is never flagged
    census(m, [inv_uid], [report_uid], "re-pend: ")
    assert fresh_uids(m) == {report_uid}
    # the related document: the report's prose stands, the verdict's is gone
    assert data.get_snippet(D, inv_uid) == f"snippet {inv_uid} was not found"
    return transcript


def scenario_incident_repending(m):
    report_uid = _report(m)
    inv_uid = _investigation(m, report_uid)
    _settle(m, report_uid, False)
    transcript = _repending(m, report_uid, inv_uid)
    # the stale verdict moves the incident back to pending, in the row and the file
    assert incidents.fetch_report(report_uid)["pending"] is True
    assert result(transcript, 7) == f"snippet {report_uid} was successfully written to incidents"
    assert data.get_snippet(D, report_uid) == {"uid": report_uid, "data": {
        "time": "1000", "summary": "a summary", "face": "error", "pending": "true"}}


# the re-pend over a dangling verdict: the report's row is gone, and the re-pend
# meets the not-found voice
def scenario_incident_repending_absent(m):
    data.scaffold(D, SECTIONS)
    report_node = db.insert_node(D, "report", 0)
    data.write_snippet(D, "report", report_node, {"time": "1000", "summary": "a summary",
                                                  "face": "error", "pending": "false"})
    saved = incidents.save_investigation(report_uid=report_node, face="error",
                                         conclusion="the bug", proof=["p1"],
                                         clues=["c1"], patterns=["pat1"], verdict=True)
    inv_uid = int(saved["uid"])
    data.write_snippet(D, "investigation", inv_uid, _fields(saved))
    transcript = _repending(m, report_node, inv_uid)
    assert result(transcript, 6) == f"report {report_node} was not found"
    assert result(transcript, 7) is None
