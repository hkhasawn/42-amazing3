from typing import Any


def parse_bool(value: str) -> bool:
    """Convert a string value to boolean."""
    value = value.strip().lower()

    if value == "true":
        return True

    if value == "false":
        return False

    raise ValueError("PERFECT must be True or False")


def parse_position(value: str) -> tuple[int, int]:
    """Convert x,y text to coordinates."""
    parts = value.split(",")

    if len(parts) != 2:
        raise ValueError("Coordinates must use x,y format")

    try:
        x = int(parts[0].strip())
        y = int(parts[1].strip())
    except ValueError:
        raise ValueError("Coordinates must contain integers")

    return x, y


def parse_integer(
    value: str,
    key: str,
) -> int:
    """Convert a configuration value to integer."""
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{key} must be an integer")


def parse_config(filename: str) -> dict[str, Any] | None:
    """Read and validate the configuration file."""
    try:
        config: dict[str, Any] = {}

        required_keys = {
            "WIDTH",
            "HEIGHT",
            "ENTRY",
            "EXIT",
            "OUTPUT_FILE",
            "PERFECT",
        }

        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                if "=" not in line:
                    raise ValueError(f"Invalid configuration line: {line}")

                key, value = line.split("=", 1)

                key = key.strip().upper()
                value = value.strip()

                if key in config:
                    raise ValueError(
                        f"Duplicate configuration key: {key}"
                    )

                if key == "WIDTH":
                    config[key] = parse_integer(
                        value,
                        key,
                    )

                elif key == "HEIGHT":
                    config[key] = parse_integer(
                        value,
                        key,
                    )

                elif key == "ENTRY":
                    config[key] = parse_position(value)

                elif key == "EXIT":
                    config[key] = parse_position(value)

                elif key == "OUTPUT_FILE":
                    config[key] = value

                elif key == "PERFECT":
                    config[key] = parse_bool(value)

                elif key == "SEED":
                    config[key] = parse_integer(
                        value,
                        key,
                    )

                else:
                    raise ValueError(f"Unknown configuration key: {key}")

        missing = required_keys - config.keys()

        if missing:
            raise ValueError(
                "Missing configuration keys: " + ", ".join(sorted(missing))
            )

        width = config["WIDTH"]
        height = config["HEIGHT"]
        entry = config["ENTRY"]
        exit_pos = config["EXIT"]

        if width <= 0 or height <= 0:
            raise ValueError("WIDTH and HEIGHT must be greater than 0")

        if not config["PERFECT"]:
            if width < 3 or height < 3:
                raise ValueError("Maze is too small for PERFECT=False mode")

        if not (0 <= entry[0] < width and 0 <= entry[1] < height):
            raise ValueError("ENTRY is outside the maze")

        if not (0 <= exit_pos[0] < width and 0 <= exit_pos[1] < height):
            raise ValueError("EXIT is outside the maze")

        if entry == exit_pos:
            raise ValueError("ENTRY and EXIT must be different")

        return config

    except FileNotFoundError:
        print(f"Error: Configuration file not found: {filename}")
        return None

    except PermissionError:
        print(f"Error: Permission denied: {filename}")
        return None

    except ValueError as error:
        print(f"Error: {error}")
        return None
