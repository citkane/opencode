# the snippet template's seams: render, decode, and the value rules

import incidents  # noqa: F401  the incidents' headers in the template registry

from data.reasoning_voice import decode_block, has_section, render_block, words


# the round trip

# the report's block round trips; booleans land as their words
def test_render_decode_report(m):
    data = {"time": "1000", "summary": "a summary", "face": "error", "pending": True}
    block = render_block("incidents", "report", "5", data)
    uid, decoded = decode_block("incidents", "report", block)
    assert uid == "5"
    assert decoded == {"time": "1000", "summary": "a summary", "face": "error", "pending": "true"}


# the investigation's block round trips
def test_render_decode_investigation(m):
    data = {"report_uid": "5", "conclusion": "the bug", "verdict": False, "face": "confusion"}
    block = render_block("incidents", "investigation", "9", data)
    uid, decoded = decode_block("incidents", "investigation", block)
    assert uid == "9"
    assert decoded == {"report_uid": "5", "conclusion": "the bug", "verdict": "false", "face": "confusion"}


# an empty field is omitted on render, and decodes back to empty
def test_render_omits_empty_fields(m):
    block = render_block("incidents", "report", "5", {"time": "1000"})
    assert block == "---\nReport uid: 5\nOccurred: 1000\n---"
    uid, decoded = decode_block("incidents", "report", block)
    assert decoded == {"time": "1000", "summary": "", "face": "", "pending": ""}


# a value line that reads as a field is kept in the value by the continuation indent
def test_round_trip_field_like_value(m):
    data = {"time": "1", "summary": "line one\nPending: a trap", "face": "error", "pending": False}
    uid, decoded = decode_block("incidents", "report", render_block("incidents", "report", "7", data))
    assert decoded["summary"] == "line one\nPending: a trap"
    assert decoded["pending"] == "false"


# the decode

# a block without its uid line does not decode
def test_decode_missing_uid_line(m):
    try:
        decode_block("incidents", "report", "---\nOccurred: 1\n---")
        raise AssertionError("a block without its uid line decoded")
    except IndexError:
        pass


# a field-looking line without the indent re-reads as a field, over the value
def test_decode_unindented_field_line(m):
    block = "---\nReport uid: 5\nOccurred: 1\nWhat happened: line one\nPending: no\n---"
    uid, decoded = decode_block("incidents", "report", block)
    assert decoded["summary"] == "line one"
    assert decoded["pending"] == "no"


# the continuation indent is stripped from the decoded value
def test_decode_continuation_strip(m):
    block = "---\nReport uid: 5\nOccurred: 1\nWhat happened: first\n  second\n---"
    uid, decoded = decode_block("incidents", "report", block)
    assert decoded["summary"] == "first\nsecond"


# the rules

# the value's word form: booleans are their words, everything else is str
def test_words(m):
    assert words(True) == "true"
    assert words(False) == "false"
    assert words(5) == "5"
    assert words("x") == "x"


# only the declared (domain, section) pairs carry a template
def test_has_section(m):
    assert has_section("incidents", "report")
    assert has_section("incidents", "investigation")
    assert not has_section("incidents", "mandate")
    assert not has_section("extraction", "report")
