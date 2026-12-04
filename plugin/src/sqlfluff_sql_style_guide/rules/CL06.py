"""CLS-06 Use lateral column aliasing when grouping by name"""

from sqlfluff.core.parser import BaseSegment
from sqlfluff.core.rules import BaseRule, LintResult, RuleContext
from sqlfluff.core.rules.crawlers import SegmentSeekerCrawler

from sqlfluff_sql_style_guide.rules.expressions import code_children, normalized

# TODO: Add dialects that cannot GROUP BY a select-list alias.
NO_LATERAL_ALIASES = {"tsql", "oracle"}


class Rule_Guide_CL06(BaseRule):
    """CLS-06 Use lateral column aliasing when grouping by name"""

    name = "guide.cls06"
    groups = ("all", "guide")
    crawl_behaviour = SegmentSeekerCrawler({"groupby_clause"})

    def _eval(self, context: RuleContext) -> list[LintResult] | None:
        if context.dialect.name in NO_LATERAL_ALIASES:
            return None
        select_clause = context.parent_stack[-1].get_child("select_clause")
        if not select_clause:
            return None

        # Aliased expressions of the select list, other than plain columns.
        aliases: dict[str, BaseSegment] = {}
        for element in select_clause.get_children("select_clause_element"):
            alias = element.get_child("alias_expression")
            expression = code_children(element)[0]
            if alias and not expression.is_type("column_reference"):
                child = alias.get_child("naked_identifier")
                if child:
                    aliases[normalized(expression)] = child

        return [
            LintResult(
                anchor=child,
                description=(
                    "Breaks rule CLS-06: Use lateral column aliasing when grouping by name"
                    f" (`GROUP BY {aliases[normalized(child)].raw}`)"
                ),
            )
            for child in code_children(context.segment)
            if normalized(child) in aliases and aliases[normalized(child)]
        ]
