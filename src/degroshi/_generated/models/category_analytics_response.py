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
    from ..models.analytics_currency_info import AnalyticsCurrencyInfo
    from ..models.category_analytics_item import CategoryAnalyticsItem
    from ..models.category_side import CategorySide
    from ..models.date_range import DateRange
    from ..models.uncategorized_activity import UncategorizedActivity


T = TypeVar("T", bound="CategoryAnalyticsResponse")


@_attrs_define
class CategoryAnalyticsResponse:
    """
    Attributes:
        categories_count (int):
        categories_expenses (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        categories_income (Decimal): `categories_income` and `categories_expenses` are the categories' part of the totals
            (the totals less uncategorized): what the sunburst's share of all is a share of.
        currency_info (AnalyticsCurrencyInfo):
        expense_side (CategorySide):
        income_side (CategorySide):
        net (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        period (DateRange):
        total_expenses (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        total_income (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        transactions_analyzed (int):
        uncategorized (UncategorizedActivity):
        categories (list[CategoryAnalyticsItem] | None | Unset):
        missing_rates (list[str] | None | Unset): `missing_rates` lists currencies whose amounts could not be converted
            into the response currency (no exchange rate available). Those amounts are excluded from the totals above;
            empty/omitted when everything converted.
        others_expenses (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600"); never a JSON
            number.
        others_income (None | Decimal | Unset): others_income and others_expenses, with top=N, are the top-level categories
            past the N largest by income and by spending (a breakdown's rest after its N slices), and
            others_percentage_of_categories_income / _expenses their share of categories_income / categories_expenses.
            Absent without top.
        others_percentage_of_categories_expenses (float | None | Unset):
        others_percentage_of_categories_income (float | None | Unset):
        pending_valuation (int | None | Unset): `pending_valuation` counts the business-space transactions of the period
            that have no UAH value yet (the NBU rate of their legal date is not published, or the valuation has not run):
            they are left out of the totals above until valued. Omitted when 0 and in personal spaces.
        rest_expenses (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600"); never a JSON
            number.
        rest_income (None | Decimal | Unset): rest_income and rest_expenses, with top=N, are everything past the N largest
            rows by income and by spending, where the spending without a category competes as one row (the month as a
            waterfall: its N steps, then the rest), and rest_percentage_of_income / _expenses their share of total_income /
            total_expenses. Absent without top.
        rest_percentage_of_expenses (float | None | Unset):
        rest_percentage_of_income (float | None | Unset):
    """

    categories_count: int
    categories_expenses: Decimal
    categories_income: Decimal
    currency_info: AnalyticsCurrencyInfo
    expense_side: CategorySide
    income_side: CategorySide
    net: Decimal
    period: DateRange
    total_expenses: Decimal
    total_income: Decimal
    transactions_analyzed: int
    uncategorized: UncategorizedActivity
    categories: list[CategoryAnalyticsItem] | None | Unset = UNSET
    missing_rates: list[str] | None | Unset = UNSET
    others_expenses: None | Decimal | Unset = UNSET
    others_income: None | Decimal | Unset = UNSET
    others_percentage_of_categories_expenses: float | None | Unset = UNSET
    others_percentage_of_categories_income: float | None | Unset = UNSET
    pending_valuation: int | None | Unset = UNSET
    rest_expenses: None | Decimal | Unset = UNSET
    rest_income: None | Decimal | Unset = UNSET
    rest_percentage_of_expenses: float | None | Unset = UNSET
    rest_percentage_of_income: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analytics_currency_info import AnalyticsCurrencyInfo  # noqa: PLC0415
        from ..models.category_analytics_item import CategoryAnalyticsItem  # noqa: PLC0415
        from ..models.category_side import CategorySide  # noqa: PLC0415
        from ..models.date_range import DateRange  # noqa: PLC0415
        from ..models.uncategorized_activity import UncategorizedActivity  # noqa: PLC0415

        categories_count = self.categories_count

        categories_expenses = decimal_out(self.categories_expenses)

        categories_income = decimal_out(self.categories_income)

        currency_info = self.currency_info.to_dict()

        expense_side = self.expense_side.to_dict()

        income_side = self.income_side.to_dict()

        net = decimal_out(self.net)

        period = self.period.to_dict()

        total_expenses = decimal_out(self.total_expenses)

        total_income = decimal_out(self.total_income)

        transactions_analyzed = self.transactions_analyzed

        uncategorized = self.uncategorized.to_dict()

        categories: list[dict[str, Any]] | None | Unset
        if isinstance(self.categories, Unset):
            categories = UNSET
        elif isinstance(self.categories, list):
            categories = []
            for categories_type_0_item_data in self.categories:
                categories_type_0_item = categories_type_0_item_data.to_dict()
                categories.append(categories_type_0_item)

        else:
            categories = self.categories

        missing_rates: list[str] | None | Unset
        if isinstance(self.missing_rates, Unset):
            missing_rates = UNSET
        elif isinstance(self.missing_rates, list):
            missing_rates = self.missing_rates

        else:
            missing_rates = self.missing_rates

        others_expenses: None | Decimal | Unset
        if isinstance(self.others_expenses, Unset):
            others_expenses = UNSET
        else:
            others_expenses = decimal_out(self.others_expenses)

        others_income: None | Decimal | Unset
        if isinstance(self.others_income, Unset):
            others_income = UNSET
        else:
            others_income = decimal_out(self.others_income)

        others_percentage_of_categories_expenses: float | None | Unset
        if isinstance(self.others_percentage_of_categories_expenses, Unset):
            others_percentage_of_categories_expenses = UNSET
        else:
            others_percentage_of_categories_expenses = self.others_percentage_of_categories_expenses

        others_percentage_of_categories_income: float | None | Unset
        if isinstance(self.others_percentage_of_categories_income, Unset):
            others_percentage_of_categories_income = UNSET
        else:
            others_percentage_of_categories_income = self.others_percentage_of_categories_income

        pending_valuation: int | None | Unset
        if isinstance(self.pending_valuation, Unset):
            pending_valuation = UNSET
        else:
            pending_valuation = self.pending_valuation

        rest_expenses: None | Decimal | Unset
        if isinstance(self.rest_expenses, Unset):
            rest_expenses = UNSET
        else:
            rest_expenses = decimal_out(self.rest_expenses)

        rest_income: None | Decimal | Unset
        if isinstance(self.rest_income, Unset):
            rest_income = UNSET
        else:
            rest_income = decimal_out(self.rest_income)

        rest_percentage_of_expenses: float | None | Unset
        if isinstance(self.rest_percentage_of_expenses, Unset):
            rest_percentage_of_expenses = UNSET
        else:
            rest_percentage_of_expenses = self.rest_percentage_of_expenses

        rest_percentage_of_income: float | None | Unset
        if isinstance(self.rest_percentage_of_income, Unset):
            rest_percentage_of_income = UNSET
        else:
            rest_percentage_of_income = self.rest_percentage_of_income

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "categories_count": categories_count,
                "categories_expenses": categories_expenses,
                "categories_income": categories_income,
                "currencyInfo": currency_info,
                "expense_side": expense_side,
                "income_side": income_side,
                "net": net,
                "period": period,
                "total_expenses": total_expenses,
                "total_income": total_income,
                "transactions_analyzed": transactions_analyzed,
                "uncategorized": uncategorized,
            }
        )
        if categories is not UNSET:
            field_dict["categories"] = categories
        if missing_rates is not UNSET:
            field_dict["missing_rates"] = missing_rates
        if others_expenses is not UNSET:
            field_dict["others_expenses"] = others_expenses
        if others_income is not UNSET:
            field_dict["others_income"] = others_income
        if others_percentage_of_categories_expenses is not UNSET:
            field_dict["others_percentage_of_categories_expenses"] = others_percentage_of_categories_expenses
        if others_percentage_of_categories_income is not UNSET:
            field_dict["others_percentage_of_categories_income"] = others_percentage_of_categories_income
        if pending_valuation is not UNSET:
            field_dict["pending_valuation"] = pending_valuation
        if rest_expenses is not UNSET:
            field_dict["rest_expenses"] = rest_expenses
        if rest_income is not UNSET:
            field_dict["rest_income"] = rest_income
        if rest_percentage_of_expenses is not UNSET:
            field_dict["rest_percentage_of_expenses"] = rest_percentage_of_expenses
        if rest_percentage_of_income is not UNSET:
            field_dict["rest_percentage_of_income"] = rest_percentage_of_income

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analytics_currency_info import AnalyticsCurrencyInfo  # noqa: PLC0415
        from ..models.category_analytics_item import CategoryAnalyticsItem  # noqa: PLC0415
        from ..models.category_side import CategorySide  # noqa: PLC0415
        from ..models.date_range import DateRange  # noqa: PLC0415
        from ..models.uncategorized_activity import UncategorizedActivity  # noqa: PLC0415

        d = dict(src_dict)
        categories_count = d.pop("categories_count")

        categories_expenses = decimal_in(d.pop("categories_expenses"))

        categories_income = decimal_in(d.pop("categories_income"))

        currency_info = AnalyticsCurrencyInfo.from_dict(d.pop("currencyInfo"))

        expense_side = CategorySide.from_dict(d.pop("expense_side"))

        income_side = CategorySide.from_dict(d.pop("income_side"))

        net = decimal_in(d.pop("net"))

        period = DateRange.from_dict(d.pop("period"))

        total_expenses = decimal_in(d.pop("total_expenses"))

        total_income = decimal_in(d.pop("total_income"))

        transactions_analyzed = d.pop("transactions_analyzed")

        uncategorized = UncategorizedActivity.from_dict(d.pop("uncategorized"))

        def _parse_categories(data: object) -> list[CategoryAnalyticsItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = []
                _categories_type_0 = data
                for categories_type_0_item_data in _categories_type_0:
                    categories_type_0_item = CategoryAnalyticsItem.from_dict(categories_type_0_item_data)

                    categories_type_0.append(categories_type_0_item)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CategoryAnalyticsItem] | None | Unset, data)

        categories = _parse_categories(d.pop("categories", UNSET))

        def _parse_missing_rates(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                missing_rates_type_0 = cast(list[str], data)

                return missing_rates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        missing_rates = _parse_missing_rates(d.pop("missing_rates", UNSET))

        def _parse_others_expenses(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        others_expenses = decimal_in(_parse_others_expenses(d.pop("others_expenses", UNSET)))

        def _parse_others_income(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        others_income = decimal_in(_parse_others_income(d.pop("others_income", UNSET)))

        def _parse_others_percentage_of_categories_expenses(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        others_percentage_of_categories_expenses = _parse_others_percentage_of_categories_expenses(
            d.pop("others_percentage_of_categories_expenses", UNSET)
        )

        def _parse_others_percentage_of_categories_income(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        others_percentage_of_categories_income = _parse_others_percentage_of_categories_income(
            d.pop("others_percentage_of_categories_income", UNSET)
        )

        def _parse_pending_valuation(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pending_valuation = _parse_pending_valuation(d.pop("pending_valuation", UNSET))

        def _parse_rest_expenses(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rest_expenses = decimal_in(_parse_rest_expenses(d.pop("rest_expenses", UNSET)))

        def _parse_rest_income(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rest_income = decimal_in(_parse_rest_income(d.pop("rest_income", UNSET)))

        def _parse_rest_percentage_of_expenses(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rest_percentage_of_expenses = _parse_rest_percentage_of_expenses(d.pop("rest_percentage_of_expenses", UNSET))

        def _parse_rest_percentage_of_income(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rest_percentage_of_income = _parse_rest_percentage_of_income(d.pop("rest_percentage_of_income", UNSET))

        category_analytics_response = cls(
            categories_count=categories_count,
            categories_expenses=categories_expenses,
            categories_income=categories_income,
            currency_info=currency_info,
            expense_side=expense_side,
            income_side=income_side,
            net=net,
            period=period,
            total_expenses=total_expenses,
            total_income=total_income,
            transactions_analyzed=transactions_analyzed,
            uncategorized=uncategorized,
            categories=categories,
            missing_rates=missing_rates,
            others_expenses=others_expenses,
            others_income=others_income,
            others_percentage_of_categories_expenses=others_percentage_of_categories_expenses,
            others_percentage_of_categories_income=others_percentage_of_categories_income,
            pending_valuation=pending_valuation,
            rest_expenses=rest_expenses,
            rest_income=rest_income,
            rest_percentage_of_expenses=rest_percentage_of_expenses,
            rest_percentage_of_income=rest_percentage_of_income,
        )

        category_analytics_response.additional_properties = d
        return category_analytics_response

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
