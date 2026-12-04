"""Helpers shared by the rules"""

from sqlfluff.core.parser import BaseSegment


def condition(clause: BaseSegment) -> BaseSegment | None:
    """The condition inside a WHERE / HAVING / ON / WHEN clause or brackets"""
    return next(
        (s for s in clause.segments if s.is_code and not s.is_type("keyword", "start_bracket", "end_bracket")),
        None,
    )


def split_conditions(node: BaseSegment, operators: tuple[str, ...]) -> list[list[BaseSegment]]:
    """Split a condition into its operands on top-level AND / OR operators"""
    if not node.is_type("expression"):
        return [[node]]

    parts: list[list[BaseSegment]] = [[]]
    for segment in node.segments:
        if not segment.is_code:
            continue
        if segment.is_type("binary_operator") and segment.raw.upper() in operators:
            parts.append([])
        else:
            parts[-1].append(segment)

    return [part for part in parts if part]
