import os
from bs4 import BeautifulSoup

files = [
    "NS_ Понятие информационной безопасности_ 1. Понятие информационной безопасности.html",
    "NS_ Понятие информационной безопасности_ 1.1 Модель информационной безопасности.html",
    "NS_ Понятие информационной безопасности_ 1.2 Сетевые атаки.html",
    "NS_ Понятие информационной безопасности_ 1.2.1 Типы атак.html",
    "NS_ Понятие информационной безопасности_ 1.2.2 Пассивная атака.html",
    "NS_ Понятие информационной безопасности_ 1.2.3 Активная атака.html",
    "NS_ Понятие информационной безопасности_ 1.3 Оценка и обработка рисков.html",
    "NS_ Понятие информационной безопасности_ 1.3.1 Модель нарушителя информационной безопасности.html",
    "NS_ Понятие информационной безопасности_ 1.4 Менеджмент инцидентов информационной безопасности.html",
    "NS_ Понятие информационной безопасности_ 1.5 Оборона в глубину.html",
    "NS_ Понятие информационной безопасности_ 1.6 Архитектура Zero Trust.html",
    "NS_ Понятие информационной безопасности_ 1.7 Киберугрозы и тенденции в защите.html",
    "NS_ Понятие информационной безопасности_ 1.7.1 Современные типы киберугроз.html",
    "NS_ Понятие информационной безопасности_ 1.7.1.1 Целевые атаки.html",
    "NS_ Понятие информационной безопасности_ 1.7.1.2 Программы-вымогатели.html",
    "NS_ Понятие информационной безопасности_ 1.7.1.3 Угрозы для цепочки поставок.html",
    "NS_ Понятие информационной безопасности_ 1.7.1.4 Угрозы, связанные с искусственным интеллектом.html",
    "NS_ Понятие информационной безопасности_ 1.7.2 Тенденции в защите от киберугроз.html",
    "NS_ Понятие информационной безопасности_ 1.8 Российская нормативная база в области информационных технологий.html",
    "NS_ Понятие информационной безопасности_ 1.8.1 ФСТЭК России_ угрозы, меры защиты и требования к КИИ, ИСПДн.html",
    "NS_ Понятие информационной безопасности_ 1.8.2 ФСБ России_ криптография, ГосСОПКА и лицензирование.html",
    "NS_ Понятие информационной безопасности_ 1.8.3 Банк России_ стандарты для финансового сектора.html",
    "NS_ Понятие информационной безопасности_ 1.8.4 Роскомнадзор и персональные данные.html"
]

# Обратите внимание на двойные фигурные скобки {{ и }} в блоке <style>
template = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Понятие информационной безопасности — Полный конспект</title>
<style>
  body {{ font-family: 'Open Sans', Arial, sans-serif; max-width: 1000px;
         margin: 0 auto; padding: 20px; line-height: 1.6; color: #222; background: #fff; }}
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
  .page:last-child {{ border-bottom: none; }}
  .page-title {{ font-size: 1.8em; color: #00695c; margin: 0 0 20px 0; font-weight: bold; }}
  .no-overflow {{ overflow: visible !important; }}
</style>
</head>
<body>
<h1>Понятие информационной безопасности<br><small>Полный конспект лекции</small></h1>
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

toc_items = []
content_parts = []

for i, fname in enumerate(files, 1):
    if not os.path.exists(fname):
        print(f"⚠ ВНИМАНИЕ: Файл не найден -> {fname}")
        continue

    with open(fname, encoding="utf-8") as fh:
        soup = BeautifulSoup(fh.read(), "html.parser")

    h3 = soup.select_one("#region-main h3")
    title = h3.get_text(strip=True) if h3 else f"Раздел {i}"

    body_div = soup.select_one("#region-main div.box.contents div.no-overflow")
    if not body_div:
        body_div = soup.select_one("#region-main div[role=main]")
    
    if not body_div:
        print(f"⚠ Не найден контент в {fname}")
        continue

    for unwanted in body_div.select("form, .progress_bar, .branchbuttoncontainer"):
        unwanted.decompose()

    for tag in body_div.find_all(id=True):
        tag["id"] = f"p{i}_{tag['id']}"

    anchor = f"page{i}"
    toc_items.append(f'<li><a href="#{anchor}">{title}</a></li>')
    
    content_parts.append(
        f'<div class="page" id="{anchor}">\n'
        f'<div class="page-title">{title}</div>\n'
        f'{body_div.decode_contents()}\n</div>'
    )
    print(f"✓ Обработан: {title}")

html = template.format(toc="\n".join(toc_items), content="\n".join(content_parts))

with open("combined_IB.html", "w", encoding="utf-8") as out:
    out.write(html)

print("\n🎉 Готово! Создан файл: combined_IB.html")