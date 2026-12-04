"""TYP-03 Default values should match the column type"""

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.expressions import code_children

LITERALS = {
    "boolean_literal": {"BOOL", "BOOLEAN"},
    "numeric_literal": {
        "BIGINT", "DEC", "DECIMAL", "DOUBLE", "FLOAT", "INT", "INTEGER", "NUMERIC", "REAL", "SMALLINT", "TINYINT",
    },
    "quoted_literal": {"CHAR", "CHARACTER", "NCHAR", "NVARCHAR", "STRING", "TEXT", "VARCHAR"},
}  # fmt: skip
EXPECTED = {data_type: literal for literal, data_types in LITERALS.items() for data_type in data_types}
ALIASES = {"integer_literal": "numeric_literal"}
LITERAL_TYPES = (*LITERALS, *ALIASES, "null_literal")


class Rule_Guide_TY03(BaseRule):
    """TYP-03 Default values should match the column type

    Only literal defaults are checked
    """

    name = "guide.typ03"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"column_definition"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        data_type = context.segment.get_child("data_type")
        if not data_type:
            return None

        expected = EXPECTED.get(data_type.raw.upper().split("(")[0].split()[0])
        if not expected:
            return None

        for constraint in context.segment.get_children("column_constraint_segment"):
            parts = code_children(constraint)
            index = next((i for i, part in enumerate(parts) if part.raw.upper() == "DEFAULT"), None)
            if index is None or index + 1 == len(parts):
                continue

            value = parts[index + 1]
            while value.is_type("expression") and len(code_children(value)) == 1:
                value = code_children(value)[0]
            if not value.is_type(*LITERAL_TYPES) or value.is_type("null_literal"):
                continue
            if ALIASES.get(value.get_type(), value.get_type()) != expected:
                return LintResult(
                    anchor=value,
                    description=(
                        f"Breaks rule TYP-03: Default values should match the column type ({value.raw} for {data_type.raw})"
                    ),
                )

        return None
