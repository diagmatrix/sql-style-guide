"""SQLFluff's CP01, leaving function names to CP03"""

from sqlfluff.core.rules import LintResult, RuleContext
from sqlfluff.rules.capitalisation.CP01 import Rule_CP01


class Rule_Guide_CP01(Rule_CP01):
    """SQLFluff's CP01, leaving function names to CP03 (KWD-04)

    Replaces SQLFluff's CP01, which wants functions that a dialect parses as keywords (tsql's `coalesce`, `cast`,
    `row_number`, ...) uppercase. Configured in `[sqlfluff:rules:capitalisation.keywords]`, as CP01 is.
    """

    name = "guide.keywords"
    groups = ("all", "guide")

    @classmethod
    def get_config_ref(cls) -> str:
        return Rule_CP01.name

    def _eval(self, context: RuleContext) -> LintResult | None:
        if context.parent_stack and context.parent_stack[-1].is_type("function_name"):
            return LintResult(memory=context.memory)
        return super()._eval(context)
