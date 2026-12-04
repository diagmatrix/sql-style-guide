"""EXP-02 Use `CASE` for conditional logic"""

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.conditions import condition
from sqlfluff_sql_style_guide.rules.expressions import code_children, normalized


class Rule_Guide_EX02(BaseRule):
    """EXP-02 Use `CASE` for conditional logic"""

    name = "guide.exp02"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"case_expression"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        whens = [child for child in code_children(context.segment) if child.is_type("when_clause")]
        # A simple CASE already has its expression before the first WHEN
        if len(whens) < 2 or code_children(context.segment)[1] is not whens[0]:
            return None

        compared: set[str] = set()
        first = None
        for when in whens:
            node = condition(when)
            parts = code_children(node) if node and node.is_type("expression") else []
            if len(parts) != 3 or parts[1].raw != "=":
                return None

            compared.add(normalized(parts[0]))
            first = first or parts[0]

        if len(compared) != 1 or not first:
            return None

        return LintResult(
            anchor=context.segment,
            description=f"Breaks rule EXP-02: Use `CASE` for conditional logic (`CASE {first.raw} WHEN ...`)",
        )
