"""TYP-02 Prefer `BOOLEAN` for logical values: use `true`/`false` instead of `1`/`0`"""

import re

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.expressions import code_children

BOOLEAN_NAME = re.compile(r"(is|has)_\w+", re.IGNORECASE)


class Rule_Guide_TY02(BaseRule):
    """TYP-02 Prefer `BOOLEAN` for logical values: use `true`/`false` instead of `1`/`0`"""

    name = "guide.typ02"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"comparison_operator", "column_definition"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        if context.segment.is_type("column_definition"):
            return self._column(context)

        return self._comparison(context)

    def _column(self, context: RuleContext) -> LintResult | None:
        name = context.segment.get_child("naked_identifier")
        data_type = context.segment.get_child("data_type")

        # TODO: Improve matching by column names (currently matches columns that "look like" boolean flags)
        if not name or not data_type or not BOOLEAN_NAME.fullmatch(name.raw):
            return None

        if data_type.raw.upper().startswith("BOOL"):
            return None

        return LintResult(
            anchor=data_type,
            description=f"Breaks rule TYP-02: Prefer `BOOLEAN` for logical values (`{name.raw}` is {data_type.raw})",
        )

    def _comparison(self, context: RuleContext) -> LintResult | None:
        if context.segment.raw not in ("=", "!=", "<>"):
            return None

        siblings = code_children(context.parent_stack[-1])
        index = siblings.index(context.segment)
        if index == 0 or index + 1 == len(siblings):
            return None

        sides = (siblings[index - 1], siblings[index + 1])
        has_flag = any(s.is_type("column_reference") and BOOLEAN_NAME.fullmatch(s.raw.split(".")[-1]) for s in sides)
        has_bit = any(s.is_type("numeric_literal", "integer_literal") and s.raw in ("0", "1") for s in sides)
        if not (has_flag and has_bit):
            return None

        return LintResult(
            anchor=context.segment,
            description="Breaks rule TYP-02: Prefer `BOOLEAN` for logical values: use `true`/`false` instead of `1`/`0`",
        )
