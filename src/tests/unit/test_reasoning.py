# the REASONING file's seams: the text grammar, and the block operations

import incidents  # noqa: F401  the incidents' headers in the template registry

from data import reasoning

D = "incidents"

BLOCK_5 = "---\nReport uid: 5\nOccurred: 1000\n---"
BLOCK_6 = "---\nReport uid: 6\nOccurred: 2000\n---"
BLOCK_7 = "---\nInvestigation uid: 7\nReport uid: 5\n---"
CLEAN = f"# report\n\n{BLOCK_5}\n\n{BLOCK_6}\n\n# investigation\n\n{BLOCK_7}\n"

REPORT = {"time": "1000", "summary": "a summary", "face": "error", "pending": "true"}
INVESTIGATION = {"report_uid": "5", "conclusion": "the bug", "verdict": "true", "face": "error"}


# the grammar

# a well-formed file splits into sections and blocks with no issues
def test_split_clean(m):
    sections, issues = reasoning._split(CLEAN)
    assert sections == [("report", [BLOCK_5, BLOCK_6]), ("investigation", [BLOCK_7])]
    assert issues == []


# an unterminated block is an issue; the parse stops there
def test_split_unclosed_block(m):
    sections, issues = reasoning._split("# report\n\n---\nReport uid: 5\n")
    assert sections == [("report", [])]
    assert issues == ["the snippet at line 3 is not closed by ---"]


# a block above any section is an issue; it is not adopted
def test_split_snippet_before_section(m):
    sections, issues = reasoning._split("---\nReport uid: 5\n---\n\n# report\n")
    assert sections == [("report", [])]
    assert issues == ["the snippet at line 1 precedes any section"]


# a line that is neither blank, a header, nor a block start is an issue
def test_split_stray_line(m):
    sections, issues = reasoning._split("# report\n\ngarbage\n")
    assert sections == [("report", [])]
    assert issues == ["line 3 is not a section header or a snippet"]


# render inverts split on a well-formed file, byte for byte
def test_render_split_round_trip(m):
    sections, issues = reasoning._split(CLEAN)
    assert issues == []
    assert reasoning._render(sections) == CLEAN


# the empty file renders to the blank form, and splits back to nothing
def test_render_empty(m):
    assert reasoning._render([]) == "\n"
    assert reasoning._split("\n") == ([], [])


# the operations

# a scaffold on an existing file leaves its bytes alone
def test_scaffold_idempotent(m):
    reasoning.add(D, "report", 5, REPORT)
    before = reasoning.path(D).read_text()
    reasoning.scaffold(D, ["report", "investigation"])
    assert reasoning.path(D).read_text() == before


# a second add for the uid keeps one snippet, the later data
def test_add_replaces_by_uid(m):
    revised = {**REPORT, "summary": "revised"}
    reasoning.add(D, "report", 5, REPORT)
    reasoning.add(D, "report", 5, revised)
    assert reasoning.snippets(D)["report"] == [{"uid": 5, "data": revised}]


# an add to a section the file lacks appends it in place
def test_add_appends_missing_section(m):
    reasoning.scaffold(D, ["report"])
    reasoning.add(D, "investigation", 6, INVESTIGATION)
    assert reasoning.section_names(D) == ["report", "investigation"]


# an add on an absent file creates it in place
def test_add_creates_absent_file(m):
    reasoning.add(D, "report", 5, REPORT)
    assert reasoning.exists(D)


# the return is the requested uids that were present, in request order, deduped
def test_delete_request_order(m):
    reasoning.add(D, "report", 5, REPORT)
    reasoning.add(D, "investigation", 6, INVESTIGATION)
    assert reasoning.delete(D, [6, 5, 6]) == [6, 5]
    assert reasoning.uids(D) == []


# nothing to delete leaves the file's bytes untouched
def test_delete_absent_uids_no_write(m):
    reasoning.add(D, "report", 5, REPORT)
    before = reasoning.path(D).read_text()
    assert reasoning.delete(D, [99]) == []
    assert reasoning.path(D).read_text() == before


# a uid resolves from any section; an absent uid is None
def test_find_spans_sections(m):
    reasoning.add(D, "report", 5, REPORT)
    reasoning.add(D, "investigation", 6, INVESTIGATION)
    assert reasoning.find(D, 6) == {"uid": 6, "data": INVESTIGATION}
    assert reasoning.find(D, 99) is None


# a block that is clean as text but does not decode is skipped by the read side
def test_snippets_skip_undecodable_block(m):
    reasoning.path(D).parent.mkdir(parents=True, exist_ok=True)
    reasoning.path(D).write_text("# report\n\n---\nReport uid: x\nOccurred: 1\n---\n")
    assert reasoning.snippets(D) == {}
    assert reasoning.uids(D) == []
    assert reasoning.off_template(D) == []


# a block under a section without a template is skipped by the read side
def test_snippets_skip_untemplated_section(m):
    reasoning.path(D).parent.mkdir(parents=True, exist_ok=True)
    reasoning.path(D).write_text("# mandate\n\n---\nReport uid: 5\nOccurred: 1\n---\n")
    assert reasoning.snippets(D) == {}


# the file groups by section, so the file order is not the insertion order
def test_uids_file_order(m):
    reasoning.add(D, "report", 5, REPORT)
    reasoning.add(D, "investigation", 6, INVESTIGATION)
    reasoning.add(D, "report", 7, {**REPORT, "summary": "two"})
    assert reasoning.uids(D) == [5, 7, 6]


# a stray line decodes into the value, but the re-render differs - the detector
def test_off_template_tampered_block(m):
    reasoning.path(D).parent.mkdir(parents=True, exist_ok=True)
    reasoning.path(D).write_text(
        "# report\n\n---\nReport uid: 5\nOccurred: 1\nWhat happened: line one\nstray line\n---\n"
    )
    assert reasoning.off_template(D) == [5]


# a well-formed block re-renders to itself
def test_off_template_clean(m):
    reasoning.add(D, "report", 5, REPORT)
    assert reasoning.off_template(D) == []


# the file's sections may omit template sections, not reorder or repeat them
def test_in_order_subsequence(m):
    assert reasoning.in_order(["a", "b"], ["a", "b", "c"])
    assert reasoning.in_order(["a", "c"], ["a", "b", "c"])
    assert not reasoning.in_order(["b", "a"], ["a", "b"])
    assert not reasoning.in_order(["a", "a"], ["a", "b"])


# headers alone still list their sections, in file order
def test_section_names_file_order(m):
    reasoning.path(D).parent.mkdir(parents=True, exist_ok=True)
    reasoning.path(D).write_text("# report\n\n# investigation\n")
    assert reasoning.section_names(D) == ["report", "investigation"]
    assert reasoning.issues(D) == []
