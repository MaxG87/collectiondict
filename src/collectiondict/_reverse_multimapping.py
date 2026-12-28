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
def reverse_multimapping(  # pragma: nocover
    clct: type[Counter[_KeyT]],
    mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]],
) -> dict[_HashableValueT, Counter[_KeyT]]: ...


@t.overload
def reverse_multimapping(  # pragma: nocover
    clct: type[frozenset[_KeyT]],
    mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]],
) -> dict[_HashableValueT, frozenset[_KeyT]]: ...


@t.overload
def reverse_multimapping(  # pragma: nocover
    clct: type[list[_KeyT]], mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]]
) -> dict[_HashableValueT, list[_KeyT]]: ...


@t.overload
def reverse_multimapping(  # pragma: nocover
    clct: type[tuple[_KeyT, ...]],
    mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]],
) -> dict[_HashableValueT, tuple[_KeyT, ...]]: ...


@t.overload
def reverse_multimapping(  # pragma: nocover
    clct: type[set[_KeyT]], mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]]
) -> dict[_HashableValueT, set[_KeyT]]: ...


def reverse_multimapping(
    clct: (
        type[Counter[_KeyT]]
        | type[frozenset[_KeyT]]
        | type[list[_KeyT]]
        | type[set[_KeyT]]
        | type[tuple[_KeyT, ...]]
    ),
    mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]],
) -> (
    dict[_HashableValueT, Counter[_KeyT]]
    | dict[_HashableValueT, frozenset[_KeyT]]
    | dict[_HashableValueT, list[_KeyT]]
    | dict[_HashableValueT, set[_KeyT]]
    | dict[_HashableValueT, tuple[_KeyT, ...]]
):
    """
    Reverse multimapping to map from values to keys

    Given a mapping, e.g. a dictionary, from keys to an iterable of values,
    this function reverses the mapping so it maps from values to keys. The
    keys are collected in a collection specified by `clct`.

    Examples:
    ---------
    Simple usage using `set`:
    >>> reverse_multimapping(set, {1: "abc", 2: "bcd", 3: "a"})
    {'a': {1, 3}, 'b': {1, 2}, 'c': {1, 2}, 'd': {2}}

    Pass `frozenset[int]` to collect integer keys in frozen sets.
    >>> reverse_multimapping(frozenset[int], {1: [13, 37], 2: [13, 42], 3: [42]})
    {13: frozenset({1, 2}), 37: frozenset({1}), 42: frozenset({2, 3})}
    """

    return collectiondict(clct, _swapped_items(mapping))


def _swapped_items(
    mapping: t.Mapping[_KeyT, t.Iterable[_HashableValueT]],
) -> t.Iterator[tuple[_HashableValueT, _KeyT]]:
    # A generator function, unlike a generator expression, does not call
    # `mapping.items()` before `collectiondict` has validated `clct`.
    for key, values in mapping.items():
        for value in values:
            yield value, key
