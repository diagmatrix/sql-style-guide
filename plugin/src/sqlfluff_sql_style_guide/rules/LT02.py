"""SQLFluff's LT02, plus CLS-02's `DISTINCT` on its own line"""

from sqlfluff.core.rules import LintResult, RuleContext
from sqlfluff.rules.layout.LT02 import Rule_LT02
from sqlfluff.utils.reflow.reindent import construct_single_indent


class Rule_Guide_LT02(Rule_LT02):
    """SQLFluff's LT02, wanting `DISTINCT` on its own line indented under `SELECT` (CLS-02)

    Replaces SQLFluff's LT02, which wants it level with `SELECT`
    """

    name = "guide.indent"
    groups = ("all", "guide")

    @classmethod
    def get_config_ref(cls) -> str:
        return Rule_LT02.name

    def _eval(self, context: RuleContext) -> list[LintResult]:
        lines = context.segment.raw.split("\n")
        unit = construct_single_indent(
            context.config.get("indent_unit", ["indentation"]),
            context.config.get("tab_space_size", ["indentation"]),
        )

        def indent(line_no: int) -> str:
            line = lines[line_no - 1]
            return line[: len(line) - len(line.lstrip())]

        modifier_lines: set[int] = set()
        results: list[LintResult] = []
        for clause in context.segment.recursive_crawl("select_clause"):
            modifier = clause.get_child("select_clause_modifier")
            if not modifier:
                continue
            line_no, line_pos = modifier.pos_marker.working_loc
            # Only a modifier starting its own line, after the SELECT keyword's line
            if line_no == clause.pos_marker.working_line_no or line_pos != len(indent(line_no)) + 1:
                continue
            modifier_lines.add(line_no)
            if indent(line_no) != indent(clause.pos_marker.working_line_no) + unit:
                results.append(
                    LintResult(
                        anchor=modifier,
                        description=f"Breaks rule CLS-02: Indent '{modifier.raw}' one level under SELECT",
                    )
                )

        # LT02 wants the modifier level with SELECT
        kept = [r for r in super()._eval(context) if r.anchor.pos_marker.working_line_no not in modifier_lines]
        return kept + results
