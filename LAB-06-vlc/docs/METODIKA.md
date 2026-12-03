# LAB 06 – Metodika pro učitele

**Rozsah:** 3–4 vyučovací hodiny. Předpoklady: LAB 01 a 05; nainstalovaný VLC 3.x nebo kompatibilní desktopová verze. Webová část funguje bez instalace VLC, skutečné praktikum vyžaduje VLC.

1. 45 min – kodeky, metadata, rychlost, snímky (EX 01–03). Porovnat skutečné soubory v VLC.
2. 45 min – statistiky a více zvukových stop (EX 04–05). Odečítat za stejných podmínek.
3. 45 min – titulky, zobrazení a převod (EX 06–08). Uložit novou kopii; nepřepsat originál.
4. 45 min – vlastní screencast, protokol, test a reflexe.

## Očekávané závěry

- Inspector: master MP4 a remux MKV mají stejné kodeky H.264/AAC. WebM je VP9/Opus a 720p; mění několik parametrů současně.
- Pohyb: 50 fps má interval 20 ms, 25 fps 40 ms. Zpomalený soubor obsahuje 300 snímků při 25 fps a trvá 12 s. Ověřit skutečnou plynulost na vhodném displeji.
- Statistiky: vypočtený průměrný celkový tok není okamžitá rychlost čtení v VLC. Ztracené snímky mohou záviset na počítači.
- Stopy: kompletní mix, komentář, hudba. Oddělené stopy nejsou prostorové kanály.
- Titulky: korekce −1,5 s v modelu obnoví původní intervaly. Ve VLC ověřit směr posunu podle zobrazení; opravit SRT samostatně.
- Zobrazení: ořez skryje části, roztažení deformuje. Úprava při přehrávání sama nepřepisuje soubor.
- Převod: uchovat originál; po převodu otevřít výstup, ověřit kodeky a přehrát.

## Řešení testu

1. B – MKV je kontejner, který může obsahovat více stop.
2. A – Informace o kodeku ukazují vlastnosti jednotlivých stop.
3. C – Rozlišení vyjadřuje rozměry obrazového rastru.
4. B – Změní se rychlost prezentace, soubor zůstává stejný.
5. A – 1/50 s = 0,02 s.
6. C – Snapshot uloží obrazový snímek, nikoli celý klip.
7. B – 6 × 8 / 6 = 8 Mbit/s.
8. A – Příčina může být v dekódování, vykreslení či systému.
9. C – Každá stopa může obsahovat jeden nebo více kanálů.
10. B – Jsou součástí obrazových bodů.
11. A – Je třeba je zobrazit o 1,5 s dříve.
12. C – Ořez odstraní část viditelného obrazu.
13. B – Změna zobrazení není export ani přepsání originálu.
14. A – Kopie stop do jiného kompatibilního kontejneru nevyžaduje reenkódování.
15. C – Přípona ani velikost neprokazují správný výsledek.

## Hodnocení praktika (20 bodů)

| Kritérium | Body | Požadavek |
|---|---:|---|
| Technický popis | 4 | správné rozlišení, FPS, kodeky, kontejner a stopy |
| Pohyb a statistiky | 4 | dva sousední snímky, odečet a interpretace |
| Zvuk a titulky | 4 | správný výběr stopy, ověřená korekce |
| Zobrazení a převod | 4 | nová kopie, kontrola, originál zachován |
| Protokol a reflexe | 4 | doložené údaje, konkrétní závěr pro střih |

0 = chybí, 1 = zásadní chyby, 2 = částečné, 3 = funkční, 4 = úplné a doložené.
