import re
import typing as t
from collections import Counter
from itertools import groupby

import pytest
from hypothesis import given
from hypothesis import strategies as st

from collectiondict import reverse_multimapping
from tests import custom_classes as cc
from tests import hypothesis_utils as hu


def valid_mappings() -> st.SearchStrategy[dict[int, list[int]]]:
    # We take the modulo 13 to provoke reuse of values. This will force the
    # implementation to create collections with multiple keys correctly.
    return st.dictionaries(st.integers(), st.lists(st.integers().map(lambda x: x % 13)))


@given(mapping=valid_mappings(), clct=hu.valid_ordered_collections())
def test_reverse_multimapping_for_ordered_collections(
    mapping: dict[int, list[int]],
    clct: (
        type[cc.MyList[int]]
        | type[cc.MyTuple[int]]
        | type[list[int]]
        | type[tuple[int, ...]]
    ),
) -> None:
    result = reverse_multimapping(clct, mapping)
    grouped = groupby(
        sorted(
            ((key, val) for key, values in mapping.items() for val in values),
            key=lambda x: x[1],
        ),
        lambda x: x[1],
    )

    expected = {}
    for val, values in grouped:
        expected[val] = Counter(k for k, _ in values)

    assert expected.keys() == result.keys()
    for key, val in expected.items():
        result_ctr = Counter(result[key])
        assert isinstance(result[key], clct)
        assert val == result_ctr


@given(mapping=valid_mappings(), clct=hu.valid_hashing_collections())
def test_reverse_multimapping_for_reordering_robust_collections(
    mapping: dict[int, list[int]],
    clct: (
        type[Counter[int]]
        | type[cc.MyCounter[int]]
        | type[cc.MyFrozenset[int]]
        | type[cc.MySet[int]]
        | type[frozenset[int]]
        | type[set[int]]
    ),
) -> None:
    result = reverse_multimapping(clct, mapping)
    grouped = groupby(
        sorted(
            ((key, val) for key, values in mapping.items() for val in values),
            key=lambda x: x[1],
        ),
        lambda x: x[1],
    )
    expected = {}
    for val, values in grouped:
        expected[val] = clct(k for k, _ in values)
    assert result == expected


@given(
    mapping=valid_mappings(),
    invalid_clct=hu.invalid_collections() | hu.non_class_collections(),
)
def test_breaks_for_invalid_collections(
    mapping: dict[int, list[int]], invalid_clct: t.Any
) -> None:
    with pytest.raises(TypeError, match=re.escape(repr(invalid_clct))):
        reverse_multimapping(invalid_clct, mapping)


@given(invalid_clct=hu.invalid_collections() | hu.non_class_collections())
def test_invalid_collection_is_rejected_before_reading_mapping(
    invalid_clct: t.Any,
) -> None:
    mapping: cc.ItemsSpyMapping[int, list[int]] = cc.ItemsSpyMapping({1: [2]})
    with pytest.raises(TypeError, match=re.escape(repr(invalid_clct))):
        reverse_multimapping(invalid_clct, mapping)
    assert mapping.items_calls == 0


def test_invalid_collection_is_reported_before_invalid_mapping() -> None:
    with pytest.raises(TypeError, match=re.escape("but got <class 'dict'>")):
        reverse_multimapping(dict, [1, 2])  # type: ignore[call-overload]


@pytest.mark.parametrize("clct", [list, set, Counter, tuple, frozenset])
def test_items_keyerror_propagates(clct: type[t.Any]) -> None:
    mapping: cc.KeyErrorItemsMapping[int, list[int]] = cc.KeyErrorItemsMapping({1: [2]})
    with pytest.raises(KeyError, match="items failed"):
        reverse_multimapping(clct, mapping)


@given(mapping=valid_mappings(), clct=hu.generic_aliases())
def test_reverse_multimapping_for_generic_aliases(
    mapping: dict[int, list[int]], clct: type[t.Any]
) -> None:
    origin = t.get_origin(clct)
    assert origin is not None
    assert reverse_multimapping(clct, mapping) == reverse_multimapping(origin, mapping)


def test_breaks_for_unhashable_values() -> None:
    mapping = {1234: [[1234]]}
    with pytest.raises(TypeError):
        reverse_multimapping(set, mapping)  # type: ignore[arg-type, type-var]
    with pytest.raises(TypeError):
        reverse_multimapping(frozenset, mapping)  # type: ignore[arg-type, type-var]
    with pytest.raises(TypeError):
        reverse_multimapping(cc.MySet, mapping)  # type: ignore[arg-type, type-var]
    with pytest.raises(TypeError):
        reverse_multimapping(cc.MyFrozenset, mapping)  # type: ignore[arg-type, type-var]


def test_roundtrip_loses_empty_iterables() -> None:
    start = {1: set(), 2: {13}}

    reversed_ = reverse_multimapping(set, start)
    roundtripped = reverse_multimapping(set, reversed_)

    assert roundtripped == {2: {13}}


@given(
    clct_t=hu.valid_hashing_collections().filter(
        lambda clct_t: not issubclass(clct_t, Counter)
    ),
    mapping=valid_mappings(),
)
def test_roundtrip_with_reordering_robust_collections(
    clct_t: (
        type[cc.MyFrozenset[t.Any]]
        | type[cc.MySet[t.Any]]
        | type[frozenset[t.Any]]
        | type[set[t.Any]]
    ),
    mapping: dict[int, list[int]],
) -> None:
    start = reverse_multimapping(clct_t, mapping)
    reversed_ = reverse_multimapping(clct_t, start)
    roundtriped = reverse_multimapping(clct_t, reversed_)
    assert start == roundtriped
