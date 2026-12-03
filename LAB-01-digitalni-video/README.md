# VIDEO-LAB / LAB 01 — Principy digitálního videa

Samostatná interaktivní webová lekce. Rozbalte celý ZIP a otevřete `index.html` v aktuálním desktopovém prohlížeči (Edge, Chrome nebo Firefox). Žádný npm, Python, internet ani instalace knihoven nejsou pro lekci nutné. Pro praktikum doporučujeme VLC a volitelně MediaInfo/HandBrake.

Pokud prohlížeč omezuje místní média nebo ukládání dat při `file://`, otevřete terminál ve složce lekce a spusťte `python -m http.server 8000`; pak přejděte na `http://localhost:8000`. Tento alternativní postup vyžaduje Python. Poznámky se ukládají jen v prohlížeči, pokud to jeho nastavení dovoluje. Pro jistotu exportujte protokol.

- `index.html` — obsah lekce, 7 interaktivních experimentů, 12 testových úloh, praktikum a závěrečná výzva.
- `assets/` — společný vizuální styl, logika a procedurální ilustrace.
- `media/test/` — devět skutečných testovacích videí (syntetické technické zdroje, nikoli generované filmové klipy).
- `media/video/` — pět ukázek pro JP-01, FF-01, AL-01, SO-02 a VL-04; `media/images/` — další místo pro infografiky.
- `docs/MEDIA-PROMPTS.md` — přesné cesty, anglické prompty a české popisky.
- `docs/METODIKA.md` — organizace výuky, klíč testu a technická metodika.
- `docs/media-metadata.json` — naměřená metadata testovacích souborů.

## Vložení dalšího média

Další soubory ukládejte na přesné cesty v katalogu promptů, např. `media/video/JP-01.mp4`. Pět dodaných ukázek se po načtení lekce zobrazí v příslušných blocích; chybějící média dál zobrazují popis a produkční pokyny.

V lekci nejsou použity externí fonty ani JS knihovny. Pro materiály dalších lekcí lze použít stejnou kostru a CSS. Verze 1.0, čeština, desktop i mobil, světlý a tmavý režim.
