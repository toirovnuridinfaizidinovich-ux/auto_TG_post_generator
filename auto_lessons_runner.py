import time
from datetime import datetime

from gpt_oss_client import generate_lesson_post
from post_generator import generate_post
from telegram_sender import send_to_telegram
from lesson_state import load_current_lesson, save_current_lesson
from lessons_plan import LESSONS


DELAY_SECONDS = 60 * 60 * 24  # 24 часа; для теста можно поставить, например, 60


def generate_smart_lesson():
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

    return text, source, lesson_number


def run_once():
    print("=== Генерация урока для @nuridin_floatingcloud ===")
    post, src, lesson_number = generate_smart_lesson()
    print(f"[Урок {lesson_number}/100] [Источник: {src}]")
    print(post)
    print("\nДлина:", len(post), "символов")
    print("Сгенерировано:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    result = send_to_telegram(post)
    if result:
        print("✅ Урок отправлен в Telegram")
    else:
        print("⚠️ Урок НЕ отправлен (проблема с сетью), но текст есть выше — скопируй его вручную.")

    save_current_lesson(lesson_number + 1)
    print(f"Следующий урок будет номер {lesson_number + 1}")


if __name__ == "__main__":
    while True:
        run_once()
        print(f"Ждём {DELAY_SECONDS} секунд до следующего урока...")
        time.sleep(DELAY_SECONDS)