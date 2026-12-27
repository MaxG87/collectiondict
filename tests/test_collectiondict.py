import typing as t
from collections import Counter, deque
from dataclasses import dataclass, field
from itertools import groupby

import pytest
from hypothesis import given
from hypothesis import strategies as st

from collectiondict import collectiondict
from tests import custom_classes as cc
from tests import hypothesis_utils as hu

_KeyT = t.TypeVar("_KeyT", bound=t.Hashable)
_ValueT = t.TypeVar("_ValueT")


@dataclass()
class BadHash:
    message: str
    value: int = 0
    failed: bool = field(init=False, default=False, repr=False)

    def __hash__(self) -> int:
        if not self.failed:
            self.failed = True
            raise KeyError(self.message)
        return self.value


class KeyErrorList(list[int]):
    def append(self, item: int) -> None:
        raise KeyError("append failed")


class KeyErrorSet(set[int]):
    def add(self, element: int) -> None:
        raise KeyError("add failed")


class KeyErrorCounter(Counter[int]):
    def __getitem__(self, key: int) -> int:
        raise KeyError("counter lookup failed")


@pytest.mark.parametrize("clct", [KeyErrorList, KeyErrorSet, KeyErrorCounter])
def test_collection_update_keyerror_propagates(
    clct: type[list[int]] | type[set[int]] | type[Counter[int]],
) -> None:
    with pytest.raises(KeyError, match="failed"):
        collectiondict(clct, [("key", 1), ("key", 2)])


def test_frozenset_value_hash_keyerror_propagates() -> None:
    message = "hash failed"
    with pytest.raises(KeyError, match=message):
        collectiondict(frozenset, [("key", 1), ("key", BadHash(message))])


@pytest.mark.parametrize("clct", [list, set, Counter, tuple, frozenset])
def test_key_hash_keyerror_propagates(clct: type[t.Any]) -> None:
    message = "key hash failed"
    with pytest.raises(KeyError, match=message):
        collectiondict(clct, [(BadHash(message), 1)])


@given(
    ref_dict=st.dictionaries(st.integers(), st.integers()),
    clct=hu.valid_collections(),
)
def test_dict_to_one_element_collections(
    ref_dict: dict[_KeyT, _ValueT],
    clct: (
        type[Counter[_ValueT]]
        | type[frozenset[_ValueT]]
        | type[list[_ValueT]]
        | type[set[_ValueT]]
        | type[tuple[_ValueT, ...]]
    ),
) -> None:
    expected = [(key, clct([val])) for key, val in ref_dict.items()]
    result = list(collectiondict(clct, ref_dict.items()).items())
    assert result == expected


@given(
    clct_t=hu.valid_ordered_collections(),
    stream=hu.valid_streams(),
)
def test_to_collectiondict_for_lists(
    clct_t: (
        type[cc.MyList[_ValueT]]
        | type[cc.MyTuple[_ValueT]]
        | type[list[_ValueT]]
        | type[tuple[_ValueT, ...]]
    ),
    stream: list[tuple[_KeyT, _ValueT]],
) -> None:
    # This uses a very naive implementation to generate the expected result.
    # The actual implementation will use a slightly more clever implemenation
    # that uses less memory.

    # For some reason, `groupby` reorders elements sometimes. Therefore, the
    # comparision has to be more complicated.

    sorted_pairs = sorted(stream)
    grouped_by_key = groupby(sorted_pairs, lambda tup: tup[0])
    expected = {
        key: [val for _, val in key_and_val] for key, key_and_val in grouped_by_key
    }
    result = collectiondict(clct_t, stream)

    assert result.keys() == expected.keys()
    assert all(isinstance(clct, clct_t) for clct in result.values())
    for key in result:
        result_values = sorted(result[key])  # type: ignore[type-var]
        expected_values = sorted(expected[key])  # type: ignore[type-var]
        assert result_values == expected_values


@given(
    clct_t=hu.valid_hashing_collections(),
    stream=hu.valid_streams(),
)
def test_to_collectiondict_for_reordering_robust_collections(
    clct_t: (
        type[Counter[_ValueT]]
        | type[cc.MyCounter[_ValueT]]
        | type[cc.MyFrozenset[_ValueT]]
        | type[cc.MySet[_ValueT]]
        | type[frozenset[_ValueT]]
        | type[set[_ValueT]]
    ),
    stream: list[tuple[_KeyT, _ValueT]],
) -> None:
    # This uses a very naive implementation to generate the expected result.
    # The actual implementation will use a slightly more clever implemenation
    # that uses less memory.

    # For some reason, `groupby` reorders elements sometimes. Therefore, the
    # comparision has to be more complicated.

    sorted_pairs = sorted(stream)
    grouped_by_key = groupby(sorted_pairs, lambda tup: tup[0])
    expected = {
        key: clct_t([kv[1] for kv in key_and_val])
        for key, key_and_val in grouped_by_key
    }
    result = collectiondict(clct_t, stream)
    assert all(isinstance(clct, clct_t) for clct in result.values())
    assert result == expected


@given(
    stream=hu.valid_streams(),
    invalid_clct=st.sampled_from([dict, deque, dict[int, int], deque[int]]),
)
def test_breaks_for_invalid_collections(
    stream: list[tuple[_KeyT, _ValueT]], invalid_clct: type[t.Any]
) -> None:
    with pytest.raises(AssertionError):
        collectiondict(invalid_clct, stream)


@given(stream=hu.valid_streams(), clct=hu.generic_aliases())
def test_collectiondict_for_generic_aliases(
    stream: list[tuple[_KeyT, _ValueT]], clct: type[t.Any]
) -> None:
    origin = t.get_origin(clct)
    assert origin is not None
    result = collectiondict(clct, stream)
    assert result == collectiondict(origin, stream)
    assert all(isinstance(values, origin) for values in result.values())


def test_breaks_for_unhashable_values_with_sets() -> None:
    # These should raise type errors. However, `mypy` does not support that in
    # full generality: https://github.com/python/typeshed/issues/3884.
    # This test exists as a marker and playground.
    stream: list[tuple[int, list[int]]] = [(1234, [1234])]
    with pytest.raises(TypeError):
        collectiondict(set, stream)
    with pytest.raises(TypeError):
        collectiondict(frozenset, stream)
    with pytest.raises(TypeError):
        collectiondict(cc.MySet, stream)
    with pytest.raises(TypeError):
        collectiondict(cc.MyFrozenset, stream)
