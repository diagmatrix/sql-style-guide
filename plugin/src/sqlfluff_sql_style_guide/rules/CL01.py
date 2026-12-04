"""CLS-01 Prefer `UNION ALL` over `UNION`"""

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler


class Rule_Guide_CL01(BaseRule):
    """CLS-01 Prefer `UNION ALL` over `UNION`

    Replaces SQLFluff's AM02, which skips dialects such as postgres
    """

    name = "guide.cls01"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"set_operator"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        words = context.segment.raw.upper().split()
        if words[0] != "UNION" or "ALL" in words or "DISTINCT" in words:
            return None

        return LintResult(
            anchor=context.segment,
            description="Breaks rule CLS-01: Use UNION ALL, or UNION DISTINCT when removing duplicates is required",
        )
