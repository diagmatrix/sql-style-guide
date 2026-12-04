"""Register the guide's rules with SQLFluff"""

from sqlfluff.core.plugin import hookimpl
from sqlfluff.core.rules import BaseRule


@hookimpl
def get_rules() -> list[type[BaseRule]]:
    from sqlfluff_sql_style_guide.rules.CL02 import Rule_Guide_CL02
    from sqlfluff_sql_style_guide.rules.CL05 import Rule_Guide_CL05
    from sqlfluff_sql_style_guide.rules.CL06 import Rule_Guide_CL06
    from sqlfluff_sql_style_guide.rules.DD01 import Rule_Guide_DD01
    from sqlfluff_sql_style_guide.rules.DD07 import Rule_Guide_DD07
    from sqlfluff_sql_style_guide.rules.EX02 import Rule_Guide_EX02
    from sqlfluff_sql_style_guide.rules.EX03 import Rule_Guide_EX03
    from sqlfluff_sql_style_guide.rules.NM04 import Rule_Guide_NM04
    from sqlfluff_sql_style_guide.rules.TY02 import Rule_Guide_TY02
    from sqlfluff_sql_style_guide.rules.TY03 import Rule_Guide_TY03
    from sqlfluff_sql_style_guide.rules.TY04 import Rule_Guide_TY04

    return [
        Rule_Guide_CL02,
        Rule_Guide_CL05,
        Rule_Guide_CL06,
        Rule_Guide_DD01,
        Rule_Guide_DD07,
        Rule_Guide_EX02,
        Rule_Guide_EX03,
        Rule_Guide_NM04,
        Rule_Guide_TY02,
        Rule_Guide_TY03,
        Rule_Guide_TY04,
    ]
