from __future__ import annotations

from decimal import Decimal
from ..._decimal import decimal_in, decimal_out

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.account_type import AccountType
from ..models.account_type import check_account_type
from ..models.gradient_type import check_gradient_type
from ..models.gradient_type import GradientType
from ..models.interest_payout import check_interest_payout
from ..models.interest_payout import InterestPayout
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
    from ..models.account_brand import AccountBrand
    from ..models.account_connection import AccountConnection
    from ..models.account_list_response_metadata_type_0 import AccountListResponseMetadataType0
    from ..models.account_source import AccountSource
    from ..models.accounts_currency_info import AccountsCurrencyInfo
    from ..models.credit_usage import CreditUsage
    from ..models.grant_info import GrantInfo
    from ..models.shared_with import SharedWith


T = TypeVar("T", bound="AccountListResponse")


@_attrs_define
class AccountListResponse:
    """
    Attributes:
        account_currency_info (AccountsCurrencyInfo):
        created_at (datetime.datetime):
        currency_code (str):
        currency_info (AccountsCurrencyInfo):
        current_balance (Decimal): Decimal number encoded as a string (for example "1234.5600"); never a JSON number.
        display_order (int):
        grain_intensity (int):
        id (str):
        include_in_net_worth (bool):
        is_closed (bool):
        is_gradient (bool):
        is_liability (bool):
        is_shared (bool): Deprecated: always false.
        name (str):
        space_id (str):
        type_ (AccountType):
        updated_at (datetime.datetime):
        account_credit_limit (None | Decimal | Unset): `account_credit_limit` and `account_overdraft_limit` are the limits
            in the account's own currency, next to account_current_balance: with ?currency= the credit_limit and
            overdraft_limit fields are converted into the display currency, so a tile that shows the balance in the
            account's currency compares it with these.
        account_current_balance (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600");
            never a JSON number.
        account_overdraft_limit (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600");
            never a JSON number.
        account_share_amount (None | Decimal | Unset): The share_amount in the account's own currency, next to
            account_current_balance.
        annual_rate (None | Decimal | Unset): The interest rate in percent a year (14.5 = 14.5% a year), at most 2 decimals,
            0–100: a deposit's or savings account's, a credit card's after its grace period, a credit line's, loan's or
            mortgage's.
        archived_at (datetime.datetime | None | Unset): When the account was archived: set when it closes, cleared when
            it reopens; absent while it is open. A closed account's "Closed" stamp shows this day (an instalment plan's own
            closed_at wins).
        available_balance (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600"); never a
            JSON number.
        balance_version (int | None | Unset): The version of the account's balance.
        brand (AccountBrand | None | Unset):
        brand_color (None | str | Unset): The colour sampled from the brand's logo (#RRGGBB), for the mark's first
            paint; omitted until a client samples it.
        brand_domain (None | str | Unset): The bank's or service's site; Brand is its logo for the account mark, omitted
            without a domain.
        changed_at (datetime.datetime | None | Unset): Sent only with updated_since: the later of the account's and its
            balance's change times. A poller keeps the largest it has seen and asks with it next time.
        color (None | str | Unset):
        connection (AccountConnection | None | Unset): Set for an account fed by a bank, wallet or exchange: its balance
            is read-only. Absent for a manual account.
        credit (CreditUsage | None | Unset): A credit card's or credit line's use of its limit, in the account's own
            currency (a converted list converts current_balance and credit_limit, not this); set for credit_card and credit
            with a limit above zero.
        credit_limit (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600"); never a JSON
            number.
        debt (None | Decimal | Unset): A credit card's or credit line's debt in current_balance's currency, rounded once:
            the negative balance as a positive amount, 0 with own funds (the account view's grace period stat; credit.debt
            is the same in the account's own currency); set for credit_card and credit.
        goal_amount (None | Decimal | Unset): A savings goal in the account's currency (above 0).
        goal_date (datetime.date | None | Unset): The day the goal should be reached by.
        goal_left (None | Decimal | Unset): What a savings account still misses to goal_amount, 0 once reached, in
            current_balance's currency; sent with goal_amount.
        grace_period_days (int | None | Unset): The longest interest-free period the bank states (1–200). Descriptive:
            the due day sets the date.
        gradient_direction (int | None | Unset):
        gradient_type (GradientType | None | Unset):
        grant (GrantInfo | None | Unset): Set on an account another person shared with the requester.
        icon (None | str | Unset):
        instalment_plan_id (None | str | Unset): The loan's instalment plan: its active plan, else its latest; null for
            an account that never had one. Clients tell an instalment plan's loan apart by it.
        interest_payout (InterestPayout | None | Unset): When a deposit pays its interest: monthly, quarterly,
            at_maturity (with the deposit) or capitalized (added to it).
        keeps_share_history (bool | None | Unset): The account is the archived copy of the caller's part of a shared
            account whose access ended. It stays archived: it is never reopened (422), only deleted for good.
        metadata (AccountListResponseMetadataType0 | None | Unset):
        minimum_due (None | Decimal | Unset): A credit card's or credit line's minimum payment: minimum_payment_percent of
            the debt (the negative current_balance), at least minimum_payment_amount and at most the debt, in
            current_balance's currency; absent without either term or without a debt.
        minimum_payment_amount (None | Decimal | Unset): The least the minimum payment can be, in the account's currency.
            The minimum due is the larger of the percent of the debt and this, at most the debt.
        minimum_payment_percent (None | Decimal | Unset): A credit card's or line's minimum payment in percent of the debt
            (0–100, at most 2 decimals): «5%».
        monthly_pace (None | Decimal | Unset): What to put aside a month to reach goal_amount by goal_date: goal_left over
            the months to that date, the current month counting as one (in the requester's zone), in current_balance's
            currency; absent without a goal date, once reached, or after the date.
        months_left (int | None | Unset): The whole months from today (in the requester's zone) to term_end_date, a
            month ending on the same day of the month (12 Mar to 11 Apr is 0, to 12 Apr is 1), 0 once the date is reached or
            past; sent with term_end_date.
        overdraft_limit (None | Decimal | Unset): Decimal number encoded as a string (for example "1234.5600"); never a JSON
            number.
        payment_due_day (int | None | Unset): The day of the month by which the minimum payment is due and the grace
            period ends (1–31; in a shorter month, its last day).
        progress_percent (None | Decimal | Unset): A savings account's progress toward goal_amount: the whole percent of it
            saved, rounded down and at most 100; sent with goal_amount. A balance below zero counts as nothing saved.
        share_amount (None | Decimal | Unset): Account sharing, “My part”: the part of current_balance that counts in this
            space's totals, in the same currency: the requester's capital on an account pooled with them, the balance less
            the grantees' capital on an account this space pools with others. Absent where the whole balance counts. Totals
            count include_in_net_worth ? (share_amount ?? current_balance) : 0, with the usual sign rules.
        share_percent (None | Decimal | Unset): Share_amount as a percent of current_balance, whole, rounded once; sent with
            share_amount while the balance is above zero. Both are in the account's own currency.
        shared_with (list[SharedWith] | None | Unset): `shared_with` lists the people an account of this space is shared
            with. Never sent to an OAuth app.
        source (AccountSource | None | Unset): Set for an account a custom source pushes through the API; absent for
            others.
        term_end_date (datetime.date | None | Unset): The day the deposit, loan or credit line ends. Kept as entered: it
            isn't derived from term_months.
        term_months (int | None | Unset): The term in months (1–600).
        user_id (None | str | Unset): The account's owner. Null for an OAuth app when it's another person's account.
        version (int | None | Unset): The account row version (also the ETag): send it as If-Match on PATCH / DELETE to
            detect concurrent edits (412).
    """

    account_currency_info: AccountsCurrencyInfo
    created_at: datetime.datetime
    currency_code: str
    currency_info: AccountsCurrencyInfo
    current_balance: Decimal
    display_order: int
    grain_intensity: int
    id: str
    include_in_net_worth: bool
    is_closed: bool
    is_gradient: bool
    is_liability: bool
    is_shared: bool
    name: str
    space_id: str
    type_: AccountType
    updated_at: datetime.datetime
    account_credit_limit: None | Decimal | Unset = UNSET
    account_current_balance: None | Decimal | Unset = UNSET
    account_overdraft_limit: None | Decimal | Unset = UNSET
    account_share_amount: None | Decimal | Unset = UNSET
    annual_rate: None | Decimal | Unset = UNSET
    archived_at: datetime.datetime | None | Unset = UNSET
    available_balance: None | Decimal | Unset = UNSET
    balance_version: int | None | Unset = UNSET
    brand: AccountBrand | None | Unset = UNSET
    brand_color: None | str | Unset = UNSET
    brand_domain: None | str | Unset = UNSET
    changed_at: datetime.datetime | None | Unset = UNSET
    color: None | str | Unset = UNSET
    connection: AccountConnection | None | Unset = UNSET
    credit: CreditUsage | None | Unset = UNSET
    credit_limit: None | Decimal | Unset = UNSET
    debt: None | Decimal | Unset = UNSET
    goal_amount: None | Decimal | Unset = UNSET
    goal_date: datetime.date | None | Unset = UNSET
    goal_left: None | Decimal | Unset = UNSET
    grace_period_days: int | None | Unset = UNSET
    gradient_direction: int | None | Unset = UNSET
    gradient_type: GradientType | None | Unset = UNSET
    grant: GrantInfo | None | Unset = UNSET
    icon: None | str | Unset = UNSET
    instalment_plan_id: None | str | Unset = UNSET
    interest_payout: InterestPayout | None | Unset = UNSET
    keeps_share_history: bool | None | Unset = UNSET
    metadata: AccountListResponseMetadataType0 | None | Unset = UNSET
    minimum_due: None | Decimal | Unset = UNSET
    minimum_payment_amount: None | Decimal | Unset = UNSET
    minimum_payment_percent: None | Decimal | Unset = UNSET
    monthly_pace: None | Decimal | Unset = UNSET
    months_left: int | None | Unset = UNSET
    overdraft_limit: None | Decimal | Unset = UNSET
    payment_due_day: int | None | Unset = UNSET
    progress_percent: None | Decimal | Unset = UNSET
    share_amount: None | Decimal | Unset = UNSET
    share_percent: None | Decimal | Unset = UNSET
    shared_with: list[SharedWith] | None | Unset = UNSET
    source: AccountSource | None | Unset = UNSET
    term_end_date: datetime.date | None | Unset = UNSET
    term_months: int | None | Unset = UNSET
    user_id: None | str | Unset = UNSET
    version: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.account_brand import AccountBrand  # noqa: PLC0415
        from ..models.account_connection import AccountConnection  # noqa: PLC0415
        from ..models.account_list_response_metadata_type_0 import AccountListResponseMetadataType0  # noqa: PLC0415
        from ..models.account_source import AccountSource  # noqa: PLC0415
        from ..models.accounts_currency_info import AccountsCurrencyInfo  # noqa: PLC0415
        from ..models.credit_usage import CreditUsage  # noqa: PLC0415
        from ..models.grant_info import GrantInfo  # noqa: PLC0415
        from ..models.shared_with import SharedWith  # noqa: PLC0415

        account_currency_info = self.account_currency_info.to_dict()

        created_at = self.created_at.isoformat()

        currency_code = self.currency_code

        currency_info = self.currency_info.to_dict()

        current_balance = decimal_out(self.current_balance)

        display_order = self.display_order

        grain_intensity = self.grain_intensity

        id = self.id

        include_in_net_worth = self.include_in_net_worth

        is_closed = self.is_closed

        is_gradient = self.is_gradient

        is_liability = self.is_liability

        is_shared = self.is_shared

        name = self.name

        space_id = self.space_id

        type_: str = self.type_

        updated_at = self.updated_at.isoformat()

        account_credit_limit: None | Decimal | Unset
        if isinstance(self.account_credit_limit, Unset):
            account_credit_limit = UNSET
        else:
            account_credit_limit = decimal_out(self.account_credit_limit)

        account_current_balance: None | Decimal | Unset
        if isinstance(self.account_current_balance, Unset):
            account_current_balance = UNSET
        else:
            account_current_balance = decimal_out(self.account_current_balance)

        account_overdraft_limit: None | Decimal | Unset
        if isinstance(self.account_overdraft_limit, Unset):
            account_overdraft_limit = UNSET
        else:
            account_overdraft_limit = decimal_out(self.account_overdraft_limit)

        account_share_amount: None | Decimal | Unset
        if isinstance(self.account_share_amount, Unset):
            account_share_amount = UNSET
        else:
            account_share_amount = decimal_out(self.account_share_amount)

        annual_rate: None | Decimal | Unset
        if isinstance(self.annual_rate, Unset):
            annual_rate = UNSET
        else:
            annual_rate = decimal_out(self.annual_rate)

        archived_at: None | str | Unset
        if isinstance(self.archived_at, Unset):
            archived_at = UNSET
        elif isinstance(self.archived_at, datetime.datetime):
            archived_at = self.archived_at.isoformat()
        else:
            archived_at = self.archived_at

        available_balance: None | Decimal | Unset
        if isinstance(self.available_balance, Unset):
            available_balance = UNSET
        else:
            available_balance = decimal_out(self.available_balance)

        balance_version: int | None | Unset
        if isinstance(self.balance_version, Unset):
            balance_version = UNSET
        else:
            balance_version = self.balance_version

        brand: dict[str, Any] | None | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, AccountBrand):
            brand = self.brand.to_dict()
        else:
            brand = self.brand

        brand_color: None | str | Unset
        if isinstance(self.brand_color, Unset):
            brand_color = UNSET
        else:
            brand_color = self.brand_color

        brand_domain: None | str | Unset
        if isinstance(self.brand_domain, Unset):
            brand_domain = UNSET
        else:
            brand_domain = self.brand_domain

        changed_at: None | str | Unset
        if isinstance(self.changed_at, Unset):
            changed_at = UNSET
        elif isinstance(self.changed_at, datetime.datetime):
            changed_at = self.changed_at.isoformat()
        else:
            changed_at = self.changed_at

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        connection: dict[str, Any] | None | Unset
        if isinstance(self.connection, Unset):
            connection = UNSET
        elif isinstance(self.connection, AccountConnection):
            connection = self.connection.to_dict()
        else:
            connection = self.connection

        credit: dict[str, Any] | None | Unset
        if isinstance(self.credit, Unset):
            credit = UNSET
        elif isinstance(self.credit, CreditUsage):
            credit = self.credit.to_dict()
        else:
            credit = self.credit

        credit_limit: None | Decimal | Unset
        if isinstance(self.credit_limit, Unset):
            credit_limit = UNSET
        else:
            credit_limit = decimal_out(self.credit_limit)

        debt: None | Decimal | Unset
        if isinstance(self.debt, Unset):
            debt = UNSET
        else:
            debt = decimal_out(self.debt)

        goal_amount: None | Decimal | Unset
        if isinstance(self.goal_amount, Unset):
            goal_amount = UNSET
        else:
            goal_amount = decimal_out(self.goal_amount)

        goal_date: None | str | Unset
        if isinstance(self.goal_date, Unset):
            goal_date = UNSET
        elif isinstance(self.goal_date, datetime.date):
            goal_date = self.goal_date.isoformat()
        else:
            goal_date = self.goal_date

        goal_left: None | Decimal | Unset
        if isinstance(self.goal_left, Unset):
            goal_left = UNSET
        else:
            goal_left = decimal_out(self.goal_left)

        grace_period_days: int | None | Unset
        if isinstance(self.grace_period_days, Unset):
            grace_period_days = UNSET
        else:
            grace_period_days = self.grace_period_days

        gradient_direction: int | None | Unset
        if isinstance(self.gradient_direction, Unset):
            gradient_direction = UNSET
        else:
            gradient_direction = self.gradient_direction

        gradient_type: None | str | Unset
        if isinstance(self.gradient_type, Unset):
            gradient_type = UNSET
        elif isinstance(self.gradient_type, str):
            gradient_type = self.gradient_type
        else:
            gradient_type = self.gradient_type

        grant: dict[str, Any] | None | Unset
        if isinstance(self.grant, Unset):
            grant = UNSET
        elif isinstance(self.grant, GrantInfo):
            grant = self.grant.to_dict()
        else:
            grant = self.grant

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon

        instalment_plan_id: None | str | Unset
        if isinstance(self.instalment_plan_id, Unset):
            instalment_plan_id = UNSET
        else:
            instalment_plan_id = self.instalment_plan_id

        interest_payout: None | str | Unset
        if isinstance(self.interest_payout, Unset):
            interest_payout = UNSET
        elif isinstance(self.interest_payout, str):
            interest_payout = self.interest_payout
        else:
            interest_payout = self.interest_payout

        keeps_share_history: bool | None | Unset
        if isinstance(self.keeps_share_history, Unset):
            keeps_share_history = UNSET
        else:
            keeps_share_history = self.keeps_share_history

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, AccountListResponseMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        minimum_due: None | Decimal | Unset
        if isinstance(self.minimum_due, Unset):
            minimum_due = UNSET
        else:
            minimum_due = decimal_out(self.minimum_due)

        minimum_payment_amount: None | Decimal | Unset
        if isinstance(self.minimum_payment_amount, Unset):
            minimum_payment_amount = UNSET
        else:
            minimum_payment_amount = decimal_out(self.minimum_payment_amount)

        minimum_payment_percent: None | Decimal | Unset
        if isinstance(self.minimum_payment_percent, Unset):
            minimum_payment_percent = UNSET
        else:
            minimum_payment_percent = decimal_out(self.minimum_payment_percent)

        monthly_pace: None | Decimal | Unset
        if isinstance(self.monthly_pace, Unset):
            monthly_pace = UNSET
        else:
            monthly_pace = decimal_out(self.monthly_pace)

        months_left: int | None | Unset
        if isinstance(self.months_left, Unset):
            months_left = UNSET
        else:
            months_left = self.months_left

        overdraft_limit: None | Decimal | Unset
        if isinstance(self.overdraft_limit, Unset):
            overdraft_limit = UNSET
        else:
            overdraft_limit = decimal_out(self.overdraft_limit)

        payment_due_day: int | None | Unset
        if isinstance(self.payment_due_day, Unset):
            payment_due_day = UNSET
        else:
            payment_due_day = self.payment_due_day

        progress_percent: None | Decimal | Unset
        if isinstance(self.progress_percent, Unset):
            progress_percent = UNSET
        else:
            progress_percent = decimal_out(self.progress_percent)

        share_amount: None | Decimal | Unset
        if isinstance(self.share_amount, Unset):
            share_amount = UNSET
        else:
            share_amount = decimal_out(self.share_amount)

        share_percent: None | Decimal | Unset
        if isinstance(self.share_percent, Unset):
            share_percent = UNSET
        else:
            share_percent = decimal_out(self.share_percent)

        shared_with: list[dict[str, Any]] | None | Unset
        if isinstance(self.shared_with, Unset):
            shared_with = UNSET
        elif isinstance(self.shared_with, list):
            shared_with = []
            for shared_with_type_0_item_data in self.shared_with:
                shared_with_type_0_item = shared_with_type_0_item_data.to_dict()
                shared_with.append(shared_with_type_0_item)

        else:
            shared_with = self.shared_with

        source: dict[str, Any] | None | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, AccountSource):
            source = self.source.to_dict()
        else:
            source = self.source

        term_end_date: None | str | Unset
        if isinstance(self.term_end_date, Unset):
            term_end_date = UNSET
        elif isinstance(self.term_end_date, datetime.date):
            term_end_date = self.term_end_date.isoformat()
        else:
            term_end_date = self.term_end_date

        term_months: int | None | Unset
        if isinstance(self.term_months, Unset):
            term_months = UNSET
        else:
            term_months = self.term_months

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        version: int | None | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_currency_info": account_currency_info,
                "created_at": created_at,
                "currency_code": currency_code,
                "currency_info": currency_info,
                "current_balance": current_balance,
                "display_order": display_order,
                "grain_intensity": grain_intensity,
                "id": id,
                "include_in_net_worth": include_in_net_worth,
                "is_closed": is_closed,
                "is_gradient": is_gradient,
                "is_liability": is_liability,
                "is_shared": is_shared,
                "name": name,
                "space_id": space_id,
                "type": type_,
                "updated_at": updated_at,
            }
        )
        if account_credit_limit is not UNSET:
            field_dict["account_credit_limit"] = account_credit_limit
        if account_current_balance is not UNSET:
            field_dict["account_current_balance"] = account_current_balance
        if account_overdraft_limit is not UNSET:
            field_dict["account_overdraft_limit"] = account_overdraft_limit
        if account_share_amount is not UNSET:
            field_dict["account_share_amount"] = account_share_amount
        if annual_rate is not UNSET:
            field_dict["annual_rate"] = annual_rate
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
        if available_balance is not UNSET:
            field_dict["available_balance"] = available_balance
        if balance_version is not UNSET:
            field_dict["balance_version"] = balance_version
        if brand is not UNSET:
            field_dict["brand"] = brand
        if brand_color is not UNSET:
            field_dict["brand_color"] = brand_color
        if brand_domain is not UNSET:
            field_dict["brand_domain"] = brand_domain
        if changed_at is not UNSET:
            field_dict["changed_at"] = changed_at
        if color is not UNSET:
            field_dict["color"] = color
        if connection is not UNSET:
            field_dict["connection"] = connection
        if credit is not UNSET:
            field_dict["credit"] = credit
        if credit_limit is not UNSET:
            field_dict["credit_limit"] = credit_limit
        if debt is not UNSET:
            field_dict["debt"] = debt
        if goal_amount is not UNSET:
            field_dict["goal_amount"] = goal_amount
        if goal_date is not UNSET:
            field_dict["goal_date"] = goal_date
        if goal_left is not UNSET:
            field_dict["goal_left"] = goal_left
        if grace_period_days is not UNSET:
            field_dict["grace_period_days"] = grace_period_days
        if gradient_direction is not UNSET:
            field_dict["gradient_direction"] = gradient_direction
        if gradient_type is not UNSET:
            field_dict["gradient_type"] = gradient_type
        if grant is not UNSET:
            field_dict["grant"] = grant
        if icon is not UNSET:
            field_dict["icon"] = icon
        if instalment_plan_id is not UNSET:
            field_dict["instalment_plan_id"] = instalment_plan_id
        if interest_payout is not UNSET:
            field_dict["interest_payout"] = interest_payout
        if keeps_share_history is not UNSET:
            field_dict["keeps_share_history"] = keeps_share_history
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if minimum_due is not UNSET:
            field_dict["minimum_due"] = minimum_due
        if minimum_payment_amount is not UNSET:
            field_dict["minimum_payment_amount"] = minimum_payment_amount
        if minimum_payment_percent is not UNSET:
            field_dict["minimum_payment_percent"] = minimum_payment_percent
        if monthly_pace is not UNSET:
            field_dict["monthly_pace"] = monthly_pace
        if months_left is not UNSET:
            field_dict["months_left"] = months_left
        if overdraft_limit is not UNSET:
            field_dict["overdraft_limit"] = overdraft_limit
        if payment_due_day is not UNSET:
            field_dict["payment_due_day"] = payment_due_day
        if progress_percent is not UNSET:
            field_dict["progress_percent"] = progress_percent
        if share_amount is not UNSET:
            field_dict["share_amount"] = share_amount
        if share_percent is not UNSET:
            field_dict["share_percent"] = share_percent
        if shared_with is not UNSET:
            field_dict["shared_with"] = shared_with
        if source is not UNSET:
            field_dict["source"] = source
        if term_end_date is not UNSET:
            field_dict["term_end_date"] = term_end_date
        if term_months is not UNSET:
            field_dict["term_months"] = term_months
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_brand import AccountBrand  # noqa: PLC0415
        from ..models.account_connection import AccountConnection  # noqa: PLC0415
        from ..models.account_list_response_metadata_type_0 import AccountListResponseMetadataType0  # noqa: PLC0415
        from ..models.account_source import AccountSource  # noqa: PLC0415
        from ..models.accounts_currency_info import AccountsCurrencyInfo  # noqa: PLC0415
        from ..models.credit_usage import CreditUsage  # noqa: PLC0415
        from ..models.grant_info import GrantInfo  # noqa: PLC0415
        from ..models.shared_with import SharedWith  # noqa: PLC0415

        d = dict(src_dict)
        account_currency_info = AccountsCurrencyInfo.from_dict(d.pop("account_currency_info"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        currency_code = d.pop("currency_code")

        currency_info = AccountsCurrencyInfo.from_dict(d.pop("currency_info"))

        current_balance = decimal_in(d.pop("current_balance"))

        display_order = d.pop("display_order")

        grain_intensity = d.pop("grain_intensity")

        id = d.pop("id")

        include_in_net_worth = d.pop("include_in_net_worth")

        is_closed = d.pop("is_closed")

        is_gradient = d.pop("is_gradient")

        is_liability = d.pop("is_liability")

        is_shared = d.pop("is_shared")

        name = d.pop("name")

        space_id = d.pop("space_id")

        type_ = check_account_type(d.pop("type"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_account_credit_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_credit_limit = decimal_in(_parse_account_credit_limit(d.pop("account_credit_limit", UNSET)))

        def _parse_account_current_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_current_balance = decimal_in(_parse_account_current_balance(d.pop("account_current_balance", UNSET)))

        def _parse_account_overdraft_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_overdraft_limit = decimal_in(_parse_account_overdraft_limit(d.pop("account_overdraft_limit", UNSET)))

        def _parse_account_share_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_share_amount = decimal_in(_parse_account_share_amount(d.pop("account_share_amount", UNSET)))

        def _parse_annual_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        annual_rate = decimal_in(_parse_annual_rate(d.pop("annual_rate", UNSET)))

        def _parse_archived_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)

                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        archived_at = _parse_archived_at(d.pop("archived_at", UNSET))

        def _parse_available_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        available_balance = decimal_in(_parse_available_balance(d.pop("available_balance", UNSET)))

        def _parse_balance_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        balance_version = _parse_balance_version(d.pop("balance_version", UNSET))

        def _parse_brand(data: object) -> AccountBrand | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                brand_type_0 = AccountBrand.from_dict(data)

                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountBrand | None | Unset, data)

        brand = _parse_brand(d.pop("brand", UNSET))

        def _parse_brand_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brand_color = _parse_brand_color(d.pop("brand_color", UNSET))

        def _parse_brand_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brand_domain = _parse_brand_domain(d.pop("brand_domain", UNSET))

        def _parse_changed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                changed_at_type_0 = datetime.datetime.fromisoformat(data)

                return changed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        changed_at = _parse_changed_at(d.pop("changed_at", UNSET))

        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))

        def _parse_connection(data: object) -> AccountConnection | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                connection_type_0 = AccountConnection.from_dict(data)

                return connection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountConnection | None | Unset, data)

        connection = _parse_connection(d.pop("connection", UNSET))

        def _parse_credit(data: object) -> CreditUsage | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credit_type_0 = CreditUsage.from_dict(data)

                return credit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreditUsage | None | Unset, data)

        credit = _parse_credit(d.pop("credit", UNSET))

        def _parse_credit_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_limit = decimal_in(_parse_credit_limit(d.pop("credit_limit", UNSET)))

        def _parse_debt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        debt = decimal_in(_parse_debt(d.pop("debt", UNSET)))

        def _parse_goal_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal_amount = decimal_in(_parse_goal_amount(d.pop("goal_amount", UNSET)))

        def _parse_goal_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                goal_date_type_0 = datetime.date.fromisoformat(data)

                return goal_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        goal_date = _parse_goal_date(d.pop("goal_date", UNSET))

        def _parse_goal_left(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal_left = decimal_in(_parse_goal_left(d.pop("goal_left", UNSET)))

        def _parse_grace_period_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        grace_period_days = _parse_grace_period_days(d.pop("grace_period_days", UNSET))

        def _parse_gradient_direction(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gradient_direction = _parse_gradient_direction(d.pop("gradient_direction", UNSET))

        def _parse_gradient_type(data: object) -> GradientType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gradient_type_type_0 = check_gradient_type(data)

                return gradient_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GradientType | None | Unset, data)

        gradient_type = _parse_gradient_type(d.pop("gradient_type", UNSET))

        def _parse_grant(data: object) -> GrantInfo | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grant_type_0 = GrantInfo.from_dict(data)

                return grant_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GrantInfo | None | Unset, data)

        grant = _parse_grant(d.pop("grant", UNSET))

        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))

        def _parse_instalment_plan_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instalment_plan_id = _parse_instalment_plan_id(d.pop("instalment_plan_id", UNSET))

        def _parse_interest_payout(data: object) -> InterestPayout | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                interest_payout_type_0 = check_interest_payout(data)

                return interest_payout_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InterestPayout | None | Unset, data)

        interest_payout = _parse_interest_payout(d.pop("interest_payout", UNSET))

        def _parse_keeps_share_history(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        keeps_share_history = _parse_keeps_share_history(d.pop("keeps_share_history", UNSET))

        def _parse_metadata(data: object) -> AccountListResponseMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = AccountListResponseMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountListResponseMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_minimum_due(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_due = decimal_in(_parse_minimum_due(d.pop("minimum_due", UNSET)))

        def _parse_minimum_payment_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_payment_amount = decimal_in(_parse_minimum_payment_amount(d.pop("minimum_payment_amount", UNSET)))

        def _parse_minimum_payment_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        minimum_payment_percent = decimal_in(_parse_minimum_payment_percent(d.pop("minimum_payment_percent", UNSET)))

        def _parse_monthly_pace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_pace = decimal_in(_parse_monthly_pace(d.pop("monthly_pace", UNSET)))

        def _parse_months_left(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        months_left = _parse_months_left(d.pop("months_left", UNSET))

        def _parse_overdraft_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overdraft_limit = decimal_in(_parse_overdraft_limit(d.pop("overdraft_limit", UNSET)))

        def _parse_payment_due_day(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        payment_due_day = _parse_payment_due_day(d.pop("payment_due_day", UNSET))

        def _parse_progress_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        progress_percent = decimal_in(_parse_progress_percent(d.pop("progress_percent", UNSET)))

        def _parse_share_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        share_amount = decimal_in(_parse_share_amount(d.pop("share_amount", UNSET)))

        def _parse_share_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        share_percent = decimal_in(_parse_share_percent(d.pop("share_percent", UNSET)))

        def _parse_shared_with(data: object) -> list[SharedWith] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shared_with_type_0 = []
                _shared_with_type_0 = data
                for shared_with_type_0_item_data in _shared_with_type_0:
                    shared_with_type_0_item = SharedWith.from_dict(shared_with_type_0_item_data)

                    shared_with_type_0.append(shared_with_type_0_item)

                return shared_with_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SharedWith] | None | Unset, data)

        shared_with = _parse_shared_with(d.pop("shared_with", UNSET))

        def _parse_source(data: object) -> AccountSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = AccountSource.from_dict(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountSource | None | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_term_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                term_end_date_type_0 = datetime.date.fromisoformat(data)

                return term_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        term_end_date = _parse_term_end_date(d.pop("term_end_date", UNSET))

        def _parse_term_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        term_months = _parse_term_months(d.pop("term_months", UNSET))

        def _parse_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        def _parse_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        account_list_response = cls(
            account_currency_info=account_currency_info,
            created_at=created_at,
            currency_code=currency_code,
            currency_info=currency_info,
            current_balance=current_balance,
            display_order=display_order,
            grain_intensity=grain_intensity,
            id=id,
            include_in_net_worth=include_in_net_worth,
            is_closed=is_closed,
            is_gradient=is_gradient,
            is_liability=is_liability,
            is_shared=is_shared,
            name=name,
            space_id=space_id,
            type_=type_,
            updated_at=updated_at,
            account_credit_limit=account_credit_limit,
            account_current_balance=account_current_balance,
            account_overdraft_limit=account_overdraft_limit,
            account_share_amount=account_share_amount,
            annual_rate=annual_rate,
            archived_at=archived_at,
            available_balance=available_balance,
            balance_version=balance_version,
            brand=brand,
            brand_color=brand_color,
            brand_domain=brand_domain,
            changed_at=changed_at,
            color=color,
            connection=connection,
            credit=credit,
            credit_limit=credit_limit,
            debt=debt,
            goal_amount=goal_amount,
            goal_date=goal_date,
            goal_left=goal_left,
            grace_period_days=grace_period_days,
            gradient_direction=gradient_direction,
            gradient_type=gradient_type,
            grant=grant,
            icon=icon,
            instalment_plan_id=instalment_plan_id,
            interest_payout=interest_payout,
            keeps_share_history=keeps_share_history,
            metadata=metadata,
            minimum_due=minimum_due,
            minimum_payment_amount=minimum_payment_amount,
            minimum_payment_percent=minimum_payment_percent,
            monthly_pace=monthly_pace,
            months_left=months_left,
            overdraft_limit=overdraft_limit,
            payment_due_day=payment_due_day,
            progress_percent=progress_percent,
            share_amount=share_amount,
            share_percent=share_percent,
            shared_with=shared_with,
            source=source,
            term_end_date=term_end_date,
            term_months=term_months,
            user_id=user_id,
            version=version,
        )

        account_list_response.additional_properties = d
        return account_list_response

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
