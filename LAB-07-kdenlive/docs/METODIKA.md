# LAB 07 – Metodika

3–4 vyučovací hodiny: 1. prostředí a import (35 min), 2. trim, ripple, střih (45 min), 3. vrstvy, přechody, zvuk (45 min), 4. praktikum a kontrola (45 min). Podle dostupnosti techniky zkrať test nebo zadej praktikum domů.

## Výsledky
- Zóna [25,150): 125 snímků, 5 s.
- Výchozí EDIT LAB: 525 snímků, 21 s. Rozdělení nemění délku. Lift zachová pozice následujících klipů; vnitřní mezera nemění stopáž. Model počítá délku do konce posledního klipu, takže prázdný konec není součástí stopáže. Extract posune následující klipy o délku vybraného klipu. Trim nechá mezery na okrajích; Ripple trim přisune materiál a zkrátí stopu. Slip vyžaduje rezervu.
- Insert: 14 s, Overwrite: 12 s, Lift: 12 s, Extract: 10 s, Normal: kolize.
- V2 zakrývá V1, titulková vrstva má průhledné okolí.
- Prolnutí 25 snímků = 1 s.
- Zisk a fade jsou skutečně aplikovány na PCM. Interní vzorkování 24 kHz mono.
- Story: hook, intro, place, detail, compare, end. Alternativní příběh posuzuj podle srozumitelnosti.

## Test – klíč
1. Především odkazy a střihová nastavení — Projekt ukládá strukturu a odkazy, nikoli hotový film.
2. Vybraný zdrojový klip — Project Monitor ukazuje výsledek časové osy.
3. 5 s — 125 / 25 = 5 s; Out je v modelu výhradní.
4. Rozdělí klip na dvě instance — Rozdělení nemění původní soubor.
5. Použitá část zdroje — Poloha i délka zůstávají.
6. Posune následující klipy — V modelu posune následující materiál na téže stopě.
7. Lift — Extract mezeru uzavírá.
8. Následující materiál se posune — Overwrite naopak nahrazuje časový rozsah.
9. Horní neprůhledný klip zakrývá spodní, Průhledný titulek může překrýt obraz — Obraz se skládá po vrstvách, zvuk nezávisle.
10. Nedostatek rezervních snímků — Přechod potřebuje dostupné snímky přes hranici střihu.
11. Zvuk nové scény začíná před obrazem nové scény — J-cut přivádí nový zvuk před obrazem.
12. Clipping — Součet amplitud může překročit digitální rozsah.
13. Kontrola seskupení A/V, Kontrola aktivních a zamčených stop — Změny délky jen jedné stopy mohou způsobit rozchod.
14. Přehrát celý výsledek, Zkontrolovat parametry ve VLC — Projekt potřebuje zdroje; výstup ověř přehráním.
15. Pracovní kopie pro plynulejší střih — Proxy usnadňuje náhled; originál je stále potřeba.

## Hodnocení (20 bodů)
Každé kritérium 0–4 body: organizace a profil; nedestruktivní střih a návaznost; obrazové vrstvy a čitelnost; zvuk a synchronizace; technická kontrola a dokumentace. 0 chybí, 1 závažné nedostatky, 2 částečně, 3 funkční, 4 prokazatelně kvalitní.
