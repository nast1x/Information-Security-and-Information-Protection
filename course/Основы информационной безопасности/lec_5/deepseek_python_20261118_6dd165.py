from bs4 import BeautifulSoup

files = [
    "NS_ Криптографические механизмы безопасности_ 5. Криптографические механизмы безопасности.html",
    "NS_ Криптографические механизмы безопасности_ 5.1 Типы криптографических механизмов безопасности.html",
    "NS_ Криптографические механизмы безопасности_ 5.2 Криптография с симметричным ключом.html",
    "NS_ Криптографические механизмы безопасности_ 5.2.1 Виды алгоритмов симметричного шифрования.html",
    "NS_ Криптографические механизмы безопасности_ 5.2.2 Режимы работы блочных шифров.html",
    "NS_ Криптографические механизмы безопасности_ 5.2.3 Достоинства и недостатки криптографии с симметричным ключом.html",
    "NS_ Криптографические механизмы безопасности_ 5.2.4 Область применения криптографии с симметричным ключом.html",
    "NS_ Криптографические механизмы безопасности_ 5.3 Криптография с асимметричным ключом.html",
    "NS_ Криптографические механизмы безопасности_ 5.3.1 Принцип действия асимметричного шифрования.html",
    "NS_ Криптографические механизмы безопасности_ 5.3.2 Асимметричные алгоритмы.html",
    "NS_ Криптографические механизмы безопасности_ 5.3.3 Надежность асимметричного шифрования.html",
    "NS_ Криптографические механизмы безопасности_ 5.4 Хеш-функции.html",
    "NS_ Криптографические механизмы безопасности_ 5.4.1 Особенности хэш-функций.html",
    "NS_ Криптографические механизмы безопасности_ 5.4.2 Сферы применения хеширования.html",
    "NS_ Криптографические механизмы безопасности_ 5.4.3 Алгоритмы хэширования.html",
    "NS_ Криптографические механизмы безопасности_ 5.4.4 Код аутентификации сообщения.html",
    "NS_ Криптографические механизмы безопасности_ 5.5 Общее руководство по управлению ключами.html",
    "NS_ Криптографические механизмы безопасности_ 5.5.1 Типы ключей.html",
    "NS_ Криптографические механизмы безопасности_ 5.5.2 Использование ключей.html",
    "NS_ Криптографические механизмы безопасности_ 5.5.3 Период использования криптографического ключа (криптопериод).html",
    "NS_ Криптографические механизмы безопасности_ 5.5.4 Гарантии.html",
    "NS_ Криптографические механизмы безопасности_ 5.5.5 Компрометация ключей и другого ключевого материала.html",
    "NS_ Криптографические механизмы безопасности_ 5.5.6 Организация систем управления ключами.html",
    "NS_ Криптографические механизмы безопасности_ 5.6 Внедрение криптографии в корпоративных системах.html",
    "NS_ Криптографические механизмы безопасности_ 5.6.1 Практические области применения криптографии.html",
    "NS_ Криптографические механизмы безопасности_ 5.6.2 Организационные и технические требования к внедрению криптографи.html"
]

template = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Криптографические механизмы безопасности — Полный конспект</title>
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
<h1>Криптографические механизмы безопасности<br><small>Полный конспект лекции</small></h1>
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

for i, fname in enumerate(files, 1):
    with open(fname, encoding="utf-8") as fh:
        soup = BeautifulSoup(fh.read(), "html.parser")

    title = soup.select_one("#region-main h3").get_text(strip=True)
    body_div = soup.select_one("#region-main div.box.contents div.no-overflow") or soup.select_one("#region-main div[role=main]")

    for unwanted in body_div.select("form, .progress_bar, .branchbuttoncontainer"):
        unwanted.decompose()
    for tag in body_div.find_all(id=True):
        tag["id"] = f"p{i}_{tag['id']}"

    anchor = f"page{i}"
    toc_items.append(f'<li><a href="#{anchor}">{title}</a></li>')
    content_parts.append(f'<div class="page" id="{anchor}">\n<div class="page-title">{title}</div>\n{body_div.decode_contents()}\n</div>')
    print(f"✓ Обработан: {title}")

html = template.format(toc="\n".join(toc_items), content="\n".join(content_parts))
with open("combined_Crypto.html", "w", encoding="utf-8") as out:
    out.write(html)

print("\n🎉 Готово! Создан файл: combined_Crypto.html")