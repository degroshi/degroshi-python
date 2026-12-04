from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.board_assets import BoardAssets
    from ..models.board_credit import BoardCredit
    from ..models.board_folder import BoardFolder
    from ..models.board_section import BoardSection


T = TypeVar("T", bound="AccountsBoard")


@_attrs_define
class AccountsBoard:
    """
    Attributes:
        assets (BoardAssets):
        credit (BoardCredit):
        folders (list[BoardFolder] | None | Unset):
        sections (list[BoardSection] | None | Unset):
    """

    assets: BoardAssets
    credit: BoardCredit
    folders: list[BoardFolder] | None | Unset = UNSET
    sections: list[BoardSection] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.board_assets import BoardAssets  # noqa: PLC0415
        from ..models.board_credit import BoardCredit  # noqa: PLC0415
        from ..models.board_folder import BoardFolder  # noqa: PLC0415
        from ..models.board_section import BoardSection  # noqa: PLC0415

        assets = self.assets.to_dict()

        credit = self.credit.to_dict()

        folders: list[dict[str, Any]] | None | Unset
        if isinstance(self.folders, Unset):
            folders = UNSET
        elif isinstance(self.folders, list):
            folders = []
            for folders_type_0_item_data in self.folders:
                folders_type_0_item = folders_type_0_item_data.to_dict()
                folders.append(folders_type_0_item)

        else:
            folders = self.folders

        sections: list[dict[str, Any]] | None | Unset
        if isinstance(self.sections, Unset):
            sections = UNSET
        elif isinstance(self.sections, list):
            sections = []
            for sections_type_0_item_data in self.sections:
                sections_type_0_item = sections_type_0_item_data.to_dict()
                sections.append(sections_type_0_item)

        else:
            sections = self.sections

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assets": assets,
                "credit": credit,
            }
        )
        if folders is not UNSET:
            field_dict["folders"] = folders
        if sections is not UNSET:
            field_dict["sections"] = sections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.board_assets import BoardAssets  # noqa: PLC0415
        from ..models.board_credit import BoardCredit  # noqa: PLC0415
        from ..models.board_folder import BoardFolder  # noqa: PLC0415
        from ..models.board_section import BoardSection  # noqa: PLC0415

        d = dict(src_dict)
        assets = BoardAssets.from_dict(d.pop("assets"))

        credit = BoardCredit.from_dict(d.pop("credit"))

        def _parse_folders(data: object) -> list[BoardFolder] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                folders_type_0 = []
                _folders_type_0 = data
                for folders_type_0_item_data in _folders_type_0:
                    folders_type_0_item = BoardFolder.from_dict(folders_type_0_item_data)

                    folders_type_0.append(folders_type_0_item)

                return folders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BoardFolder] | None | Unset, data)

        folders = _parse_folders(d.pop("folders", UNSET))

        def _parse_sections(data: object) -> list[BoardSection] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sections_type_0 = []
                _sections_type_0 = data
                for sections_type_0_item_data in _sections_type_0:
                    sections_type_0_item = BoardSection.from_dict(sections_type_0_item_data)

                    sections_type_0.append(sections_type_0_item)

                return sections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BoardSection] | None | Unset, data)

        sections = _parse_sections(d.pop("sections", UNSET))

        accounts_board = cls(
            assets=assets,
            credit=credit,
            folders=folders,
            sections=sections,
        )

        accounts_board.additional_properties = d
        return accounts_board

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
