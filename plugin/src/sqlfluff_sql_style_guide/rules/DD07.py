"""DDL-07 Always explicitly name the columns a view exposes"""

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler


class Rule_Guide_DD07(BaseRule):
    """DDL-07 Always explicitly name the columns a view exposes"""

    name = "guide.ddl07"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"create_view_statement"})

    def _eval(self, context: RuleContext) -> list[LintResult] | None:
        return [
            LintResult(
                anchor=wildcard, description="Breaks rule DDL-07: Always explicitly name the columns a view exposes."
            )
            for wildcard in context.segment.recursive_crawl("wildcard_expression")
        ]
