import json
import re
from pathlib import Path
from typing import Any

import swatch

# out ディレクトリを作成
Path("out").mkdir(exist_ok=True)


def hex_to_rgb(hex_str: str) -> list[float]:
    hex_str = hex_str.lstrip("#")
    return [int(hex_str[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]


def camel_to_title(name: str) -> str:
    # Insert space before capital letters and title case the result
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1 \2", name)
    return re.sub("([a-z0-9])([A-Z])", r"\1 \2", s1).title()


def create_swatch(name: str, hex_color: str) -> dict[str, Any]:
    return {
        "name": camel_to_title(name),
        "type": "Process",
        "data": {
            "mode": "RGB",
            "values": hex_to_rgb(hex_color),
        },
    }


def main() -> None:
    with Path("assets/material-theme.json").open() as f:
        data = json.load(f)

    schemes = data["schemes"]

    # Define keys to ignore based on the original file analysis
    ignored_keys = {
        # "background",
        "primaryFixed",
        "onPrimaryFixed",
        "primaryFixedDim",
        "onPrimaryFixedVariant",
        "secondaryFixed",
        "onSecondaryFixed",
        "secondaryFixedDim",
        "onSecondaryFixedVariant",
        "tertiaryFixed",
        "onTertiaryFixed",
        "tertiaryFixedDim",
        "onTertiaryFixedVariant",
    }

    # Process Dark Scheme
    if "dark" in schemes:
        dark_swatches = []
        for key, value in schemes["dark"].items():
            if key not in ignored_keys:
                dark_swatches.append(create_swatch(key, value))

        swatch.write(dark_swatches, "out/dark.ase")
        print("Generated dark.ase")

    # Process Light Scheme
    if "light" in schemes:
        light_swatches = []
        for key, value in schemes["light"].items():
            if key not in ignored_keys:
                light_swatches.append(create_swatch(key, value))

        swatch.write(light_swatches, "out/light.ase")
        print("Generated light.ase")


if __name__ == "__main__":
    main()
