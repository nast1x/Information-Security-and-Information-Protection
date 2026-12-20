import os
import re
from bs4 import BeautifulSoup

# УКАЖИТЕ ЗДЕСЬ ТОЛЬКО НАЗВАНИЕ ЛЕКЦИИ (как оно начинается в именах файлов после "NS_ ")
# Например: "Межсетевые экраны", "Технологии удаленного доступа", "Авторизация" и т.д.
LECTURE_PREFIX = "Современные подходы к безопасности корпоративных сетей" 

# Имя итогового файла
OUTPUT_FILE = "combined_lecture.html"

def natural_sort_key(s):
    """Функция для правильной сортировки (чтобы 9.2 шло перед 9.10)"""
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]

# Ищем все HTML файлы в текущей папке, которые начинаются с "NS_ {LECTURE_PREFIX}_"
prefix = f"NS_ {LECTURE_PREFIX}_"
found_files = [f for f in os.listdir('.') if f.startswith(prefix) and f.endswith('.html')]

# Сортируем файлы в правильном порядке
found_files.sort(key=natural_sort_key)

print(f"Найдено файлов: {len(found_files)}")
for f in found_files:
    print(f" - {f}")

if not found_files:
    print("❌ Файлы не найдены. Проверьте LECTURE_PREFIX.")
    exit()

template = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Конспект — {{title}}</title>
<style>
  body {{ font-family: 'Open Sans', Arial, sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; line-height: 1.6; color: #222; background: #fff; }}
  h1 {{ color: #009688; text-align: center; margin-bottom: 30px; }}
  h2 {{ color: #009688; border-bottom: 2px solid #009688; padding-bottom: 6px; margin-top: 40px; }}
  h3 {{ color: #00695c; margin-top: 30px; }}
  h4 {{ color: #004d40; margin-top: 25px; }}
  table {{ border-collapse: collapse; margin: 15px 0; width: 100%; }}
  td, th {{ border: 1px solid #bbb; padding: 8px 12px; vertical-align: top; }}
  th {{ background-color: #f0f0f0; }}
  img {{ max-width: 100%; height: auto; display: block; margin: 10px auto; }}
  .toc {{ background: #f8f9fa; padding: 20px 30px; border-radius: 8px; border: 1px solid #e9ecef; margin-bottom: 40px; }}
  .toc ul {{ list-style-type: none; padding-left: 0; }}
  .toc li {{ margin-bottom: 8px; }}
  .toc a {{ color: #00796b; text-decoration: none; font-weight: 500; }}
  .toc a:hover {{ text-decoration: underline; color: #004d40; }}
  .page {{ margin-bottom: 60px; padding-top: 20px; border-bottom: 1px dashed #ccc; }}
  .page-title {{ font-size: 1.8em; color: #00695c; margin: 0 0 20px 0; font-weight: bold; }}
  .no-overflow {{ overflow: visible !important; }}
</style>
</head>
<body>
<h1>{{title}}<br><small>Полный конспект лекции</small></h1>
<div class="toc">
<h2 style="margin-top:0; border:none;">Содержание</h2>
<ul>
{toc}
</ul>
</div>
{content}
</body>
</html>
"""

toc_items, content_parts = [], []

for i, fname in enumerate(found_files, 1):
    with open(fname, encoding="utf-8") as fh:
        soup = BeautifulSoup(fh.read(), "html.parser")

    # Извлекаем заголовок
    title_tag = soup.select_one("#region-main h3")
    title = title_tag.get_text(strip=True) if title_tag else f"Раздел {i}"

    # Извлекаем контент
    body_div = soup.select_one("#region-main div.box.contents div.no-overflow") or soup.select_one("#region-main div[role=main]")

    # Чистим лишнее
    for unwanted in body_div.select("form, .progress_bar, .branchbuttoncontainer"):
        unwanted.decompose()
    for tag in body_div.find_all(id=True):
        tag["id"] = f"p{i}_{tag['id']}"

    anchor = f"page{i}"
    toc_items.append(f'<li><a href="#{anchor}">{title}</a></li>')
    content_parts.append(f'<div class="page" id="{anchor}">\n<div class="page-title">{title}</div>\n{body_div.decode_contents()}\n</div>')
    print(f"✓ Обработан: {title}")

# Собираем финальный HTML. Так как в шаблоне есть CSS со скобками, используем replace вместо format
html = template.replace("{title}", LECTURE_PREFIX).replace("{toc}", "\n".join(toc_items)).replace("{content}", "\n".join(content_parts))

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    out.write(html)

print(f"\n🎉 Готово! Создан файл: {OUTPUT_FILE}")