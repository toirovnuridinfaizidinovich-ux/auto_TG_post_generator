import random
from datetime import datetime
from blocks import HOOKS, FACTS, INTERACTIVE, LINKS, CTA

def generate_post():
    hook = random.choice(HOOKS)
    facts = random.sample(FACTS, k=3)
    interactive = random.choice(INTERACTIVE)
    link = random.choice(LINKS)
    cta = random.choice(CTA)

    lines = []

    lines.append(f"🚀 {hook}")
    lines.append("")

    for i, fact in enumerate(facts, start=1):
        lines.append(f"{i}) {fact}")
    lines.append("")

    lines.append(f"❓ {interactive}")
    lines.append("")

    lines.append(f"🔗 {link}")
    lines.append("")

    lines.append(f"👉 {cta}")

    post_text = "\n".join(lines)
    return post_text

if __name__ == "__main__":
    print("=== Генерация поста для @nuridin_floatingcloud ===")
    post = generate_post()
    print(post)
    print("\n=== Длина поста:", len(post), "символов ===")
    print("Сгенерировано:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
