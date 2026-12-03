from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.board_credit_card import BoardCreditCard


T = TypeVar("T", bound="BoardCredit")


@_attrs_define
class BoardCredit:
    """
    Attributes:
        available (Decimal): What the cards can still spend: each card's limit plus its balance, at least 0.
        debt (Decimal): The cards' credit used: each card's balance below zero.
        is_partial (bool): `is_partial` says an account net worth counts had no rate and is left out of a figure it
            would change.
        lent (Decimal): What is owed to the person on loans they lent out.
        limit (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        other_debt (Decimal): Owed outside the cards on accounts that are debts by nature: a borrowed loan, a mortgage, a
            credit card or line without a limit.
        overdrawn (Decimal): An everyday account below zero: owed, but not a loan.
        cards (list[BoardCreditCard] | None | Unset): The credit cards and lines with a limit above zero that net worth
            counts, the most used first.
        used_percent (None | Decimal | Unset): The debt over the limit, a whole percent rounded once (past 100 over the
            limit); null without a card.
    """

    available: Decimal
    debt: Decimal
    is_partial: bool
    lent: Decimal
    limit: Decimal
    other_debt: Decimal
    overdrawn: Decimal
    cards: list[BoardCreditCard] | None | Unset = UNSET
    used_percent: None | Decimal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.board_credit_card import BoardCreditCard  # noqa: PLC0415

        available = decimal_out(self.available)

        debt = decimal_out(self.debt)

        is_partial = self.is_partial

        lent = decimal_out(self.lent)

        limit = decimal_out(self.limit)

        other_debt = decimal_out(self.other_debt)

        overdrawn = decimal_out(self.overdrawn)

        cards: list[dict[str, Any]] | None | Unset
        if isinstance(self.cards, Unset):
            cards = UNSET
        elif isinstance(self.cards, list):
            cards = []
            for cards_type_0_item_data in self.cards:
                cards_type_0_item = cards_type_0_item_data.to_dict()
                cards.append(cards_type_0_item)

        else:
            cards = self.cards

        used_percent: None | Decimal | Unset
        if isinstance(self.used_percent, Unset):
            used_percent = UNSET
        else:
            used_percent = decimal_out(self.used_percent)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
                "debt": debt,
                "is_partial": is_partial,
                "lent": lent,
                "limit": limit,
                "other_debt": other_debt,
                "overdrawn": overdrawn,
            }
        )
        if cards is not UNSET:
            field_dict["cards"] = cards
        if used_percent is not UNSET:
            field_dict["used_percent"] = used_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.board_credit_card import BoardCreditCard  # noqa: PLC0415

        d = dict(src_dict)
        available = decimal_in(d.pop("available"))

        debt = decimal_in(d.pop("debt"))

        is_partial = d.pop("is_partial")

        lent = decimal_in(d.pop("lent"))

        limit = decimal_in(d.pop("limit"))

        other_debt = decimal_in(d.pop("other_debt"))

        overdrawn = decimal_in(d.pop("overdrawn"))

        def _parse_cards(data: object) -> list[BoardCreditCard] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cards_type_0 = []
                _cards_type_0 = data
                for cards_type_0_item_data in _cards_type_0:
                    cards_type_0_item = BoardCreditCard.from_dict(cards_type_0_item_data)

                    cards_type_0.append(cards_type_0_item)

                return cards_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BoardCreditCard] | None | Unset, data)

        cards = _parse_cards(d.pop("cards", UNSET))

        def _parse_used_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        used_percent = decimal_in(_parse_used_percent(d.pop("used_percent", UNSET)))

        board_credit = cls(
            available=available,
            debt=debt,
            is_partial=is_partial,
            lent=lent,
            limit=limit,
            other_debt=other_debt,
            overdrawn=overdrawn,
            cards=cards,
            used_percent=used_percent,
        )

        board_credit.additional_properties = d
        return board_credit

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
