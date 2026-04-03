def load_current_lesson() -> int:
    try:
        with open("lesson_state.txt", "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except FileNotFoundError:
        return 1


def save_current_lesson(n: int) -> None:
    with open("lesson_state.txt", "w", encoding="utf-8") as f:
        f.write(str(n))