"""TYP-04 Use ISO 8601 format for date/time values and ISO temporal syntax in queries"""

import re

from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

DATE_LIKE = re.compile(
    r"\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}([ T]\d{1,2}:\d{2}(:\d{2}(\.\d+)?)?)?"
    r"|\d{1,2}:\d{2}(:\d{2}(\.\d+)?)?"
)
_TIME = r"\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}(:?\d{2})?)?"
ISO = {
    "DATE": re.compile(r"\d{4}-\d{2}-\d{2}"),
    "TIME": re.compile(_TIME),
    "TIMESTAMP": re.compile(r"\d{4}-\d{2}-\d{2}T" + _TIME),
}


class Rule_Guide_TY04(BaseRule):
    """TYP-04 Use ISO 8601 format for date/time values and ISO temporal syntax in queries"""

    name = "guide.typ04"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"quoted_literal", "date_constructor_literal"})

    def _eval(self, context: RuleContext) -> LintResult | None:
        value = context.segment.raw[1:-1]
        if context.segment.is_type("quoted_literal"):
            if DATE_LIKE.fullmatch(value):
                return LintResult(
                    anchor=context.segment,
                    description=(
                        f"Breaks rule TYP-04: Date/time string {context.segment.raw} should be a typed literal, "
                        "e.g. DATE '2024-09-01'."
                    ),
                )
            return None

        siblings = context.parent_stack[-1].segments
        keyword = next(
            (s for s in reversed(siblings[: context.segment_idx]) if s.is_code),
            None,
        )
        if not keyword:
            return None

        pattern = ISO.get(keyword.raw.upper())
        if pattern and not pattern.fullmatch(value):
            return LintResult(
                anchor=context.segment,
                description=f"Breaks rule TYP-04: {keyword.raw} literal {context.segment.raw} is not ISO 8601.",
            )

        return None
