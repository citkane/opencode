# the incidents domain's REASONING headers, provided to the data mechanism

from data import register_template

register_template("incidents", "report", "Report uid", (
    ("Occurred", "time"),
    ("What happened", "summary"),
    ("Suspected", "face"),
    ("Pending", "pending"),
))
register_template("incidents", "investigation", "Investigation uid", (
    ("Report uid", "report_uid"),
    ("Conclusion", "conclusion"),
    ("Verdict", "verdict"),
    ("Face", "face"),
))
