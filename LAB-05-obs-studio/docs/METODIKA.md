# Metodika – LAB 05 / OBS Studio

## Výsledky učení
Žák vysvětlí rozdíl mezi scénou a zdrojem, složí PIP, bezpečně zvolí snímané okno, pracuje s náhledem a programem, nastaví mikrofon a stopy, zvolí parametry záznamu, provede zkoušku a předá záznam do střihu.

## Harmonogram (3–4 × 45 min)
1. 45 min: princip screencastu, scény, zdroje, model bezpečného zachycení a kompozice, první sestavení v OBS.
2. 45 min: studio režim, směšovač, poslechové pokusy, matice zvukových stop, analýza přiloženého MKV ve VLC.
3. 45 min: parametry, diagnostika, příprava a natáčení vlastního 45–90s screencastu.
4. 45 min (volitelně): opakování záběrů, remux, kontrolní test, předání zdrojů a zpětná vazba.

## Očekávané výsledky experimentů
- Capture: záznam celé plochy zachytí i modelové oznámení, záznam okna ne; citlivý údaj uvnitř okna zůstává.
- Composition: přesun obrazovky nad kameru skryje kameru; ořez skryje okraje bez přepočtu proporcí obličeje.
- Studio: změna náhledu neovlivní program do stisku přechodu.
- Mixer: vyšší zisk zvyšuje špičky; hlas s clippingem se pouhým ztišením neopraví; komprese modelově omezuje dynamiku, limit omezuje maximální amplitudu. Poslech při nízké hlasitosti.
- Track: stopa 1 mix, 2 hlas, 3 aplikace; odškrtnutí zaznamenávané stopy ji vyřadí i při přiřazeném zdroji. V MKV jsou 3 AAC stopy.
- Recording: výchozí 5 min, 8 Mbit/s obraz a 3 × 160 kbit/s zvuk = přibližně 318 MB bez režie. 1080p25 představuje 51,84 Mpx/s.
- Rescue: 1B, 2A, 3C, 4A, 5B.
- Checklist: hodnotit podle skutečně provedených kroků, nikoli pouhého zaškrtnutí.

## Praktikum a hodnocení (20 bodů)
Každé kritérium 0–4 body: 0 chybí, 1 zásadní chyby, 2 částečně, 3 funkční, 4 přesvědčivě doloženo.

| Kritérium | Plný počet |
|---|---|
| Výukový cíl | Jasný a ověřitelný postup, 45–90 s |
| Obraz a scény | Čitelný text, účelná kompozice, plynulé přepínání |
| Zvuk | Srozumitelný komentář bez zjevného zkreslení a duplicity |
| Technika | Ověřený zkušební záznam, vhodné parametry a funkční soubor |
| Dokumentace a soukromí | Originál, protokol, oprávněné zdroje, žádné osobní údaje |

Veřejné streamování není podmínkou. Při skupinové práci ověř individuální přínos. Student předává záznam pro LAB 06 a 07. Modelová stránka nevyžaduje účet.

## Řešení kontrolního testu

1. **B – Kompozice zdrojů připravená k zobrazení**. Scéna skládá obrazové a případně zvukové zdroje.
2. **B – Záznam okna**. Záznam okna omezuje záběr na vybrané okno; citlivý obsah uvnitř okna je stále viditelný.
3. **B – Horní vrstva se kreslí před spodní**. Pořadí zdrojů určuje překrytí.
4. **A – Odstraní část viditelného zdroje**. Ořez skryje okraje; proporcionální změna velikosti mění měřítko.
5. **B – Program po přechodu**. Náhled slouží k přípravě, program je aktivní výstup.
6. **B – Text může zůstat čitelnější při vhodném měřítku**. Rozlišení pomáhá detailům, ale zásadní je i velikost písma a komprese.
7. **B – Digitální referenční maximum**. Překročení maximální reprezentovatelné úrovně může způsobit clipping.
8. **A – Přiblížit mikrofon a použít vhodné potlačení šumu**. Lepší poměr hlasu k hluku vzniká už při záznamu; filtry pomáhají jen v mezích.
9. **A – Snižuje dynamický rozsah nad prahem**. Kompresor tlumí hlasité části podle prahu a poměru.
10. **B – K omezení špiček**. Limiter může omezit další špičky, nezrekonstruuje již poškozený zvuk.
11. **B – Je odolnější při neočekávaném ukončení**. MKV je robustní volba; po nahrání lze použít remux.
12. **A – Přepis kontejneru bez nové komprese kompatibilních stop**. Remux kopíruje zakódované stopy do jiného kontejneru.
13. **A – Zaškrtnout vhodnou matici stop a povolit jejich záznam**. Směrování zdrojů i volba zaznamenávaných stop musí souhlasit.
14. **A – Zmenšit zátěž nebo FPS a zkontrolovat statistiky**. Méně náročná konfigurace může obnovit plynulost.
15. **C – Skrýt citlivá data, ověřit zvuk a provést testovací záznam**. Předběžná kontrola minimalizuje chyby i únik údajů.
