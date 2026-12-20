#!/usr/bin/env python3
"""
Объединяет страницы review тестов Moodle (HTML) в один файл с ответами.

Структура на диске:
    .
    ├── test_1/
    │   └── Тест «Понятие информационной безопасности».html
    ├── test_2/
    │   └── Тест «Авторизация».html
    └── ...

Использование:
    python combine_answers.py            # по умолчанию HTML
    python combine_answers.py markdown   # или .md
"""

import sys
import re
from pathlib import Path
from bs4 import BeautifulSoup


def parse_test_file(filepath: Path):
    """Извлекает вопросы и правильные ответы из HTML-файла review Moodle."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    questions = []
    for q_div in soup.select("div.que"):
        # номер вопроса
        qno_el = q_div.select_one("h3.no .qno")
        qnum = qno_el.get_text(strip=True) if qno_el else "?"

        # текст вопроса
        qtext_el = q_div.select_one(".qtext")
        qtext = qtext_el.get_text(separator=" ", strip=True) if qtext_el else ""

        is_multi = False
        answers = []
        for ans_div in q_div.select(".answer > div"):
            input_el = ans_div.find("input")
            label_el = ans_div.find("label")
            if not input_el or not label_el:
                continue

            if input_el.get("type") == "checkbox":
                is_multi = True

            # убираем пустой <span class="answernumber"></span>
            for span in label_el.select(".answernumber"):
                span.decompose()

            answers.append({
                "text": label_el.get_text(strip=True),
                "correct": input_el.has_attr("checked"),
            })

        if answers:
            questions.append({
                "num": qnum,
                "text": qtext,
                "is_multiple": is_multi,
                "answers": answers,
            })
    return questions


def to_markdown(all_tests):
    out = ["# Объединённые ответы на тесты\n"]
    for test_name, questions in all_tests:
        out.append(f"## {test_name}\n")
        for q in questions:
            kind = " *(множественный выбор)*" if q["is_multiple"] else ""
            out.append(f'**Вопрос {q["num"]}. {q["text"]}**{kind}\n')
            for a in q["answers"]:
                mark = "✅" if a["correct"] else "⬜"
                out.append(f'- {mark} {a["text"]}')
            out.append("")
    return "\n".join(out)


def to_html(all_tests):
    lines = [
        '<!DOCTYPE html>',
        '<html lang="ru"><head><meta charset="utf-8">',
        "<title>Объединённые ответы на тесты</title>",
        "<style>",
        "body{font-family:'Open Sans',Arial,sans-serif;max-width:1000px;"
        "margin:20px auto;padding:20px;line-height:1.5;color:#222;background:#fff}",
        "h1{color:#009688;border-bottom:2px solid #009688;padding-bottom:10px}",
        "h2{color:#00695c;margin-top:40px;border-bottom:1px solid #ccc;padding-bottom:5px}",
        ".question{margin-bottom:18px;padding:12px;border-left:4px solid #009688;"
        "background:#f8f9fa;border-radius:4px}",
        ".qtext{font-weight:bold;margin-bottom:8px}",
        ".badge{display:inline-block;padding:1px 8px;border-radius:3px;"
        "background:#e0e0e0;font-size:0.75em;font-weight:normal;"
        "margin-left:8px;vertical-align:middle}",
        ".answer{padding:4px 8px;margin:2px 0;border-radius:3px}",
        ".correct{background:#c8e6c9;font-weight:bold}",
        ".wrong{color:#555}",
        "</style></head><body>",
        "<h1>Объединённые ответы на тесты</h1>",
    ]
    for test_name, questions in all_tests:
        lines.append(f"<h2>{test_name}</h2>")
        for q in questions:
            kind = "множественный выбор" if q["is_multiple"] else "один ответ"
            lines.append('<div class="question">')
            lines.append(
                f'<div class="qtext">Вопрос {q["num"]}. {q["text"]}'
                f'<span class="badge">{kind}</span></div>'
            )
            for a in q["answers"]:
                cls = "correct" if a["correct"] else "wrong"
                mark = "✓" if a["correct"] else "○"
                lines.append(f'<div class="answer {cls}">{mark} {a["text"]}</div>')
            lines.append("</div>")
    lines.append("</body></html>")
    return "\n".join(lines)


def natural_key(path: Path):
    """Ключ для сортировки: test_2 < test_10."""
    parts = re.split(r'(\d+)', path.name)
    return [int(p) if p.isdigit() else p.lower() for p in parts]


def main():
    base = Path(__file__).parent.resolve()
    output_format = (sys.argv[1] if len(sys.argv) > 1 else "html").lower()

    all_tests = []

    # Сортируем папки в естественном порядке: test_1, test_2, ..., test_10
    folders = sorted(
        [d for d in base.iterdir() if d.is_dir()],
        key=natural_key,
    )

    for folder in folders:
        html_files = sorted(folder.glob("*.html"))
        if not html_files:
            continue
        # В папке обычно один файл, но если несколько — берём все по порядку
        for html_file in html_files:
            try:
                questions = parse_test_file(html_file)
            except Exception as e:
                print(f"[!] Ошибка в {html_file}: {e}", file=sys.stderr)
                continue
            if questions:
                # имя теста = имя папки (test_1, test_2, ...) + название файла
                test_name = f"{folder.name} — {html_file.stem}"
                all_tests.append((test_name, questions))
                print(f"[+] {html_file.relative_to(base)} — {len(questions)} вопросов")

    if not all_tests:
        print("Не найдено ни одного файла с тестами.", file=sys.stderr)
        return

    if output_format in ("markdown", "md"):
        content = to_markdown(all_tests)
        out_file = base / "combined_answers.md"
    else:
        content = to_html(all_tests)
        out_file = base / "combined_answers.html"

    out_file.write_text(content, encoding="utf-8")
    total_q = sum(len(q) for _, q in all_tests)
    print(f"\nГотово: {out_file}")
    print(f"Тестов: {len(all_tests)}, вопросов: {total_q}")

if __name__ == "__main__":
    main()