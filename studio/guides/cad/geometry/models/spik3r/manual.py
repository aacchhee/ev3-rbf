"""Write the standalone SPIK3R Quarto manual from the generated stages."""

from html import escape


LANGUAGES = ("en", "nb", "ru", "de")
OPEN_LEG = (
    "Insert the grey connector and its blue pin before fitting the second beam.",
    "Sett inn den grå koblingen med den blå pinnen før du monterer den andre bjelken.",
    "Установите серый соединитель с синим штифтом перед второй балкой.",
    "Setze den grauen Verbinder mit dem blauen Stift ein, bevor du den zweiten Balken montierst.",
)
DETAIL_PLATES = {
    23: ("crank-1", "crank-2"),
    29: ("outer-leg-parts", "outer-leg-fasteners"),
    32: ("links",),
    35: ("pins-35",),
    36: ("pins-36",),
    42: ("mounted",),
}


def translated(phrases):
    return "".join(
        f'<span lang="{lang}" data-guide-caption="{lang}"'
        f'{" hidden" if lang != "en" else ""}>{escape(text)}</span>'
        for lang, text in zip(LANGUAGES, phrases, strict=True)
    )


def write_manual(book, build_text):
    parts = [line for line in build_text.splitlines() if line.startswith("[LEGO pp.")]
    if len(parts) != len(book.pages):
        raise ValueError("The parts lists must match the CAD stages")
    doc = ["""---
title: SPIK3R
lang: en
format:
  html:
    embed-resources: true
---

<style>
#step-list ol { display: flex; flex-wrap: wrap; gap: .25rem; list-style: none; padding: 0; }
#step-list a { display: grid; place-items: center; min-width: 2.75rem; min-height: 2.75rem; }
</style>

<label for="guide-language">Language · Språk · Язык · Sprache</label>
<select id="guide-language">
  <option value="en">English</option>
  <option value="nb">Norsk bokmål</option>
  <option value="ru">Русский</option>
  <option value="de">Deutsch</option>
</select>
"""]
    doc.extend([
        translated((
            "Start with the loose parts from 31313. Keep the EV3 off and the magazine empty during assembly.",
            "Start med de løse delene fra 31313. Hold EV3 avslått og magasinet tomt under byggingen.",
            "Начните с отдельных деталей набора 31313. Не включайте EV3 и оставьте магазин пустым при сборке.",
            "Beginne mit den losen Teilen aus 31313. Lass den EV3 ausgeschaltet und das Magazin beim Bauen leer.",
        )),
        "",
        "![SPIK3R](overview.png)",
        "",
        f"[LEGO]({book.manual}) · {book.credits}",
        "",
        '<nav id="step-list" aria-labelledby="step-list-title">',
        '<p id="step-list-title">' + translated(("Build stages", "Byggetrinn", "Этапы сборки", "Bauschritte")) + '</p>',
        "<ol>",
        *(f'<li><a href="#step-{number}">{number}</a></li>' for number in range(1, len(parts) + 1)),
        "</ol>",
        "</nav>",
        "",
    ])
    step = 0
    for names, captions in book.chapters:
        doc.extend(["## " + translated(names), ""])
        for phrases in captions:
            step += 1
            names = tuple(f"{word} {step}" for word in ("Stage", "Trinn", "Этап", "Bauschritt"))
            doc.extend([
                "### " + translated(names) + f" {{#step-{step}}}",
                "",
                translated(phrases),
                "",
                parts[step - 1],
                "",
            ])
            if step == 29:
                doc.extend([translated(OPEN_LEG), ""])
            for plate in DETAIL_PLATES.get(step, ()):
                doc.extend([f"![SPIK3R · {step}]({plate}.png)", ""])
            doc.extend([f"![SPIK3R · {step}](steps/{book.robot}-{step:02}.png)", ""])
    doc.append("""<script>
const languageSelector = document.querySelector("#guide-language");
function updateGuideLanguage() {
  const language = languageSelector.value;
  document.documentElement.lang = language;
  for (const caption of document.querySelectorAll("[data-guide-caption]")) {
    caption.hidden = caption.dataset.guideCaption !== language;
  }
}
languageSelector.addEventListener("change", updateGuideLanguage);
updateGuideLanguage();
</script>
""")
    (book.folder / "spik3r.qmd").write_text("\n".join(doc), encoding="utf8", newline="\n")
