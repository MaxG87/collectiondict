import typing as t
from collections import Counter
from collections.abc import ItemsView, Iterator, Mapping

_KeyT = t.TypeVar("_KeyT", bound=t.Hashable)
_ValueT = t.TypeVar("_ValueT")


class MyCounter(Counter[_ValueT]):
    pass


class MyFrozenset(frozenset[_ValueT]):
    pass


class MyList(list[_ValueT]):
    pass


class MySet(set[_ValueT]):
    pass


class MyTuple(tuple[_ValueT, ...]):
    pass


class ItemsSpyMapping(Mapping[_KeyT, _ValueT]):
    """Mapping that counts how often `items()` is called."""

    def __init__(self, data: dict[_KeyT, _ValueT]) -> None:
        self._data = data
        self.items_calls = 0

    def __getitem__(self, key: _KeyT) -> _ValueT:
        return self._data[key]

    def __iter__(self) -> Iterator[_KeyT]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def items(self) -> ItemsView[_KeyT, _ValueT]:
        self.items_calls += 1
        return super().items()


class KeyErrorItemsMapping(ItemsSpyMapping[_KeyT, _ValueT]):
    def items(self) -> ItemsView[_KeyT, _ValueT]:
        raise KeyError("items failed")
