"""Fixes for SQLFluff dialects that misparse SQL the guide recommends

SQLFluff has no hook for plugins to change dialects, so this wraps the function that loads them, and gives
each dialect it fixes a patched copy, leaving the original (which other dialects copy from) untouched.
"""

from collections.abc import Callable

from sqlfluff.core import dialects
from sqlfluff.core.dialects import Dialect
from sqlfluff.core.parser import AnyNumberOf, Anything, Bracketed, OneOf, Ref, Sequence


def _fix_ansi(dialect: Dialect) -> None:
    """Parse `CONSTRAINT name CHECK (...)` as a table constraint, not as a column named CONSTRAINT"""
    from sqlfluff.dialects.dialect_ansi import TableConstraintSegment

    # CONSTRAINT is reserved in SQL:2023
    dialect.sets("unreserved_keywords").discard("CONSTRAINT")
    dialect.sets("reserved_keywords").add("CONSTRAINT")

    class CheckTableConstraintSegment(TableConstraintSegment):
        """A table constraint, including CHECK (...)"""

        match_grammar = OneOf(
            Sequence(
                Sequence("CONSTRAINT", Ref("ObjectReferenceSegment"), optional=True),
                "CHECK",
                Bracketed(Ref("ExpressionSegment")),
            ),
            TableConstraintSegment.match_grammar,
        )

    dialect.replace(TableConstraintSegment=CheckTableConstraintSegment)


def _fix_mysql(dialect: Dialect) -> None:
    """Parse TIMESTAMP and DATETIME columns' types as data types, so they align like any other"""
    from sqlfluff.dialects.dialect_mysql import ColumnConstraintSegment, ColumnDefinitionSegment

    class TypedColumnDefinitionSegment(ColumnDefinitionSegment):
        """A column definition, with TIMESTAMP and DATETIME as data types"""

        match_grammar = Sequence(
            Ref("SingleIdentifierGrammar"),
            Ref("DatatypeSegment"),
            Bracketed(Anything(), optional=True),
            AnyNumberOf(Ref("ColumnConstraintSegment", optional=True)),
        )

    class OnUpdateColumnConstraintSegment(ColumnConstraintSegment):
        """A column constraint, including the ON UPDATE that TIMESTAMP and DATETIME columns take"""

        match_grammar = OneOf(
            ColumnConstraintSegment.match_grammar,
            Sequence(
                "ON",
                "UPDATE",
                OneOf(Ref("CurrentTimestampLikeFunctionSegment"), Ref("BareFunctionSegment")),
            ),
        )

    dialect.replace(
        ColumnDefinitionSegment=TypedColumnDefinitionSegment,
        ColumnConstraintSegment=OnUpdateColumnConstraintSegment,
    )


FIXES: dict[str, Callable[[Dialect], None]] = {"ansi": _fix_ansi, "mysql": _fix_mysql}

_load_raw_dialect = dialects.load_raw_dialect


def load_raw_dialect(label: str, base_module: str = "sqlfluff.dialects") -> Dialect:
    dialect = _load_raw_dialect(label, base_module)
    if label not in FIXES:
        return dialect
    fixed = dialect.copy_as(dialect.name, dialect.formatted_name, dialect.docstring)
    FIXES[label](fixed)
    return fixed


def install() -> None:
    """Make SQLFluff load the fixed dialects"""
    dialects.load_raw_dialect = load_raw_dialect
