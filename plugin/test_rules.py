"""Edge cases the guide's examples don't cover: python plugin/test_rules.py"""

import sqlfluff


def hits(rule: str, sql: str, dialect: str = "ansi") -> int:
    return sum(v["code"] == rule for v in sqlfluff.lint(sql, dialect=dialect, rules=[rule]))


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

# NAM-04
assert hits("Guide_NM04", "SELECT\n    id AS user\nFROM t\n") == 1
assert hits("Guide_NM04", "CREATE TABLE rank (\n    id INTEGER PRIMARY KEY\n)\n") == 1
assert hits("Guide_NM04", "SELECT\n    name,\n    type\nFROM t AS transactions\n") == 0
assert hits("Guide_NM04", "SELECT\n    user_id AS id\nFROM t\n") == 0

# EXP-02
case = "SELECT\n    CASE\n        WHEN {} THEN 1\n        WHEN {} THEN 2\n    END AS a\nFROM t\n"
assert hits("Guide_EX02", case.format("x = 1", "x = 2")) == 1
assert hits("Guide_EX02", case.format("x = 1", "y = 2")) == 0
assert hits("Guide_EX02", case.format("x = 1", "x > 2")) == 0
assert hits("Guide_EX02", "SELECT\n    CASE WHEN x = 1 THEN 1 END AS a\nFROM t\n") == 0

# CLS-02
assert hits("Guide_CL02", "SELECT\n    a,\n    b\nFROM t\nGROUP BY b, a\n") == 1
assert hits("Guide_CL02", "SELECT\n    a,\n    count(*) AS n\nFROM t\nGROUP BY a\n") == 0
assert hits("Guide_CL02", "SELECT\n    a\nFROM t\nGROUP BY a, b\n") == 0
assert hits("Guide_CL02", "SELECT\n    a\nFROM t\nGROUP BY a\nHAVING\n    count(*) > 1\n") == 0

# CLS-06
grouped = "SELECT\n    upper(a) AS a_upper,\n    count(*) AS n\nFROM t\nGROUP BY {}\n"
assert hits("Guide_CL06", grouped.format("upper(a)")) == 1
assert hits("Guide_CL06", grouped.format("a_upper")) == 0
assert hits("Guide_CL06", "SELECT\n    a AS b,\n    count(*) AS n\nFROM t\nGROUP BY a\n") == 0
assert sum(v["code"] == "Guide_CL06" for v in sqlfluff.lint(grouped.format("upper(a)"), dialect="tsql")) == 0

# TYP-02
assert hits("Guide_TY02", "SELECT\n    a\nFROM t\nWHERE\n    t.has_access != 0\n") == 1
assert hits("Guide_TY02", "CREATE TABLE t (\n    is_active SMALLINT\n)\n") == 1
assert hits("Guide_TY02", "SELECT\n    a\nFROM t\nWHERE\n    item_count = 1\n") == 0

# TYP-03
assert hits("Guide_TY03", "CREATE TABLE t (\n    code VARCHAR(10) DEFAULT 0\n)\n") == 1
assert hits("Guide_TY03", "CREATE TABLE t (\n    amount NUMERIC(8, 2) DEFAULT NULL\n)\n") == 0
assert hits("Guide_TY03", "CREATE TABLE t (\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n)\n") == 0

# DDL-01
assert hits("Guide_DD01", "CREATE TABLE t (\n    id INTEGER UNIQUE\n)\n") == 0
assert hits("Guide_DD01", "CREATE TABLE t (\n    id INTEGER,\n\n    CONSTRAINT pk_t PRIMARY KEY (id)\n)\n") == 0
assert (
    hits(
        "Guide_DD01",
        "CREATE TABLE t (\n    id INTEGER,\n    u_id INTEGER,\n\n    FOREIGN KEY (u_id) REFERENCES u (id)\n)\n",
    )
    == 1
)
assert hits("Guide_DD01", "CREATE TABLE t AS\nSELECT\n    a\nFROM u\n") == 0

# Dialects that parse the same SQL differently
date_filter = "SELECT\n    a\nFROM t\nWHERE\n    d > DATE '{}'\n"
assert hits("Guide_TY04", date_filter.format("2024-09-01"), "postgres") == 0
assert hits("Guide_TY04", date_filter.format("01/09/2024"), "postgres") == 1
keyed = "CREATE TABLE t (\n    id INTEGER NOT NULL,\n\n    PRIMARY KEY (id)\n)\n"
assert hits("Guide_DD01", keyed, "snowflake") == 0
assert hits("Guide_TY02", "SELECT\n    a\nFROM t\nWHERE\n    is_active = 1\n", "tsql") == 1
bad_default = "CREATE TABLE t (\n    is_paid BOOLEAN NOT NULL DEFAULT 1\n)\n"
assert hits("Guide_TY03", bad_default, "sqlite") == 1
assert hits("Guide_TY03", bad_default, "snowflake") == 1

print("ok")
