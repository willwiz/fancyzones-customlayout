# /// script
# requires-python = ">=3.8"
# dependencies = []
# license = "MIT"
# ///
import json
from itertools import batched, pairwise
from typing import Literal, TypedDict

FancyZoneZone = TypedDict(
    "FancyZoneZone",
    {
        "rows": int,
        "columns": int,
        "rows-percentage": list[int],
        "columns-percentage": list[int],
        "cell-child-map": list[list[int]],
        "show-spacing": bool,
        "spacing": int,
        "sensitivity-radius": int,
    },
    total=True,
)


class FancyZoneLayout(TypedDict):
    uuid: str
    name: str
    type: Literal["grid"]
    info: FancyZoneZone


def divide_evenly(total: int, parts: int) -> list[int]:
    base_i = total // parts
    remainder = total % parts
    rams = [(i * remainder) // parts for i in range(parts + 1)]
    return [base_i + j - i for i, j in pairwise(rams)]


def create_fancyzone_grid_layout(
    uuid: str,
    name: str,
    nrows: int,
    ncols: int,
    spacing: int,
) -> FancyZoneLayout:
    ngrid = nrows * ncols
    id_map = [list(i) for i in batched(range(ngrid), ncols, strict=True)]
    return {
        "uuid": uuid,
        "name": name,
        "type": "grid",
        "info": {
            "rows": nrows,
            "columns": ncols,
            "rows-percentage": divide_evenly(10000, nrows),
            "columns-percentage": divide_evenly(10000, ncols),
            "cell-child-map": id_map,
            "show-spacing": True,
            "spacing": spacing,
            "sensitivity-radius": spacing + 10,
        },
    }


if __name__ == "__main__":
    layout = create_fancyzone_grid_layout(
        uuid="{11111111-1111-1111-1111-111111111111}",
        name="10x6Grid",
        ncols=10,
        nrows=6,
        spacing=15,
    )
    print(json.dumps(layout, indent=2))
