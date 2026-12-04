"""DDL-01 Every table must have at least one key"""

from sqlfluff.core.parser import BaseSegment
from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler


def _is_key(constraint: BaseSegment) -> bool:
    """Whether a table or column constraint is a PRIMARY KEY or UNIQUE"""
    return any(child.raw.upper() in ("PRIMARY", "UNIQUE") for child in constraint.get_children("keyword"))


class Rule_Guide_DD01(BaseRule):
    """DDL-01 Every table must have at least one key"""

    name = "guide.ddl01"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"create_table_statement"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        columns = context.segment.get_child("bracketed")
        # CREATE TABLE ... AS SELECT has no column list to put a key in.
        if not columns or not columns.get_child("column_definition"):
            return None

        constraints = columns.recursive_crawl(
            "table_constraint",
            "column_constraint_segment",
            "constraint_properties_segment",
        )
        if any(_is_key(constraint) for constraint in constraints):
            return None

        return LintResult(
            anchor=context.segment,
            description="Breaks rule DDL-01: Every table must have at least one key",
        )
