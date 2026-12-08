import random
import sys
from typing import Any
import shutil
from config_parser import parse_config
from display.ascii_display import display_maze
from maze_writer import grid_to_hex, write_maze
from mazegen.generator import MazeGenerator


def save_maze(
    generator: MazeGenerator,
    path: str,
    output_file: str,
) -> None:
    """Save the maze to the output file."""
    maze_text: str = grid_to_hex(
        generator.grid,
        generator.width,
        generator.height,
    )

    write_maze(
        maze_text,
        output_file,
        generator.entry,
        generator.exit,
        path,
    )


def create_maze(
    config: dict[str, Any],
    seed: int | None,
) -> tuple[MazeGenerator, str]:
    """Create a maze and return it with its shortest path."""
    generator: MazeGenerator = MazeGenerator(
        width=config["WIDTH"],
        height=config["HEIGHT"],
        entry=config["ENTRY"],
        exit=config["EXIT"],
        perfect=config["PERFECT"],
        seed=seed,
    )

    generator.generate()
    path: str = generator.find_shortest_path()

    return generator, path


def terminal_is_large_enough(
    width: int,
    height: int,
) -> bool:
    """Check whether the maze fits inside the terminal."""
    terminal_width, terminal_height = shutil.get_terminal_size()

    required_width = width * 4 + 1
    required_height = height * 2 + 7

    return (
        required_width <= terminal_width
        and required_height <= terminal_height
        )


def main() -> None:
    """Run the maze program."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        return

    config: dict[str, Any] | None = parse_config(sys.argv[1])
    if config is None:
        return

    show_path: bool = True

    colors: list[str] = [
        "white",
        "red",
        "green",
        "blue",
        "yellow",
        "cyan",
    ]

    color_index: int = 0

    base_seed = config.get("SEED")

    sequence_random = random.Random(base_seed)

    first_seed = sequence_random.randint(
        0,
        2**31 - 1,
    )

    generator, path = create_maze(
        config,
        first_seed,
    )

    save_maze(
        generator,
        path,
        config["OUTPUT_FILE"],
    )

    while True:
        if not terminal_is_large_enough(
            generator.width,
            generator.height,
        ):
            print("The terminal is too small")
            return

        display_maze(
            generator.grid,
            generator.width,
            generator.height,
            generator.entry,
            generator.exit,
            path,
            show_path,
            colors[color_index],
        )

        print()
        print("P - Show/Hide path")
        print("R - Regenerate maze")
        print("C - Change wall color")
        print("Q - Quit")

        try:
            choice: str = input("> ").strip().lower()

            if choice == "p":
                show_path = not show_path

            elif choice == "r":
                new_seed = sequence_random.randint(
                    0,
                    2**31 - 1,
                )

                generator, path = create_maze(
                    config,
                    new_seed,
                )

                save_maze(
                    generator,
                    path,
                    config["OUTPUT_FILE"],
                )

            elif choice == "c":
                color_index += 1

                if color_index == len(colors):
                    color_index = 0

            elif choice == "q":
                break

            else:
                print("Invalid option")
        except KeyboardInterrupt:
            print("Invalid option\n")
            continue
        except EOFError:
            print("Invalid option\n")
            continue
        except Exception:
            print("Invalid option\n")
            continue


if __name__ == "__main__":
    main()
