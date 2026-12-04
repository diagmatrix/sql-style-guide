"""Edge cases the guide's examples don't cover: python plugin/test_rules.py"""

import sqlfluff


def hits(rule: str, sql: str) -> int:
    return sum(v["code"] == rule for v in sqlfluff.lint(sql, dialect="ansi", rules=[rule]))


# TYP-04
assert hits("Guide_TY04", "SELECT\n    cast('2024-01-01' AS DATE) AS d\nFROM t\n") == 1
assert hits("Guide_TY04", "SELECT\n    DATE '01/09/2024' AS d\nFROM t\n") == 1
assert hits("Guide_TY04", "SELECT\n    TIMESTAMP '2025-07-31 23:59:59' AS d\nFROM t\n") == 1
assert hits("Guide_TY04", "SELECT\n    TIMESTAMP '2025-07-31T23:59:59.5+02:00' AS d\nFROM t\n") == 0
assert hits("Guide_TY04", "SELECT\n    TIME '10:00' AS d\nFROM t\n") == 0
assert hits("Guide_TY04", "SELECT\n    'v1.2.3' AS version\nFROM t\n") == 0

# EXP-03
assert hits("Guide_EX03", "SELECT\n    is_active = true AS a\nFROM t\n") == 1
assert hits("Guide_EX03", "SELECT\n    a\nFROM t\nWHERE\n    (x = 1 OR is_new)\n") == 1
assert hits("Guide_EX03", "SELECT\n    CASE WHEN is_new THEN 1 END AS a\nFROM t\n") == 1
assert hits("Guide_EX03", "SELECT\n    CASE status WHEN other_status THEN 1 END AS a\nFROM t\n") == 0
assert hits("Guide_EX03", "SELECT\n    a\nFROM t\nWHERE\n    NOT EXISTS (SELECT\n        1\n    FROM u)\n") == 0
assert hits("Guide_EX03", "SELECT\n    a\nFROM t\nWHERE\n    is_new IS true\n    AND b = 1\n") == 0

# DDL-07
assert hits("Guide_DD07", "CREATE VIEW v AS\nSELECT\n    count(*) AS n\nFROM t\n") == 0
assert hits("Guide_DD07", "SELECT\n    *\nFROM t\n") == 0

# CLS-05
having = "SELECT\n    a,\n    count(*) AS total\nFROM t\nGROUP BY a\nHAVING\n    {}\n"
assert hits("Guide_CL05", having.format("total > 5")) == 0
assert hits("Guide_CL05", having.format("count(*) > 5 AND a = 1")) == 1
assert hits("Guide_CL05", having.format("(count(*) > 5 OR a = 1)")) == 0

print("ok")
