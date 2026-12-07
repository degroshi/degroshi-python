from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.budget_period import BudgetPeriod
from ..models.budget_period import check_budget_period
from ..models.budget_response_health_type_0 import BudgetResponseHealthType0
from ..models.budget_response_health_type_0 import check_budget_response_health_type_0
from ..models.budget_response_phase_type_0 import BudgetResponsePhaseType0
from ..models.budget_response_phase_type_0 import check_budget_response_phase_type_0
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
    from ..models.budget_allocation_response import BudgetAllocationResponse
    from ..models.budget_display import BudgetDisplay


T = TypeVar("T", bound="BudgetResponse")


@_attrs_define
class BudgetResponse:
    """
    Attributes:
        allocations (list[BudgetAllocationResponse]):
        created_at (datetime.datetime):
        currency (str):
        id (str):
        is_active (bool):
        name (str):
        period (BudgetPeriod):
        period_end (datetime.datetime):
        period_start (datetime.datetime): `period_start` / `period_end` are the inclusive calendar dates (space
            timezone) of the evaluated period: the current one, or the one containing the as_of query date.
        progress (float):
        remaining (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        space_id (str):
        start_date (datetime.datetime):
        total_budget (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        total_spent (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        alerts_muted (bool | None | Unset): Whether you muted this budget's alerts.
        daily_allowance (None | Decimal | Unset): What can still go out each day left in the period, today included, without
            breaking total_budget: what is left over days_left, at the currency's places (2, or 8 for BTC and ETH). 0 once
            the budget is spent or the period has ended; display.daily_allowance is the same in the display currency.
        day (int | None | Unset): How many of the period's days have started, today included (0 before it starts, days
            after it ends).
        days (int | None | Unset):
        days_left (int | None | Unset): The days still to come, today included; 0 once the period has ended.
        display (BudgetDisplay | None | Unset): The totals in the display currency the device sent (X-Display-Currency),
            converted at today's rate; null when that is the budget currency, none was sent or there is no rate. Clients
            show it first and the budget's own figures as the second line.
        end_date (datetime.datetime | None | Unset):
        even_pace (float | None | Unset): Where an even pace stands today: the share of the period passed, today
            included (0.0–1.0, like progress, rounded to 4 places); null outside a running period.
        health (BudgetResponseHealthType0 | None | Unset): Where total_spent stands against total_budget: almost from 80
            % (the budget alert's threshold), over past the total; with no total any spending is over it.
        left (None | Decimal | Unset): What is still under total_budget: 0 or more, at the currency's places; 0 while over
            isn't.
        missing_rates (list[str] | None | Unset): `missing_rates` lists spending currencies without an exchange rate
            into the budget currency; that spending is excluded from total_spent.
        over (None | Decimal | Unset): How far total_spent went past total_budget: 0 or more, at the currency's places; 0
            while left isn't.
        percent (int | None | Unset): How much of total_budget was spent, as a whole percent rounded half up: 60 for 7
            200 of 12 000, over 100 past it, 0 without a total.
        phase (BudgetResponsePhaseType0 | None | Unset): Where today (the user's zone) is against [period_start,
            period_end]: a period asked for with as_of in the past has ended.
        total_limit (None | Decimal | Unset): The budget's one amount for all spending (null: the budget is the sum of its
            allocations). When set, total_budget is this amount and total_spent every expense of the space in the period,
            net of refunds; the allocations are inner limits.
        version (int | None | Unset): The budget row version (also the ETag): send it as If-Match on PATCH / DELETE to
            detect concurrent edits (412).
    """

    allocations: list[BudgetAllocationResponse]
    created_at: datetime.datetime
    currency: str
    id: str
    is_active: bool
    name: str
    period: BudgetPeriod
    period_end: datetime.datetime
    period_start: datetime.datetime
    progress: float
    remaining: Decimal
    space_id: str
    start_date: datetime.datetime
    total_budget: Decimal
    total_spent: Decimal
    alerts_muted: bool | None | Unset = UNSET
    daily_allowance: None | Decimal | Unset = UNSET
    day: int | None | Unset = UNSET
    days: int | None | Unset = UNSET
    days_left: int | None | Unset = UNSET
    display: BudgetDisplay | None | Unset = UNSET
    end_date: datetime.datetime | None | Unset = UNSET
    even_pace: float | None | Unset = UNSET
    health: BudgetResponseHealthType0 | None | Unset = UNSET
    left: None | Decimal | Unset = UNSET
    missing_rates: list[str] | None | Unset = UNSET
    over: None | Decimal | Unset = UNSET
    percent: int | None | Unset = UNSET
    phase: BudgetResponsePhaseType0 | None | Unset = UNSET
    total_limit: None | Decimal | Unset = UNSET
    version: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_allocation_response import BudgetAllocationResponse  # noqa: PLC0415
        from ..models.budget_display import BudgetDisplay  # noqa: PLC0415

        allocations = []
        for allocations_item_data in self.allocations:
            allocations_item = allocations_item_data.to_dict()
            allocations.append(allocations_item)

        created_at = self.created_at.isoformat()

        currency = self.currency

        id = self.id

        is_active = self.is_active

        name = self.name

        period: str = self.period

        period_end = self.period_end.isoformat()

        period_start = self.period_start.isoformat()

        progress = self.progress

        remaining = decimal_out(self.remaining)

        space_id = self.space_id

        start_date = self.start_date.isoformat()

        total_budget = decimal_out(self.total_budget)

        total_spent = decimal_out(self.total_spent)

        alerts_muted: bool | None | Unset
        if isinstance(self.alerts_muted, Unset):
            alerts_muted = UNSET
        else:
            alerts_muted = self.alerts_muted

        daily_allowance: None | Decimal | Unset
        if isinstance(self.daily_allowance, Unset):
            daily_allowance = UNSET
        else:
            daily_allowance = decimal_out(self.daily_allowance)

        day: int | None | Unset
        if isinstance(self.day, Unset):
            day = UNSET
        else:
            day = self.day

        days: int | None | Unset
        if isinstance(self.days, Unset):
            days = UNSET
        else:
            days = self.days

        days_left: int | None | Unset
        if isinstance(self.days_left, Unset):
            days_left = UNSET
        else:
            days_left = self.days_left

        display: dict[str, Any] | None | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        elif isinstance(self.display, BudgetDisplay):
            display = self.display.to_dict()
        else:
            display = self.display

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.datetime):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        even_pace: float | None | Unset
        if isinstance(self.even_pace, Unset):
            even_pace = UNSET
        else:
            even_pace = self.even_pace

        health: None | str | Unset
        if isinstance(self.health, Unset):
            health = UNSET
        elif isinstance(self.health, str):
            health = self.health
        else:
            health = self.health

        left: None | Decimal | Unset
        if isinstance(self.left, Unset):
            left = UNSET
        else:
            left = decimal_out(self.left)

        missing_rates: list[str] | None | Unset
        if isinstance(self.missing_rates, Unset):
            missing_rates = UNSET
        elif isinstance(self.missing_rates, list):
            missing_rates = self.missing_rates

        else:
            missing_rates = self.missing_rates

        over: None | Decimal | Unset
        if isinstance(self.over, Unset):
            over = UNSET
        else:
            over = decimal_out(self.over)

        percent: int | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        phase: None | str | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        elif isinstance(self.phase, str):
            phase = self.phase
        else:
            phase = self.phase

        total_limit: None | Decimal | Unset
        if isinstance(self.total_limit, Unset):
            total_limit = UNSET
        else:
            total_limit = decimal_out(self.total_limit)

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allocations": allocations,
                "created_at": created_at,
                "currency": currency,
                "id": id,
                "is_active": is_active,
                "name": name,
                "period": period,
                "period_end": period_end,
                "period_start": period_start,
                "progress": progress,
                "remaining": remaining,
                "space_id": space_id,
                "start_date": start_date,
                "total_budget": total_budget,
                "total_spent": total_spent,
            }
        )
        if alerts_muted is not UNSET:
            field_dict["alerts_muted"] = alerts_muted
        if daily_allowance is not UNSET:
            field_dict["daily_allowance"] = daily_allowance
        if day is not UNSET:
            field_dict["day"] = day
        if days is not UNSET:
            field_dict["days"] = days
        if days_left is not UNSET:
            field_dict["days_left"] = days_left
        if display is not UNSET:
            field_dict["display"] = display
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if even_pace is not UNSET:
            field_dict["even_pace"] = even_pace
        if health is not UNSET:
            field_dict["health"] = health
        if left is not UNSET:
            field_dict["left"] = left
        if missing_rates is not UNSET:
            field_dict["missing_rates"] = missing_rates
        if over is not UNSET:
            field_dict["over"] = over
        if percent is not UNSET:
            field_dict["percent"] = percent
        if phase is not UNSET:
            field_dict["phase"] = phase
        if total_limit is not UNSET:
            field_dict["total_limit"] = total_limit
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_allocation_response import BudgetAllocationResponse  # noqa: PLC0415
        from ..models.budget_display import BudgetDisplay  # noqa: PLC0415

        d = dict(src_dict)
        allocations = []
        _allocations = d.pop("allocations")
        for allocations_item_data in _allocations:
            allocations_item = BudgetAllocationResponse.from_dict(allocations_item_data)

            allocations.append(allocations_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        currency = d.pop("currency")

        id = d.pop("id")

        is_active = d.pop("is_active")

        name = d.pop("name")

        period = check_budget_period(d.pop("period"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        progress = d.pop("progress")

        remaining = decimal_in(d.pop("remaining"))

        space_id = d.pop("space_id")

        start_date = datetime.datetime.fromisoformat(d.pop("start_date"))

        total_budget = decimal_in(d.pop("total_budget"))

        total_spent = decimal_in(d.pop("total_spent"))

        def _parse_alerts_muted(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        alerts_muted = _parse_alerts_muted(d.pop("alerts_muted", UNSET))

        def _parse_daily_allowance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_allowance = decimal_in(_parse_daily_allowance(d.pop("daily_allowance", UNSET)))

        def _parse_day(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        day = _parse_day(d.pop("day", UNSET))

        def _parse_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days = _parse_days(d.pop("days", UNSET))

        def _parse_days_left(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days_left = _parse_days_left(d.pop("days_left", UNSET))

        def _parse_display(data: object) -> BudgetDisplay | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                display_type_0 = BudgetDisplay.from_dict(data)

                return display_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetDisplay | None | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_end_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.datetime.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_date = _parse_end_date(d.pop("end_date", UNSET))

        def _parse_even_pace(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        even_pace = _parse_even_pace(d.pop("even_pace", UNSET))

        def _parse_health(data: object) -> BudgetResponseHealthType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                health_type_0 = check_budget_response_health_type_0(data)

                return health_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetResponseHealthType0 | None | Unset, data)

        health = _parse_health(d.pop("health", UNSET))

        def _parse_left(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        left = decimal_in(_parse_left(d.pop("left", UNSET)))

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

        def _parse_over(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        over = decimal_in(_parse_over(d.pop("over", UNSET)))

        def _parse_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))

        def _parse_phase(data: object) -> BudgetResponsePhaseType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                phase_type_0 = check_budget_response_phase_type_0(data)

                return phase_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetResponsePhaseType0 | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_total_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_limit = decimal_in(_parse_total_limit(d.pop("total_limit", UNSET)))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        budget_response = cls(
            allocations=allocations,
            created_at=created_at,
            currency=currency,
            id=id,
            is_active=is_active,
            name=name,
            period=period,
            period_end=period_end,
            period_start=period_start,
            progress=progress,
            remaining=remaining,
            space_id=space_id,
            start_date=start_date,
            total_budget=total_budget,
            total_spent=total_spent,
            alerts_muted=alerts_muted,
            daily_allowance=daily_allowance,
            day=day,
            days=days,
            days_left=days_left,
            display=display,
            end_date=end_date,
            even_pace=even_pace,
            health=health,
            left=left,
            missing_rates=missing_rates,
            over=over,
            percent=percent,
            phase=phase,
            total_limit=total_limit,
            version=version,
        )

        budget_response.additional_properties = d
        return budget_response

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
