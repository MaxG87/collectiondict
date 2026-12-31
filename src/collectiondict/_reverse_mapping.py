import typing as t
from collections import Counter

from ._collectiondict import collectiondict

_KeyT = t.TypeVar("_KeyT", bound=t.Hashable)
_HashableValueT = t.TypeVar("_HashableValueT", bound=t.Hashable)


# TODO Currently, the type annotations are not perfect. Due to the limited
# nature of Python's type annotations, it is not possible to specify the correct
# return type for the custom classes. Thus, custom classes are supported but the
# return type is not inferred to be the parent class.


@t.overload
def reverse_mapping(  # pragma: nocover
    clct: type[Counter[_KeyT]],
    mapping: t.Mapping[_KeyT, _HashableValueT],
) -> dict[_HashableValueT, Counter[_KeyT]]: ...


@t.overload
def reverse_mapping(  # pragma: nocover
    clct: type[frozenset[_KeyT]], mapping: t.Mapping[_KeyT, _HashableValueT]
) -> dict[_HashableValueT, frozenset[_KeyT]]: ...


@t.overload
def reverse_mapping(  # pragma: nocover
    clct: type[list[_KeyT]], mapping: t.Mapping[_KeyT, _HashableValueT]
) -> dict[_HashableValueT, list[_KeyT]]: ...


@t.overload
def reverse_mapping(  # pragma: nocover
    clct: type[tuple[_KeyT, ...]], mapping: t.Mapping[_KeyT, _HashableValueT]
) -> dict[_HashableValueT, tuple[_KeyT, ...]]: ...


@t.overload
def reverse_mapping(  # pragma: nocover
    clct: type[set[_KeyT]], mapping: t.Mapping[_KeyT, _HashableValueT]
) -> dict[_HashableValueT, set[_KeyT]]: ...


def reverse_mapping(
    clct: (
        type[Counter[_KeyT]]
        | type[frozenset[_KeyT]]
        | type[list[_KeyT]]
        | type[set[_KeyT]]
        | type[tuple[_KeyT, ...]]
    ),
    mapping: t.Mapping[_KeyT, _HashableValueT],
) -> (
    dict[_HashableValueT, Counter[_KeyT]]
    | dict[_HashableValueT, frozenset[_KeyT]]
    | dict[_HashableValueT, list[_KeyT]]
    | dict[_HashableValueT, set[_KeyT]]
    | dict[_HashableValueT, tuple[_KeyT, ...]]
):
    """
    Reverse mapping to map from values to keys

    Given a mapping, e.g. a dictionary, from keys to values, this function
    reverses the mapping so it maps from values to keys. The keys are collected
    in a collection specified by `clct`.

    Examples:
    ---------
    Simple usage using `set`:
    >>> reverse_mapping(set, {1: "foobar", 2: "blablubb", 3: "foobar"})
    {'foobar': {1, 3}, 'blablubb': {2}}

    Pass `frozenset[int]` to collect integer keys in frozen sets.
    >>> reverse_mapping(frozenset[int], {1: "foobar", 2: "blablubb", 3: "foobar"})
    {'foobar': frozenset({1, 3}), 'blablubb': frozenset({2})}
    """

    return collectiondict(clct, _swapped_items(mapping))


def _swapped_items(
    mapping: t.Mapping[_KeyT, _HashableValueT],
) -> t.Iterator[tuple[_HashableValueT, _KeyT]]:
    """
    Return (value, key) pairs for each (key, value) pair in mapping

    Apart from giving the concept a name, this function is necessary to avoid calling
    `mapping.items()` before `collectiondict` has validated `clct`.
    """
    for key, value in mapping.items():
        yield value, key
