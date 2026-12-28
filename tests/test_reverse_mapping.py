import re
import typing as t
from collections import Counter
from itertools import groupby

import pytest
from hypothesis import given
from hypothesis import strategies as st

from collectiondict import reverse_mapping
from tests import custom_classes as cc
from tests import hypothesis_utils as hu


def valid_mappings() -> st.SearchStrategy[dict[int, int]]:
    # We take the modulo 13 to provoke reuse of values. This will force the
    # implementation to create collections with multiple keys correctly.
    return st.dictionaries(st.integers(), st.integers().map(lambda n: n % 13))


@given(mapping=valid_mappings(), clct=hu.valid_ordered_collections())
def test_reverse_mapping_for_ordered_collections(
    mapping: dict[int, int],
    clct: (
        type[cc.MyList[int]]
        | type[cc.MyTuple[int]]
        | type[list[int]]
        | type[tuple[int, ...]]
    ),
) -> None:
    result = reverse_mapping(clct, mapping)
    grouped = groupby(sorted(mapping.items(), key=lambda x: x[1]), key=lambda x: x[1])
    expected = {}
    for key, values in grouped:
        expected[key] = clct(key for key, _ in values)
    assert result == expected


@given(mapping=valid_mappings(), clct=hu.valid_hashing_collections())
def test_reverse_mapping_for_reordering_robust_collections(
    mapping: dict[int, int],
    clct: (
        type[Counter[int]]
        | type[cc.MyCounter[int]]
        | type[cc.MyFrozenset[int]]
        | type[cc.MySet[int]]
        | type[frozenset[int]]
        | type[set[int]]
    ),
) -> None:
    result = reverse_mapping(clct, mapping)
    grouped = groupby(sorted(mapping.items(), key=lambda x: x[1]), key=lambda x: x[1])
    expected = {}
    for key, values in grouped:
        expected[key] = clct(key for key, _ in values)
    assert result == expected


@given(
    mapping=valid_mappings(),
    invalid_clct=hu.invalid_collections() | hu.non_class_collections(),
)
def test_breaks_for_invalid_collections(
    mapping: dict[int, int], invalid_clct: t.Any
) -> None:
    with pytest.raises(TypeError, match=re.escape(repr(invalid_clct))):
        reverse_mapping(invalid_clct, mapping)


@given(invalid_clct=hu.invalid_collections() | hu.non_class_collections())
def test_invalid_collection_is_rejected_before_reading_mapping(
    invalid_clct: t.Any,
) -> None:
    mapping: cc.ItemsSpyMapping[int, int] = cc.ItemsSpyMapping({1: 2})
    with pytest.raises(TypeError, match=re.escape(repr(invalid_clct))):
        reverse_mapping(invalid_clct, mapping)
    assert mapping.items_calls == 0


def test_invalid_collection_is_reported_before_invalid_mapping() -> None:
    with pytest.raises(TypeError, match=re.escape("but got <class 'dict'>")):
        reverse_mapping(dict, [1, 2])  # type: ignore[call-overload]


@pytest.mark.parametrize("clct", [list, set, Counter, tuple, frozenset])
def test_items_keyerror_propagates(clct: type[t.Any]) -> None:
    mapping: cc.KeyErrorItemsMapping[int, int] = cc.KeyErrorItemsMapping({1: 2})
    with pytest.raises(KeyError, match="items failed"):
        reverse_mapping(clct, mapping)


@given(mapping=valid_mappings(), clct=hu.generic_aliases())
def test_reverse_mapping_for_generic_aliases(
    mapping: dict[int, int], clct: type[t.Any]
) -> None:
    origin = t.get_origin(clct)
    assert origin is not None
    assert reverse_mapping(clct, mapping) == reverse_mapping(origin, mapping)


def test_breaks_for_unhashable_values() -> None:
    mapping = {1234: [1234]}
    with pytest.raises(TypeError):
        reverse_mapping(set, mapping)  # type: ignore[arg-type, type-var]
    with pytest.raises(TypeError):
        reverse_mapping(frozenset, mapping)  # type: ignore[arg-type, type-var]
    with pytest.raises(TypeError):
        reverse_mapping(cc.MySet, mapping)  # type: ignore[arg-type, type-var]
    with pytest.raises(TypeError):
        reverse_mapping(cc.MyFrozenset, mapping)  # type: ignore[arg-type, type-var]
