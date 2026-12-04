"""SQLFluff's LT01, plus LAY-10's aligned named table constraints"""

from sqlfluff.core.parser import BaseSegment, WhitespaceSegment
from sqlfluff.core.rules import LintFix, LintResult, RuleContext
from sqlfluff.rules.layout.LT01 import Rule_LT01


def _named_constraint_gaps(root: BaseSegment) -> dict[int, list[tuple[BaseSegment, BaseSegment]]]:
    """The whitespace between each constraint name and its body, keyed by the brackets holding the constraints

    Each entry is (name, whitespace), for constraints written `CONSTRAINT name <body>` on one line.
    """
    gaps: dict[int, list[tuple[BaseSegment, BaseSegment]]] = {}
    for bracketed in root.recursive_crawl("bracketed"):
        # snowflake parses table constraints as constraint_properties_segment
        for constraint in bracketed.get_children("table_constraint", "constraint_properties_segment"):
            children = constraint.segments
            code = [child for child in children if child.is_code]
            if len(code) < 3 or code[0].raw.upper() != "CONSTRAINT":
                continue
            name = code[1]
            after = children[children.index(name) + 1]
            if after.is_type("whitespace"):
                gaps.setdefault(id(bracketed), []).append((name, after))
    return gaps


class Rule_Guide_LT01(Rule_LT01):
    """SQLFluff's LT01, letting named table constraints line up their bodies (LAY-10)

    Replaces SQLFluff's LT01, which wants a single space after a constraint name
    """

    name = "guide.spacing"
    groups = ("all", "guide")

    @classmethod
    def get_config_ref(cls) -> str:
        return Rule_LT01.name

    def _eval(self, context: RuleContext) -> list[LintResult] | None:
        groups = _named_constraint_gaps(context.segment)
        gap_ids = {id(gap) for group in groups.values() for _, gap in group}
        results = [result for result in super()._eval(context) or [] if id(result.anchor) not in gap_ids]

        for group in groups.values():
            name_ends = [name.pos_marker.working_loc_after(name.raw)[1] for name, _ in group]
            target = max(name_ends) + 1
            for (_, gap), name_end in zip(group, name_ends, strict=True):
                if name_end + len(gap.raw) != target:
                    results.append(
                        LintResult(
                            anchor=gap,
                            fixes=[LintFix.replace(gap, [WhitespaceSegment(" " * (target - name_end))])],
                            description="Breaks rule LAY-10: Align the bodies of named table constraints",
                        )
                    )
        return results
