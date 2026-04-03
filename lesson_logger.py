from datetime import datetime

LOG_FILE = "lessons_log.txt"


def log_lesson(lesson_number: int, source: str, text: str, image_prompt: str | None = None) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    length = len(text)

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write("=== Урок {}/100 ===\n".format(lesson_number))
        f.write(f"Дата: {now}\n")
        f.write(f"Источник: {source}\n")
        f.write(f"Длина: {length} символов\n")
        if image_prompt is not None:
            f.write(f"Промпт для картинки: {image_prompt}\n")
        f.write("Текст:\n")
        f.write(text)
        f.write("\n\n")
