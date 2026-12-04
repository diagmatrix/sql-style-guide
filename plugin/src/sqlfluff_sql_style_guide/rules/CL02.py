"""CLS-02 Use `SELECT DISTINCT` instead of `GROUP BY` on all columns when deduplicating"""

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.expressions import code_children, has_aggregate, normalized


class Rule_Guide_CL02(BaseRule):
    """CLS-02 Use `SELECT DISTINCT` instead of `GROUP BY` on all columns when deduplicating"""

    name = "guide.cls02"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"groupby_clause"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        select_statement = context.parent_stack[-1]
        select_clause = select_statement.get_child("select_clause")
        if not select_clause or select_statement.get_child("having_clause"):
            return None

        elements = select_clause.get_children("select_clause_element")
        if has_aggregate(elements):
            return None

        selected: set[str] = set()
        for element in elements:
            # Do not compare the alias, only the expression itself
            alias = element.get_child("alias_expression")
            selected.add(normalized(element).removesuffix(normalized(alias) if alias else ""))

        grouped: set[str] = {
            normalized(child) for child in code_children(context.segment) if not child.is_type("keyword", "comma")
        }
        if selected != grouped:
            return None

        return LintResult(
            anchor=context.segment,
            description=(
                "Breaks rule CLS-02: Use `SELECT DISTINCT` instead of `GROUP BY` on all columns when deduplicating"
            ),
        )
