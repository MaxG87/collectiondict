import typing as t
from collections import Counter, OrderedDict, deque

from hypothesis import strategies as st

from tests import custom_classes as cc

_KeyT = t.TypeVar("_KeyT", bound=t.Hashable)
_ValueT = t.TypeVar("_ValueT")


def valid_streams() -> st.SearchStrategy[list[tuple[_KeyT, _ValueT]]]:
    return st.lists(st.tuples(st.integers(), st.integers()))


def valid_collections() -> st.SearchStrategy[type[t.Any]]:
    return st.sampled_from(
        [
            list,
            set,
            frozenset,
            tuple,
            Counter,
            cc.MyCounter,
            cc.MyFrozenset,
            cc.MyList,
            cc.MySet,
            cc.MyTuple,
        ]
    )


def valid_ordered_collections() -> st.SearchStrategy[type[t.Any]]:
    return st.sampled_from([list, tuple, cc.MyList, cc.MyTuple])


def valid_hashing_collections() -> st.SearchStrategy[type[t.Any]]:
    return st.sampled_from(
        [set, frozenset, cc.MyFrozenset, cc.MySet, cc.MyCounter, Counter]
    )


def generic_aliases() -> st.SearchStrategy[type[t.Any]]:
    return st.sampled_from(
        [
            list[int],
            set[int],
            frozenset[int],
            tuple[int, ...],
            Counter[int],
            cc.MyCounter[int],
            cc.MyFrozenset[int],
            cc.MyList[int],
            cc.MySet[int],
            cc.MyTuple[int],
        ]
    )


def invalid_collections() -> st.SearchStrategy[t.Any]:
    return st.sampled_from(
        [
            dict,
            deque,
            OrderedDict,
            str,
            dict[int, int],
            deque[int],
            int | str,
            t.Literal["set"],
        ]
    )


def non_class_collections() -> st.SearchStrategy[object]:
    return st.sampled_from([None, 42, "set", set(), [], (), Counter()])
