"""CLS-05 Prefer `WHERE` over `HAVING` when either would suffice"""

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.conditions import condition, split_conditions
from sqlfluff_sql_style_guide.rules.expressions import has_aggregate


class Rule_Guide_CL05(BaseRule):
    """CLS-05 Prefer `WHERE` over `HAVING` when either would suffice"""

    name = "guide.cls05"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"having_clause"})

    def _eval(self, context: RuleContext) -> list[LintResult] | None:
        node = condition(context.segment)
        if not node:
            return None

        # Select-list aliases may stand for aggregates (`HAVING total > 5`).
        select_clause = context.parent_stack[-1].get_child("select_clause")
        aliases: set[str] = set()
        if select_clause:
            aliases = {
                alias.raw.lower()
                for alias_expression in select_clause.recursive_crawl("alias_expression")
                for alias in alias_expression.recursive_crawl("naked_identifier")
            }

        results: list[LintResult] = []
        for part in split_conditions(node, ("AND",)):
            references = {ref.raw.lower() for s in part for ref in s.recursive_crawl("naked_identifier")}
            if not has_aggregate(part) and not references & aliases:
                results.append(
                    LintResult(
                        anchor=part[0],
                        description="Breaks rule CLS-05: Prefer WHERE over HAVING when either would suffice",
                    )
                )
        return results
