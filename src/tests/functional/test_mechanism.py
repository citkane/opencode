# the stale mechanism's scenarios: the step-back, over the tree's topology and depth

import data
from data import db
from tests.mock import Scenario, call, text
from tests.functional.common import census, fresh_uids, result, turn

# the synthetic domains provide their own headers, as every domain must

ITEM = ("item", "Item uid", (("Source", "source"),))

for _domain in ("alpha", "beta", "gamma"):
    data.register_template(_domain, *ITEM)
data.register_template("alpha", "note", "Note uid", (("Body", "body"),))

SECTIONS = {"alpha": ["item", "note"], "beta": ["item"], "gamma": ["item"]}


# the topologies: the nodes are 0..n-1, an edge is a node -> its children

def chain(levels):
    return {i: [i + 1] for i in range(levels - 1)}


def fanout(levels, breadth=2):
    edges, frontier, next_node = {}, [0], 1
    for _ in range(levels - 1):
        children = []
        for parent in frontier:
            own = [next_node + i for i in range(breadth)]
            next_node += breadth
            edges[parent] = own
            children.extend(own)
        frontier = children
    return edges


# the root 0; the parents 1 and 2; the shared child 3; the leaf 4 below it
def convergence():
    return {0: [1, 2], 1: [3], 2: [3], 3: [4]}


# the structural descendant set: the traversal the mechanism must reproduce
def closure(edges, seed):
    seen, stack = {seed}, [seed]
    while stack:
        for child in edges.get(stack.pop(), []):
            if child not in seen:
                seen.add(child)
                stack.append(child)
    return seen


# the committed state: the scaffolded files, the registry nodes, the edges, the prose

def world(w, nodes, edges, domains=None):
    domains = domains or {i: "alpha" for i in nodes}
    for d in dict.fromkeys(domains.values()):
        data.scaffold(d, SECTIONS[d])
    uid = {i: db.insert_node(domains[i], "item", 0) for i in nodes}
    source = {i: "root" for i in nodes}
    for parent, children in edges.items():
        for child in children:
            db.link(uid[parent], uid[child], "derived-from")
            source[child] = str(uid[parent])
    for i in nodes:
        data.write_snippet(domains[i], "item", uid[i], {"source": source[i]})
    return uid, domains, source


# the agent's composition: observe the deleted seed, take its descendant closure, flag
# the whole stale, purge the derived prose in every affected domain, audit, and verify
def _stepback(seed_domain, seed):
    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return call("data.get_snippet", domain=seed_domain, uid=seed)
        if t == 1:
            return call("data.get_descendants", uid=seed)
        if t == 2:
            return call("data.retire_decisions", uids=[seed])
        affected = result(transcript, 2)
        domains = sorted(affected)
        n = len(domains)
        if 3 <= t < 3 + n:
            d = domains[t - 3]
            return call("data.delete_snippets", domain=d, uids=affected[d])
        if 3 + n <= t < 3 + 2 * n:
            d = domains[t - 3 - n]
            return call("data.audit_file", domain=d, sections=SECTIONS[d])
        if 3 + 2 * n <= t < 3 + 3 * n:
            d = domains[t - 3 - 2 * n]
            return call("data.diff_stale", domain=d)
        return text("the step-back is complete")

    return script


# the whole: the human deletes the seed's prose; the agent observes, flags the
# closure, and purges the derived prose in every affected domain
def stepback(w, nodes, edges, seed, label="", domains=None, symbols=()):
    uid, domains, source = world(w, nodes, edges, domains)
    for parent, symbol in symbols:
        conn = w.db()
        conn.execute(
            "INSERT INTO pointer_edge (parent_uid, relation, child_symbol, symbol_kind) "
            "VALUES (?, 'derived-from', ?, 'bd_code')", (uid[parent], symbol))
        conn.close()
    data.delete_snippets(domains[seed], [uid[seed]])  # the human's act
    w.agent.serve(_stepback(domains[seed], uid[seed]))
    w.agent.run()
    transcript = w.agent.transcript
    marked = closure(edges, seed)
    fresh = [i for i in nodes if i not in marked]
    affected = {d: sorted(uid[i] for i in marked if domains[i] == d)
                for d in dict.fromkeys(domains[i] for i in marked)}
    assert result(transcript, 0) == f"snippet {uid[seed]} was not found", \
        f"{label}the deletion was not observed"
    assert sorted(result(transcript, 1)) == sorted(uid[i] for i in marked), \
        f"{label}the closure is not structural"
    assert result(transcript, 2) == affected, f"{label}the affected set is wrong"
    census(w, [uid[i] for i in marked], [uid[i] for i in fresh], label)
    # the related documents: the stale prose is gone, the rest stands
    for d in dict.fromkeys(domains.values()):
        remaining = [{"uid": uid[i], "data": {"source": source[i]}}
                     for i in fresh if domains[i] == d]
        assert data.get_snippets(d) == ({"item": remaining} if remaining else {}), \
            f"{label}the prose of {d} is wrong"
    assert fresh_uids(w) == {uid[i] for i in fresh}, f"{label}the fresh read is not scoped"


# the file's genesis

# the domain's REASONING file is created from the domain's own headers; an existing
# file stands
def scenario_bootstrap(m):
    data.scaffold("beta", SECTIONS["beta"])
    uid = db.insert_node("beta", "item", 0)
    data.write_snippet("beta", "item", uid, {"source": "root"})
    before = (m.root / "beta" / "REASONING.md").read_text()

    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return call("data.scaffold", domain="alpha", sections=SECTIONS["alpha"])
        if t == 1:
            return call("data.scaffold", domain="beta", sections=SECTIONS["beta"])
        return text("the files stand")

    m.agent.serve(script)
    m.agent.run()
    transcript = m.agent.transcript
    assert result(transcript, 0) == str(m.root / "alpha" / "REASONING.md")
    assert data.get_snippets("alpha") == {}
    assert (m.root / "beta" / "REASONING.md").read_text() == before
    assert data.get_snippet("beta", uid) == {"uid": uid, "data": {"source": "root"}}


# a scaffold that lacks a section of the template; the audit appends it, the prose
# stands
def scenario_bootstrap_incomplete(m):
    data.scaffold("alpha", ["item"])
    uid = db.insert_node("alpha", "item", 0)
    data.write_snippet("alpha", "item", uid, {"source": "root"})

    def script(transcript):
        t = turn(transcript)
        if t == 0:
            return call("data.audit_file", domain="alpha", sections=SECTIONS["alpha"])
        return text("the file stands")

    m.agent.serve(script)
    m.agent.run()
    assert result(m.agent.transcript, 0) == \
        "REASONING file alpha was successfully audited; fixed: missing section(s) note appended"
    assert data.get_snippets("alpha") == {"item": [{"uid": uid, "data": {"source": "root"}}]}


# the step-back family: an item at depth N of an X-level tree is made stale

# the traversal is one-to-one
def scenario_stepback_chain(m):
    for levels in (2, 3, 4):
        for depth in range(levels):
            with Scenario() as w:
                stepback(w, list(range(levels)), chain(levels), depth,
                         f"chain, {levels} levels, depth {depth}: ")


# the traversal is one-to-many
def scenario_stepback_fanout(m):
    for levels in (2, 3, 4):
        edges = fanout(levels)
        for depth in range(levels):
            with Scenario() as w:
                stepback(w, list(range(1 + sum(len(c) for c in edges.values()))),
                         edges, depth, f"fan-out, {levels} levels, depth {depth}: ")


# the traversal is many-to-one: the shared child is flagged, the sibling parent is not
def scenario_stepback_convergence(m):
    edges = convergence()
    for seed in (1, 3, 4, 0):
        with Scenario() as w:
            stepback(w, list(range(5)), edges, seed, f"convergence, seed {seed}: ")


# the seed's child is a leaf symbol; the walk stops there
def scenario_stepback_symbol(m):
    with Scenario() as w:
        stepback(w, [0, 1], chain(2), 1, "leaf symbol: ", symbols=((1, "BD-001"),))


# an unrelated root stands; its tree is untouched
def scenario_stepback_forest(m):
    with Scenario() as w:
        stepback(w, list(range(5)), {0: [1], 1: [2], 3: [4]}, 1, "forest: ")


# the deleted item was ingested downstream, across the domains
def scenario_stepback_cross_domain(m):
    with Scenario() as w:
        stepback(w, [0, 5, 1, 2, 4, 3, 6],
                 {0: [1, 2], 1: [3], 2: [3]}, 0, "cross-domain: ",
                 domains={0: "alpha", 5: "alpha", 1: "beta", 2: "beta",
                          4: "beta", 3: "gamma", 6: "gamma"})


# a second step-back over the same item; nothing is written twice
def scenario_stepback_twice(m):
    uid, domains, _ = world(m, [0, 1], chain(2), None)
    seed = uid[1]
    data.delete_snippets(domains[1], [seed])
    m.agent.serve(_stepback(domains[1], seed))
    m.agent.run()
    census(m, [seed], [uid[0]], "twice, first: ")
    before = (m.root / domains[1] / "REASONING.md").read_text()

    m.agent.serve(_stepback(domains[1], seed))
    m.agent.run()
    transcript = m.agent.transcript
    assert result(transcript, 0) == f"snippet {seed} was not found"
    assert result(transcript, 2) == {domains[1]: [seed]}
    assert result(transcript, 3) == [], "twice, second: a clean file has nothing to delete"
    census(m, [seed], [uid[0]], "twice, second: ")
    assert (m.root / domains[1] / "REASONING.md").read_text() == before


# the human's deletion corrupts the file: the seed's block is not closed. The flag
# lands over the damage; the purge is refused with the voice; the bytes stand
def scenario_stepback_damaged(m):
    uid, domains, _ = world(m, [0, 1], chain(2), None)
    seed = uid[1]
    path = m.root / domains[1] / "REASONING.md"
    damaged = path.read_text()[: path.read_text().rindex("---")]
    path.write_text(damaged)

    m.agent.serve(_stepback(domains[1], seed))
    m.agent.run()
    transcript = m.agent.transcript
    assert result(transcript, 0) == f"snippet {seed} was not found"
    assert result(transcript, 2) == {domains[1]: [seed]}
    assert result(transcript, 3) == \
        "delete_snippets returned an error: alpha's REASONING file is not its template's structure", \
        "damaged: the purge was not refused with the voice"
    assert path.read_text() == damaged, "damaged: the bytes were dropped or rewritten"
    census(m, [seed], [uid[0]], "damaged: ")
    assert result(transcript, 4) == \
        "audit returned an error: alpha's REASONING file is not its template's structure"
    assert result(transcript, 5) == []
