# the scenario world's shared seams: the transcript, the stale census, the fresh read


# the turns executed so far (a call or an ask); the prompt is not a turn
def turn(transcript):
    return len(transcript) - 1


# the result of the index-th turn, 0-based over the turns
def result(transcript, index):
    return transcript[index + 1][1]


def stale_map(m, uids):
    if not uids:
        return {}
    conn = m.db()
    marks = ", ".join("?" * len(uids))
    rows = conn.execute(
        f"SELECT uid, stale FROM decision_node WHERE uid IN ({marks})", uids).fetchall()
    conn.close()
    return {uid: bool(stale) for uid, stale in rows}


# the bidirectional assertion: what was made stale is exactly stale, and
# everything else stands fresh
def census(m, stale, fresh, label=""):
    marks = stale_map(m, list(stale) + list(fresh))
    for uid in stale:
        assert marks[uid], f"{label}uid {uid} was not made stale; census {marks}"
    for uid in fresh:
        assert not marks[uid], f"{label}uid {uid} was made stale; census {marks}"


# the fresh-read interface: what a domain read sees (stale = 0)
def fresh_uids(m):
    conn = m.db()
    rows = conn.execute("SELECT uid FROM v_fresh_decisions").fetchall()
    conn.close()
    return {uid for uid, in rows}
