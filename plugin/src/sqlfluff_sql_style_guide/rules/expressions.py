"""Helpers shared by the rules that compare or classify expressions"""

from sqlfluff.core.parser import BaseSegment

# TODO: extend it when a dialect's own aggregate shows up as a false positive
AGGREGATES = {
    "any_value",
    "array_agg",
    "avg",
    "bit_and",
    "bit_or",
    "bool_and",
    "bool_or",
    "count",
    "count_if",
    "every",
    "group_concat",
    "listagg",
    "max",
    "median",
    "min",
    "mode",
    "percentile_cont",
    "percentile_disc",
    "stddev",
    "stddev_pop",
    "stddev_samp",
    "string_agg",
    "sum",
    "var_pop",
    "var_samp",
    "variance",
}


def has_aggregate(segments: list[BaseSegment]) -> bool:
    """Whether any of the segments calls an aggregate function"""
    return any(
        name.raw.lower() in AGGREGATES
        for segment in segments
        for name in segment.recursive_crawl("function_name_identifier")
    )


def normalized(segment: BaseSegment) -> str:
    """Normalize the segment's content"""
    return "".join(raw.raw.lower() for raw in segment.raw_segments if raw.is_code)


def code_children(segment: BaseSegment) -> list[BaseSegment]:
    """The segment's direct children that are code"""
    return [child for child in segment.segments if child.is_code]
