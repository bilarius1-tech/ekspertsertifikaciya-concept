#!/usr/bin/env python3
"""Сравнить обязательные href с главной концепта."""
from __future__ import annotations

from pathlib import Path
from urllib.parse import unquote, urljoin
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
soup = BeautifulSoup(HTML, "lxml")

BASE = "https://экспертсертификация.рф"

# Ссылки, которые обязаны присутствовать на новой странице (абсолютные или как есть)
REQUIRED = [
    "https://экспертсертификация.рф/новости",
    "tel:+79054048085",
    "https://экспертсертификация.рф/сертификаты_декларации#n-cea0b7de-37a6-4c83-8fe0-19aa0ea856c7",
    "https://экспертсертификация.рф/бады",
    "https://экспертсертификация.рф/сертификация_одежды",
    "https://экспертсертификация.рф/декларация_на_косметику",
    "https://экспертсертификация.рф/сертификация_косметики",
    "https://экспертсертификация.рф/бытовая_химия",
    "https://экспертсертификация.рф/sertifikat",
    "https://экспертсертификация.рф/deklaraciya",
    "https://экспертсертификация.рф/sgr",
    "https://экспертсертификация.рф/otkaznoe",
    "https://экспертсертификация.рф/dobrovolnyi_sertificat",
    "https://экспертсертификация.рф/technicheskie_dokymenty",
    "mailto:sert@sertika.ru",
    "mailto:mail@экспертсертификация.рф",
    "http://RA.RU",
    "https://pub.fsa.gov.ru/rds/declaration",
    "https://pub.fsa.gov.ru/rss/certificate",
    "https://portal.eaeunion.org/sites/commonprocesses/ru-ru/Pages/ConformityDocsRegistryDetails.aspx",
    "https://tsouz.belgiss.by/",
    "https://eokno.gov.kz/public-register/register-ktrm.xhtml",
    "http://swis.trade.kg/Registry/CertificateOfConformity",
    "https://nsi.eaeunion.org/portal/1995?searchText=&date=2026-01-14",
    "https://fp.crc.ru/evrazes/?oper=s&type=max&text_prodnm=&text_ff_firm=&text_firmget=&text_firmmade=&text_usearea=&text_gighark=&text_n_state=&text_n_org=&text_n_otdel=&text_n_okp=&text_n_type=%C5&text_n_currnumb=&text_n_char=&text_n_year=&text_serialnumb=",
    "https://wa.me/79054048085?text=",
    "https://t.me/sertekspert",
    "https://vk.com/sert_expert",
    "https://max.ru/channel_sert",
    "https://экспертсертификация.рф/politika",
]

# Якоря новой страницы вместо старых /#n-...
REQUIRED_HASHES = ["#top", "#services", "#about", "#contacts"]


def norm(href: str) -> str:
    href = (href or "").strip()
    href = href.replace("&amp;", "&")
    return unquote(href)


found = [norm(a.get("href") or "") for a in soup.find_all("a")]

missing = []
for req in REQUIRED:
    nreq = norm(req)
    ok = any(norm(h) == nreq for h in found)
    if not ok:
        missing.append(req)

missing_hash = [h for h in REQUIRED_HASHES if h not in found]

print(f"Анкоров на странице: {len(found)}")
print(f"Уникальных href: {len(set(found))}")
if missing or missing_hash:
    print("ОШИБКА: не найдены:")
    for m in missing + missing_hash:
        print(" -", m)
    raise SystemExit(1)

print("Все обязательные ссылки из docs/links.md присутствуют.")

# Картинки
broken = []
for img in soup.find_all("img"):
    src = img.get("src") or ""
    if src.startswith("http"):
        continue
    path = ROOT / src
    if not path.is_file():
        broken.append(src)
if broken:
    print("Битые картинки:")
    for b in broken:
        print(" -", b)
    raise SystemExit(2)
print(f"Локальные изображения на месте: {len(list(soup.find_all('img')))}")
