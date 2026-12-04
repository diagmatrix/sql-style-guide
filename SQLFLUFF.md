# SQLFluff configuration notes

Known limitations of [`.sqlfluff`](.sqlfluff) against the guide, checked with
SQLFluff 4.6.0 against [`examples/`](examples/), which holds a Good and a Bad
example for every rule (`examples/good/<code>.sql`, `examples/bad/<code>.sql`).

[`examples/check.py`](examples/check.py) checks that every good example lints
clean and every bad example is flagged by the SQLFluff rules listed for it in
[`examples/expected.toml`](examples/expected.toml), which also records the known
gaps below. It lints the examples once per dialect listed in `expected.toml`
(`ansi`, `mysql`, `postgres`, `snowflake`, `sqlite` and `tsql`), with each
dialect's differences under `[overrides.<dialect>]`. Pass dialect names to
check only those (`python examples/check.py postgres`). `bigquery` is not
checked: it cannot parse the guide's `CREATE TABLE` examples.

The [SQLFluff workflow](.github/workflows/sqlfluff.yml) runs it on
every push to `main` and pull request, together with the plugin's own tests.
Run them locally with:

```bash
uv run --no-project --with sqlfluff==4.6.0 --with-editable ./plugin python examples/check.py
uv run --no-project --with sqlfluff==4.6.0 --with-editable ./plugin python plugin/test_rules.py
```

## Plugin

Rules SQLFluff has no equivalent for live in a plugin, [`plugin/`](plugin/).
Each one reports a `Guide_` code (SQLFluff codes are limited to four
characters) and names the guide rule in its message:

| Code | Guide rule |
| --- | --- |
| `Guide_TY04` | TYP-04: date/time strings must be ISO 8601 typed literals |
| `Guide_EX03` | EXP-03: `= true`, bare `flag` and `NOT flag` conditions |
| `Guide_DD07` | DDL-07: `SELECT *` in a view |
| `Guide_CL05` | CLS-05: `HAVING` conditions with no aggregate |
| `Guide_NM04` | NAM-04: SQL:2023 reserved words as table, column, CTE or alias names (replaces RF04) |
| `Guide_EX02` | EXP-02: a searched `CASE` whose `WHEN`s all compare the same expression with `=` |
| `Guide_CL02` | CLS-02: `GROUP BY` on exactly the selected columns, with no aggregate or `HAVING` |
| `Guide_CL06` | CLS-06: `GROUP BY` repeating an aliased expression (skipped for `tsql` and `oracle`) |
| `Guide_TY02` | TYP-02: `is_` / `has_` columns compared with `1` / `0` or declared as non-`BOOLEAN` |
| `Guide_TY03` | TYP-03: literal defaults that don't match the column type |
| `Guide_DD01` | DDL-01: a `CREATE TABLE` with no `PRIMARY KEY` or `UNIQUE` |

Install it next to SQLFluff to use the configuration in another project:

```bash
pip install "git+https://github.com/diagmatrix/sql-style-guide#subdirectory=plugin"
```

## Problems with the current configuration

False positives on SQL that follows the guide:

- **Named constraints under ANSI (DDL-02, DDL-05, LAY-10).** The `ansi` dialect
  parses `CONSTRAINT chk_x CHECK (...)` as a column named `CONSTRAINT`. That
  triggers false CP02, CP05 and LT01 (alignment) errors on the whole
  table. Dialects such as `postgres` parse it correctly.
- **Other constraints under ANSI (DDL-02, DDL-06).** The `ansi` dialect cannot
  parse an unnamed table-level `CHECK (...)` or `SIMILAR TO`, so the whole
  statement is reported as unparsable (PRS).
- **Column constraint alignment (LAY-10).** SQLFluff only aligns constraints
  among the columns that have one. When the longest data type belongs to a
  column without constraints, correctly aligned constraints are flagged.
- **Named table constraints (LAY-10).** Padding constraint names so their
  `CHECK (...)` / `FOREIGN KEY (...)` bodies line up is flagged as extra spacing
  (LT01).
- **`DISTINCT` on its own line (CLS-02).** LT10 is disabled, but LT02 still
  wants `DISTINCT` unindented below `SELECT`. Use `-- noqa: LT02` on that line.
- **`*` in multi-table queries.** RF02 asks to qualify a bare `*` when more than
  one table is referenced.

Rules only partly enforced:

- **LAY-12.** `AND` / `OR` must lead their line, but short conditions are not
  forced onto separate lines.
- **LAY-21.** Window functions longer than 120 characters are flagged (LT05),
  but short ones split across lines are not.
- **KWD-03.** CV09 blocks a list of vendor-specific functions with an ANSI
  equivalent (`date_part`, `nvl`, `getdate`, ...). Others pass; extend
  `blocked_words` under `convention.blocked_words` as needed. It also flags
  identifiers with those names, such as a column called `len`.
- **TYP-02.** Column types are unknown in queries, so flags are recognised by
  their `is_` / `has_` names (NAM-08).
- **TYP-03.** Only literal defaults are checked, for boolean, numeric and text
  types.
- **NAM-02.** CV09 blocks the `tbl_`, `sp_` and `vw_` prefixes. Descriptive,
  unabbreviated names and `table_column` aliases cannot be checked.
- **NAM-11.** CV09 blocks the `cte_` prefix and `_cte` suffix on every name,
  not only CTEs.
- **ALI-03.** Aliases need at least 3 characters; whether they are meaningful
  cannot be checked.
- **CLS-01.** AM02 asks for `UNION ALL` or `UNION DISTINCT`, not for `UNION ALL`
  specifically.
- **CLS-07.** ST06 orders wildcards, then plain columns, then expressions; it
  does not know about aggregates.

Dialect-specific problems, all recorded in `expected.toml`:

- **Parsing.** Named `CHECK` constraints only break under `ansi`; every other
  dialect parses them. Quoted names (NAM-03) and reserved words (NAM-04) are
  unparsable outside `ansi`, which still fails the bad examples. SQLFluff's
  `postgres` dialect also reserves `MERGES`, which PostgreSQL does not.
- **`tsql`.** `coalesce`, `string_agg` and `row_number` are parsed as keywords,
  so CP01 wants them uppercase (against KWD-04). STR-04 does not apply (no
  `JOIN ... USING`), and `Guide_CL06` is skipped (no `GROUP BY` on aliases).
- **`mysql`.** `TIMESTAMP` is parsed as a keyword, not a data type, so
  `CREATE TABLE` alignment (LAY-10) breaks on it.
- **CLS-01.** AM02 does not flag a bare `UNION` in `postgres`, `sqlite` or
  `tsql`.

## Rules not covered

Neither SQLFluff nor the plugin enforces these rules:

| Group | Rules |
| --- | --- |
| Layout | LAY-17, LAY-19, LAY-20 |
| Naming | NAM-03 (partly, via RF05), NAM-05, NAM-06, NAM-07, NAM-08, NAM-09, NAM-10 |
| Aliasing | ALI-04 |
| Comments | CMT-01, CMT-02, CMT-03 |
| Data types | TYP-01 |
| Expressions | EXP-01, EXP-05 |
| Structure | STR-02, STR-03, STR-06 |
| Clauses | CLS-03 |
| Schema | DDL-02, DDL-03, DDL-04, DDL-05, DDL-06, DDL-08 |

The mechanical ones (LAY-17, LAY-19, LAY-20, CMT-01, EXP-01, STR-02, STR-06,
DDL-02 to DDL-05) could become plugin rules. The rest need human judgement.
