"""Render the teacher directory using only the Python standard library."""
from html import escape
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist"
TEMPLATES = ROOT / "templates"


def load(path):
    return json.loads(path.read_text())


def render(template, values):
    return re.sub(r"\{\{(\w+)\}\}", lambda match: values[match[1]], template)


def lesson_fee(fee):
    amount = fee["amount"]
    if type(amount) is not int or amount < 0:
        raise ValueError(f"Hourly amount must be a nonnegative whole number: {amount!r}")
    currency = fee["currency"]
    symbols = {"EUR": "€", "GBP": "£", "USD": "US$", "unspecified": ""}
    price = f"{symbols[currency]}{amount}" if currency in symbols else f"{amount} {currency}"
    language = fee.get("language")
    prefix = f"{language}: " if language and language != "All languages" else ""
    return prefix + ("From " if fee.get("starting") else "") + price + " / hr"


def profile(template, entry, flags):
    values = {key: escape(str(value)) for key, value in entry.items()}
    website = entry.get("website")
    if website:
        if urlsplit(website).scheme != "https":
            raise ValueError(f"Use an HTTPS website link for {entry['name']}")
        values["website"] = (
            '<a href="' + escape(website, quote=True) + '" target="_blank" rel="noopener noreferrer" '
            'class="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl border border-stone-300 '
            'bg-white hover:bg-sand text-navy text-xs font-semibold transition-colors">'
            "Visit Website"
            "</a>"
        )
    else:
        values["website"] = ""
    if "fees" in entry:
        values["rate"] = escape(" — ".join(lesson_fee(fee) for fee in entry["fees"]))
    location = entry.get("location", "")
    zone = entry.get("timezone", "")
    values["timezone"] = escape(f"{location} ({zone})" if location and zone else location or zone)
    languages = [lang.strip() for lang in entry["languages"] if lang.strip()]
    values["languages"] = escape(", ".join(languages))
    values["badges"] = " ".join(
        '<span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-sand text-navy text-xs font-semibold">'
        + flags.get(lang, "") + " " + escape(lang) + "</span>" for lang in languages
    )
    photo = entry.get("photo")
    if photo:
        path = ROOT / photo.lstrip("/")
        if not path.resolve().is_relative_to(ROOT / "uploads") or not path.is_file():
            raise ValueError(f"Missing portrait for {entry['name']}: {photo}")
        values["portrait"] = (
            f'<img src="/{escape(photo.lstrip("/"))}" alt="{values["name"]}" '
            'class="w-full h-full object-cover" loading="lazy" decoding="async">'
        )
    else:
        initials = "".join(part[0] for part in entry["name"].split()[:2])
        if len(initials) == 1:
            initials = entry["name"][:2]
        values["portrait"] = '<span class="portrait-initials">' + escape(initials.upper()) + "</span>"
    if "linkedin" in entry and urlsplit(entry["linkedin"]).scheme != "https":
        raise ValueError("Use an HTTPS profile link")
    return render(template, values)


def main():
    founder = load(ROOT / "founder.json")
    teachers = load(ROOT / "directory.json")["teachers"]
    flags = load(TEMPLATES / "flags.json")
    languages = dict.fromkeys(lang.strip() for teacher in [founder, *teachers] for lang in teacher["languages"])
    filters = []
    for lang in ["All", *languages]:
        label = "All Languages" if lang == "All" else escape(lang)
        colors = "bg-navy text-white border-navy" if lang == "All" else "bg-white text-navy border-stone-200"
        filters.append(f'<button type="button" class="flag-pill inline-flex items-center gap-2.5 px-3.5 py-2.5 rounded-xl border text-sm font-medium {colors}" data-lang="{escape(lang)}" onclick="filterByLanguage(this.dataset.lang,this)">{flags.get(lang, "")} {label}</button>')
    card = (TEMPLATES / "card.html").read_text()
    page = render((TEMPLATES / "index.html").read_text().replace("<!--FEATURED-->", "{{featured}}"), {
        "featured": profile((TEMPLATES / "featured.html").read_text(), founder, flags),
        "cards": "\n".join(profile(card, teacher, flags) for teacher in teachers),
        "filters": "\n".join(filters),
    })
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT)
    shutil.copytree(ROOT / "uploads", OUT / "uploads")
    (OUT / "index.html").write_text(page)


if __name__ == "__main__":
    main()
