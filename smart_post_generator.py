from datetime import datetime

from gpt_oss_client import generate_lesson_post, generate_image_prompt
import gpt_oss_client
print("gpt_oss_client loaded from:", gpt_oss_client.__file__)
from post_generator import generate_post
from telegram_sender import send_to_telegram
from lesson_state import load_current_lesson, save_current_lesson
from lessons_plan import LESSONS
from lesson_logger import log_lesson
from image_generator import generate_image

def smart_trim(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text

    cut = text[:max_len]

    for sep in [".", "!", "?"]:
        idx = cut.rfind(sep)
        if idx != -1 and idx > max_len * 0.6:
            return cut[:idx + 1].strip()

    idx = cut.rfind(" ")
    if idx != -1 and idx > max_len * 0.6:
        return cut[:idx].strip()

    return cut.strip()


def generate_smart_post():
    lesson_number = load_current_lesson()
    topic = LESSONS.get(lesson_number, "Связующая тема ML (повторение пройденного)")

    try:
        text = generate_lesson_post(lesson_number, topic)
        source = "gpt-oss"
        if not text or len(text) < 200:
            raise ValueError("Слишком короткий ответ от gpt-oss")
    except Exception as e:
        print("⚠️ Не удалось получить пост от gpt-oss, используем шаблон. Ошибка:", e)
        text = generate_post()
        source = "template"

    # ограничиваем длину поста под caption
    MAX_LEN = 950
    text = smart_trim(text, MAX_LEN)

    return text, source, lesson_number


if __name__ == "__main__":
    print("=== Генерация поста ===")

    try:
        print("1) Генерируем текст...")
        post, src, lesson_number = generate_smart_post()
        print(f"[Источник: {src}]")
        print("Текст сгенерирован, длина:", len(post))

        print("2) Генерируем промпт для картинки...")
        image_prompt = generate_image_prompt(post)
        print("Промпт:", image_prompt)

        print("3) Логируем урок...")
        log_lesson(lesson_number, src, post, image_prompt)
        print("Лог записан.")

        print("4) Генерируем изображение...")
        image_path = generate_image(image_prompt, f"lesson_{lesson_number}.png")
        print("Картинка сохранена в:", image_path)

        print("5) Отправляем в Телеграм одним сообщением...")
        send_to_telegram(post, image_path=image_path)
        print("Отправлено.")

        print("6) Обновляем номер урока...")
        if lesson_number < 100:
            save_current_lesson(lesson_number + 1)
        else:
            save_current_lesson(100)
        print("Готово, следующий урок:", lesson_number + 1)

    except Exception as e:
        print("ОШИБКА во время работы скрипта:", repr(e))
