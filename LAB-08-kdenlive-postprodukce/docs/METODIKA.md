# LAB 08 – Metodika pro učitele

## Cíl a organizace

Předpoklady: LAB 01–07, zejména práce s časovou osou, zvukem a exportem. Doporučený čas 4–5 × 45 minut. Počítač s moderním prohlížečem a Kdenlive, VLC; sluchátka, pokud je lze bezpečně použít. Webová lekce je samostatná a nepotřebuje žádnou registraci. Při výuce je možné nejprve prozkoumat webový model, poté provést analogický postup v Kdenlive a nakonec porovnat vlastní výsledek s očekáváním. Není nutné mít generované fotorealistické klipy.

| Čas | Obsah | Výstup |
|---|---|---|
| 1. hodina | Pořadí efektů, klíčové snímky | Animovaný popisek, TSV |
| 2. hodina | Barevné korekce, scopes, masky | Snímky před/po, maska |
| 3. hodina | Chroma key, vrstvení a despill | Jedna dokončená kouzelnická kompozice |
| 4. hodina | Tracking, rychlost, zvuk | TSV trackeru, 50% záběr, WAV mix |
| 5. hodina (volitelná) | Dokončení vlastního filmu a test | Kontrolní render a protokol |

## Očekávané výsledky experimentů

1. STACK: při zjasnění 0 jsou obě pořadí identická. Při zjasnění 35 a pěti úrovních se typicky liší 94,73 % pixelů (přiložený zdroj). Výsledek dokládá nezaměnitelnost, nikoli obecné pravidlo pro každý efekt.
2. KEYFRAME: výchozí lineární X v 1 s = 32,5 %, Y = 78 %, scale = 90 %, opacity = 50 %. Hold v 1 s drží první hodnotu. Plynulý režim je smoothstep, ne přesná implementace Kdenlive. Uložený TSV je plán pro ruční zadání, nikoli soubor importovatelný přímo jako efekt.
3. COLOR: neutrální plocha testovacího obrazce má při výchozím nastavení RGB 110/110/110. Při +1 modelové EV má 220/220/220 a přibývá pixelů s kanálem 255. Histogram je bez souřadnic, waveform zachovává x. Hodnoty jsou v kódovém RGB, nejsou měřením senzorové expozice ani broadcast legal levels.
4. MASK: střed výchozí masky (224,144) je bílý, po invertování černý. Měkký okraj vytváří přechod. Pro skutečné anonymizování ověř každý záběr; přidání jedné statické masky nemusí stačit.
5. CHROMA: při výchozím nastavení zelené pozadí většinou mizí; vysoký práh pozadí vrací. Nízký práh může poškodit některé detaily a přílišná měkkost zanechat poloprůhledné okraje. Zelený odraz na štětinách koštěte je vhodný k porovnání despillu. Alfa maska ukazuje stav před transformací postavy. Není nutné nalézt jedinou hodnotu pro všechny scény. V Kdenlive použij skutečná MP4, nikoli snímky z náhledu.
6. TRACK: oranžová značka je detekována pomocí barevné selekce; při prahu 180 bylo v přiložených datech nalezeno 110 z 125 snímků, 15 ztraceno. Při zakrytí nemá poslední známá poloha význam měření. Ověřit i po návratu značky.
7. TIME: při 1× a 0,5× má model délku 3 s, 75 výstupních snímků. Při 0,5× a 0,5× má 4 s a 100 snímků; při 2× a 2× má 1 s a 25 snímků. Model používá výběr snímku bez interpolace; skutečné chování editoru závisí na nastavení a verzi.
8. AUDIO: hlas a hudba jsou reálné digitální vzorky, ale původně syntetické. Komprese je statická křivka, ducking vyhlazuje obálku signálu. Vyšší gain může vést ke clippingu, nižší gain neodstraní clipping vzniklý před zpracováním. Vyzkoušet s nízkou poslechovou úrovní. Výstup WAV je 24 kHz, mono, PCM 16 bitů, 8 s. Pro finální video použít odpovídající projektový audio profil (obvykle 48 kHz).

## Doporučený postup Kdenlive

Učitel může začít samostatným projektem 640 × 360 / 25 fps pro cvičné chroma klipy a samostatným projektem 1920 × 1080 nebo 1280 × 720 pro vlastní film. Zálohuj projekt z LAB 07. Na V1 vlož pozadí, na V2 zelený klip, přidej Chroma Key; pro tracking použij `tracking.mp4` a Motion Tracker, pro rychlost `motion-50.mp4`. Na importovaných médiích vždy kontroluj profil, délku a skutečný render. Název efektu může být odlišný v české lokalizaci. V kapitole LAB 09 navážeme exportem. Pokud je efekt nebo tracker v konkrétním sestavení nedostupný, použij ručně klíčovanou masku/Transform jako alternativu.

## Řešení testu

1. **Projekt uchovává instrukce, zdrojový soubor zůstává zachován.** – Úpravy se aplikují při náhledu a renderování; zdrojový soubor se běžnou editací nepřepisuje.
2. **Shora dolů.** – Pořadí je významné, protože výstup jednoho efektu tvoří vstup dalšího.
3. **30** – 10 + (90 − 10) × 1/4 = 30.
4. **Polohu, Krytí, Měřítko** – Transform mění obrazovou geometrii a krytí, nikoliv zdrojový kodek.
5. **Nejprve opravit expozici a barevnost, potom stylizovat.** – Korekce vytváří technicky konzistentní základ pro grading.
6. **Zachovává vodorovnou pozici pixelů.** – Waveform zobrazuje jas ve vztahu k horizontální pozici obrazu.
7. **R, G a B mají přibližně shodnou úroveň v daném místě.** – V běžném RGB modelu je neutrální šedá tvořena stejnými hodnotami všech tří kanálů.
8. **Rotoscoping (Mask) → Blur → Mask Apply** – Maska vymezí oblast, následný efekt ji upraví a Mask Apply vymezí jeho působení.
9. **Úplná průhlednost.** – Alfa popisuje krytí; barva sama o sobě průhlednost neznamená.
10. **Rovnoměrně osvětlené pozadí., Postava v odstupu od pozadí., Kontrola alfa masky a hran.** – Zelený kostým může zmizet společně s pozadím.
11. **Potlačuje nežádoucí zelený barevný odraz.** – Despill řeší barevné zabarvení okrajů a nenahrazuje správně vytvořenou alfu.
12. **Ověřím průběh, opravím klíče nebo rozdělím klip.** – Zakrytí může způsobit ztrátu nebo přeskočení sledování na jiný objekt.
13. **4 s, 100 snímků** – 2 / 0,5 = 4 s a 4 × 25 = 100 výstupních snímků.
14. **Ztiší podkres v době řeči.** – Ducking pomáhá srozumitelnosti komentáře řízením hlasitosti jiného zdroje.
15. **Synchronizaci obrazu a zvuku., Nechtěné artefakty masky a klíčování., Práva k použitým médiím.** – Kvalita filmu je dána účelností, technickou správností i odpovědným použitím materiálů.

## Hodnocení praktického projektu (20 bodů)

| Kritérium | Max. | Co dokládá plný počet |
|---|---:|---|
| Klíčové snímky a animace | 4 | Čitelný titulek, účelná animace, nejméně tři klíče, doložené hodnoty |
| Barevná korekce | 4 | Konzistence záběrů, věcná interpretace scopes, před/po |
| Maska a klíčování | 4 | Čisté hrany, správná alfa, prostorové začlenění, kontrola celé stopáže |
| Čas, sledování a zvuk | 4 | Změna rychlosti s vysvětlením, kontrola tracking selhání, srozumitelný mix |
| Kontrolní render a dokumentace | 4 | Projekt a zdroje, funkční kontrolní render, protokol, licence a reflexe |

Pro každé kritérium: 0 = chybí, 1 = zásadní nedostatky, 2 = částečně, 3 = funkční, 4 = funkční a přesvědčivě doložené. Test hodnotit samostatně. Veřejná publikace není podmínkou.
