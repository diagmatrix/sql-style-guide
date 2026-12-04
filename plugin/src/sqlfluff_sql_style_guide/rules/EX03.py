"""EXP-03 Be explicit in boolean conditions"""

from sqlfluff.core.parser import BaseSegment
from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.conditions import condition, split_conditions


class Rule_Guide_EX03(BaseRule):
    """EXP-03 Be explicit in boolean conditions"""

    name = "guide.exp03"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler(
        {"comparison_operator", "where_clause", "having_clause", "join_on_condition", "when_clause"}
    )

    def _eval(self, context: RuleContext) -> list[LintResult] | None:
        segment = context.segment
        if segment.is_type("comparison_operator"):
            return self._comparison(context)

        # A simple CASE compares values only (CASE X WHEN Y THEN ...)
        if segment.is_type("when_clause"):
            case = context.parent_stack[-1]
            first_code = next(s for s in case.segments if s.is_code and not s.is_type("keyword"))
            if first_code is not segment:
                return None

        node = condition(segment)
        return self._conditions(node) if node else None

    def _comparison(self, context: RuleContext) -> list[LintResult] | None:
        if context.segment.raw not in ("=", "!=", "<>"):
            return None

        siblings = [s for s in context.parent_stack[-1].segments if s.is_code]
        index = siblings.index(context.segment)
        neighbours = siblings[max(index - 1, 0) : index] + siblings[index + 1 : index + 2]
        if any(s.is_type("boolean_literal") for s in neighbours):
            return [
                LintResult(
                    anchor=context.segment,
                    description=f"Breaks rule EXP-03: Use IS true / IS false instead of '{context.segment.raw}'.",
                )
            ]
        return None

    def _conditions(self, node: BaseSegment) -> list[LintResult]:
        results: list[LintResult] = []
        for part in split_conditions(node, ("AND", "OR")):
            if len(part) == 1 and part[0].is_type("column_reference"):
                results.append(
                    LintResult(
                        anchor=part[0],
                        description=f"Breaks rule EXP-03: Write '{part[0].raw} IS true' instead of a bare boolean.",
                    )
                )
            elif len(part) == 2 and part[0].raw.upper() == "NOT" and part[1].is_type("column_reference"):
                results.append(
                    LintResult(
                        anchor=part[0],
                        description=f"Breaks rule EXP-03: Write '{part[1].raw} IS false' instead of 'NOT {part[1].raw}'.",
                    )
                )
            elif len(part) == 1 and part[0].is_type("bracketed"):
                inner = condition(part[0])
                if inner:
                    results += self._conditions(inner)

        return results
