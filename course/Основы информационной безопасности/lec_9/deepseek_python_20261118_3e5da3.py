from bs4 import BeautifulSoup

files = [
    "NS_ Технологии удалённого доступа_ 9. Технологии удалённого доступа.html",
    "NS_ Технологии удаленного доступа_ 9.1 Архитектуры удаленного доступа.html",
    "NS_ Технологии удаленного доступа_ 9.2 Протокол GRE.html",
    "NS_ Технологии удаленного доступа_ 9.3 Протоколы туннелирования на основе PPP.html",
    "NS_ Технологии удаленного доступа_ 9.4 Протокол L2TP.html",
    "NS_ Технологии удаленного доступа_ 9.5.1 Компоненты IPSec.html",
    "NS_ Технологии удаленного доступа_ 9.5.2 Протокол Encapsulating Security Payload (ESP).html",
    "NS_ Технологии удаленного доступа_ 9.5.3 Протокол Internet Key Exchange (IKE).html",
    "NS_ Технологии удаленного доступа_ 9.5.3.1 Протокол IKEv1.html",
    "NS_ Технологии удаленного доступа_ 9.5.4 Использование NAT в протоколе IPSec.html",
    "NS_ Технологии удаленного доступа_ 9.5.5 Определение жизнеспособности IPSec-соединения.html",
    "NS_ Технологии удаленного доступа_ 9.6 Протокол WireGuard.html",
    "NS_ Технологии удаленного доступа_ 9.6.1 Реализация в различных операционных системах.html",
    "NS_ Технологии удаленного доступа_ 9.6.2 Основные понятия и термины.html",
    "NS_ Технологии удаленного доступа_ 9.6.3 Криптографическая маршрутизация (Cryptokey Routing).html",
    "NS_ Технологии удаленного доступа_ 9.6.4 Криптографический стек.html",
    "NS_ Технологии удаленного доступа_ 9.6.5 Установление соединения и обмен ключами.html",
    "NS_ Технологии удаленного доступа_ 9.6.5.1 Стандартное рукопожатие.html",
    "NS_ Технологии удаленного доступа_ 9.6.5.2 Рукопожатие с активированной DoS-защитой.html",
    "NS_ Технологии удаленного доступа_ 9.6.5.3 Использование предварительно установленного ключа (PSK).html",
    "NS_ Технологии удаленного доступа_ 9.6.6 Передача данных.html",
    "NS_ Технологии удаленного доступа_ 9.6.7 Смена ключей (Key Rotation).html",
    "NS_ Технологии удаленного доступа_ 9.6.8 Поддержание активности соединения (Keepalive).html",
    "NS_ Технологии удаленного доступа_ 9.6.9 Механизм NAT Traversal в WireGuard.html",
    "NS_ Технологии удаленного доступа_ 9.7 Протоколы SSL_TLS.html",
    "NS_ Технологии удаленного доступа_ 9.7.1 Архитектура SSL_TLS.html",
    "NS_ Технологии удаленного доступа_ 9.7.2 Основные отличия TLS 1.2 и TLS 1.3.html",
    "NS_ Технологии удаленного доступа_ 9.7.3 Протокол Change Cipher Spec.html",
    "NS_ Технологии удаленного доступа_ 9.7.4 Протокол Alert.html",
    "NS_ Технологии удаленного доступа_ 9.7.5 Сертификаты X.509.html",
    "NS_ Технологии удаленного доступа_ 9.7.6 Протокол Handshake в TLS 1.2.html",
    "NS_ Технологии удаленного доступа_ 9.7.7 Протокол Handshake в TLS 1.3.html",
    "NS_ Технологии удаленного доступа_ 9.7.8 Протокол Record.html",
    "NS_ Технологии удаленного доступа_ 9.7.9 Использование SSL_TLS для удалённого доступа (VPN).html",
    "NS_ Технологии удаленного доступа_ 9.8 Технологии удаленного доступа для мобильных устройств.html",
    "NS_ Технологии удаленного доступа_ 9.8.1 Особенности реализации VPN на мобильных платформах.html",
    "NS_ Технологии удаленного доступа_ 9.8.2 Протоколы VPN для мобильных устройств.html",
    "NS_ Технологии удаленного доступа_ 9.8.3 Интеграция с системами управления мобильными устройствами (MDM_EMM).html",
    "NS_ Технологии удаленного доступа_ 9.9 Zero Trust Network Access (ZTNA).html",
    "NS_ Технологии удаленного доступа_ 9.9.1 Отличия ZTNA от классического VPN-подключения.html",
    "NS_ Технологии удаленного доступа_ 9.9.2 Логические компоненты архитектуры ZTNA.html",
    "NS_ Технологии удаленного доступа_ 9.9.3 Модели развертывания ZTNA.html",
    "NS_ Технологии удаленного доступа_ 9.9.4 Проверка устройств и контекстная информация.html",
    "NS_ Технологии удаленного доступа_ 9.9.5 Преимущества ZTNA с точки зрения безопасности.html"
]

template = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Технологии удалённого доступа — Полный конспект</title>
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
<h1>Технологии удалённого доступа<br><small>Полный конспект лекции</small></h1>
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
with open("combined_RemoteAccess.html", "w", encoding="utf-8") as out:
    out.write(html)

print("\n🎉 Готово! Создан файл: combined_RemoteAccess.html")