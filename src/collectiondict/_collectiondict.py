import typing as t
from collections import Counter

_KeyT = t.TypeVar("_KeyT", bound=t.Hashable)
_ValueT = t.TypeVar("_ValueT")
_HashableValueT = t.TypeVar("_HashableValueT", bound=t.Hashable)
_CollectionT = t.TypeVar("_CollectionT")

_SUPPORTED_COLLECTIONS = (Counter, frozenset, list, set, tuple)

# TODO Currently, the type annotations are not perfect. Due to the limited
# nature of Python's type annotations, it is not possible to specify the correct
# return type for the custom classes. Thus, custom classes are supported but the
# return type is not inferred to be the parent class.


@t.overload
def collectiondict(  # pragma: nocover
    clct: type[Counter[_HashableValueT]],
    iterable: t.Iterable[tuple[_KeyT, _HashableValueT]],
) -> dict[_KeyT, Counter[_HashableValueT]]: ...


@t.overload
def collectiondict(  # pragma: nocover
    clct: type[list[_ValueT]], iterable: t.Iterable[tuple[_KeyT, _ValueT]]
) -> dict[_KeyT, list[_ValueT]]: ...


@t.overload
def collectiondict(  # pragma: nocover
    clct: type[set[_HashableValueT]],
    iterable: t.Iterable[tuple[_KeyT, _HashableValueT]],
) -> dict[_KeyT, set[_HashableValueT]]: ...


@t.overload
def collectiondict(  # pragma: nocover
    clct: type[frozenset[_HashableValueT]],
    iterable: t.Iterable[tuple[_KeyT, _HashableValueT]],
) -> dict[_KeyT, frozenset[_HashableValueT]]: ...


@t.overload
def collectiondict(  # pragma: nocover
    clct: type[tuple[_ValueT, ...]], iterable: t.Iterable[tuple[_KeyT, _ValueT]]
) -> dict[_KeyT, tuple[_ValueT, ...]]: ...


def collectiondict(
    clct: (
        type[Counter[_ValueT]]
        | type[list[_ValueT]]
        | type[set[_ValueT]]
        | type[frozenset[_ValueT]]
        | type[tuple[_ValueT, ...]]
    ),
    iterable: t.Iterable[tuple[_KeyT, _ValueT]],
) -> (
    dict[_KeyT, Counter[_ValueT]]
    | dict[_KeyT, list[_ValueT]]
    | dict[_KeyT, set[_ValueT]]
    | dict[_KeyT, frozenset[_ValueT]]
    | dict[_KeyT, tuple[_ValueT, ...]]
):
    """
    Create dictionaries that collect values into collections

    Given any stream of key-value tuples, this function creates a
    multi-dictionary which maps all values to the corresponding key. Thus,
    `collectiondict(clct, stream)` is similar to `dict(stream)` but does not
    discard values.

    Examples:
    ---------
    Simple usage using `set`:
    >>> collectiondict(set, [("a", 1), ("b", 2), ("a", 3)])
    {'a': {1, 3}, 'b': {2}}

    Pass `frozenset[int]` to collect integer values in frozen sets.
    >>> collectiondict(frozenset[int], [("a", 1), ("b", 2), ("a", 3)])
    {'a': frozenset({1, 3}), 'b': frozenset({2})}

    Scenario that might exceed memory:
    >>> N=1000  # could be humongous, e.g. 10**20
    >>> collectiondict(set, ((str(n%2), n%3) for n in range(N)))
    {'0': {0, 1, 2}, '1': {0, 1, 2}}
    """

    clct = _resolve_collection_type(clct)
    if issubclass(clct, Counter):
        return _collectiondict_for_counter(clct, iterable)
    elif issubclass(clct, list):
        return _collectiondict_for_lists(clct, iterable)
    elif issubclass(clct, set):
        return _collectiondict_for_sets(clct, iterable)
    elif issubclass(clct, frozenset):
        return _collectiondict_for_frozensets(clct, iterable)
    elif issubclass(clct, tuple):
        return _collectiondict_for_tuple(clct, iterable)
    else:  # pragma: nocover
        # Unreachable: _resolve_collection_type rejects unsupported collections.
        # Kept so that type checkers verify the dispatch is exhaustive.
        t.assert_never(clct)


def _resolve_collection_type(clct: type[_CollectionT]) -> type[_CollectionT]:
    # issubclass needs the class behind a generic alias such as list[int].
    origin: type[_CollectionT] | None = t.get_origin(clct)
    resolved = clct if origin is None else origin
    if not _is_supported_collection(resolved):
        raise TypeError(_unsupported_collection_message(clct))
    return resolved


def _is_supported_collection(clct: object) -> bool:
    return isinstance(clct, type) and issubclass(clct, _SUPPORTED_COLLECTIONS)


def _unsupported_collection_message(clct: object) -> str:
    received = _safe_repr(clct)
    if not isinstance(clct, type) and t.get_origin(clct) is None:
        received += f" (an instance of {type(clct).__name__}, not a class)"
    return (
        "clct must be Counter, frozenset, list, set or tuple, a subclass of one of"
        f" these, or a parameterised form such as list[int], but got {received}"
    )


def _safe_repr(obj: object) -> str:
    # Only used while building the error message, so that a broken __repr__
    # or an int too large to print cannot hide the actual TypeError.
    try:
        return repr(obj)
    except Exception:
        return f"<unprintable {type(obj).__name__} object>"


def _collectiondict_for_counter(
    clct: type[Counter[_HashableValueT]],
    iterable: t.Iterable[tuple[_KeyT, _HashableValueT]],
) -> dict[_KeyT, Counter[_HashableValueT]]:
    ret: dict[_KeyT, Counter[_HashableValueT]] = {}
    for key, val in iterable:
        values = ret.get(key)
        if values is None:
            ret[key] = clct([val])
        else:
            values[val] += 1
    return ret


def _collectiondict_for_lists(
    clct: type[list[_ValueT]],
    iterable: t.Iterable[tuple[_KeyT, _ValueT]],
) -> dict[_KeyT, list[_ValueT]]:
    ret: dict[_KeyT, list[_ValueT]] = {}
    for key, val in iterable:
        values = ret.get(key)
        if values is None:
            ret[key] = clct([val])
        else:
            values.append(val)
    return ret


def _collectiondict_for_sets(
    clct: type[set[_HashableValueT]],
    iterable: t.Iterable[tuple[_KeyT, _HashableValueT]],
) -> dict[_KeyT, set[_HashableValueT]]:
    ret: dict[_KeyT, set[_HashableValueT]] = {}
    for key, val in iterable:
        values = ret.get(key)
        if values is None:
            ret[key] = clct([val])
        else:
            values.add(val)
    return ret


def _collectiondict_for_frozensets(
    clct: type[frozenset[_HashableValueT]],
    iterable: t.Iterable[tuple[_KeyT, _HashableValueT]],
) -> dict[_KeyT, frozenset[_HashableValueT]]:
    ret: dict[_KeyT, set[_HashableValueT]] = {}
    for key, val in iterable:
        values = ret.get(key)
        if values is None:
            ret[key] = {val}
        else:
            values.add(val)
    return {key: clct(values) for key, values in ret.items()}


def _collectiondict_for_tuple(
    clct: type[tuple[_ValueT, ...]],
    iterable: t.Iterable[tuple[_KeyT, _ValueT]],
) -> dict[_KeyT, tuple[_ValueT, ...]]:
    ret: dict[_KeyT, list[_ValueT]] = {}
    for key, val in iterable:
        values = ret.get(key)
        if values is None:
            ret[key] = [val]
        else:
            values.append(val)
    return {key: clct(values) for key, values in ret.items()}
