# LAB 01 — metodika pro učitele

## Cíl a organizace

Lekce je navržena pro SŠ, přibližně 2–3 vyučovací hodiny (90–135 minut). Lze rozdělit na dvě části: 1) obraz a čas, 2) komprese a analýza souborů. Předpoklady: základní orientace v souborech a práci s počítačem. Webová část je samostatná offline aplikace; pro praktikum je doporučen VLC, případně MediaInfo, HandBrake nebo Kdenlive. Učitel může promítnout simulátory nebo nechat žáky postupovat vlastním tempem.

| Blok | Doporučený čas | Aktivita |
|---|---:|---|
| Motivace, snímky | 10 min | Filmová ukázka, rozlišení prostoru a času |
| Rozlišení, FPS | 25 min | Lupa, přehrávání tří variant, pomalý pohyb |
| Expoziční čas, poměr stran | 15 min | Model, změna formátu obrazu |
| Datový tok, kodeky, kontejner | 25 min | Kalkulátor, bloky, měření komprese |
| Praktikum | 25 min | VLC, MediaInfo, vlastní protokol |
| Test a reflexe | 15 min | 12 otázek a profil vlastního videa |

Při dvou hodinách vynechte fyzický pokus s expozičním časem a část praktika zadejte samostatně.

## Metodické zásady

- Vždy měnit jednu nezávislou proměnnou. U rozlišení pracovat se společným zdrojem; u komprese neměnit kodek, FPS ani velikost obrazu.
- FPS: 50fps procedurální zdroj obsahuje 300 časových pozic během šesti sekund. Odvozená 25fps varianta má 150 snímků za šest sekund; zpomalená má 300 snímků za 12 sekund. Nejde o reálný záznam kamerou a některé části scény jsou záměrně statické. Pro ověření kamery natočit reálnou scénu ve 25/50 fps.
- Rozlišení: 360p/720p/1080p přehrávat stejně velké, při zvětšení hodnotit stejný výřez. Enkódování může vnést další odlišnosti; model s lupou izoluje samotné převzorkování.
- Pro expoziční čas použít bezpečně zakrytovaný ventilátor nebo jednoduché kyvadlo. Zachovat 25 fps, rychlost, kompozici a ostření; kratší expozici kompenzovat. Pokud kamera nedovoluje nastavit expozici ručně, zůstat u modelu a označit jej jako model.
- Webová synchronizace je pouze orientační. Pro přesné srovnání po snímcích použít editor nebo VLC, u FPS přehrávat na monitoru s dostatečnou obnovovací frekvencí (ideálně násobek 25/50 Hz).
- Cílový datový tok je požadavek enkodéru. Naměřený průměr se může lišit. Metadata jsou ze skutečných souborů, velikost je v desítkových MB.
- Filmové prompty v MEDIA-PROMPTS.md jsou volitelný motivační materiál; neprokazují fyzikální účinky kamery.

## Odevzdání a hodnocení

Žáci exportují Markdown protokol s vlastními pozorováními a návrhem technického profilu 60sekundového videa. Závěrečný test má 12 bodů, hranice splnění je 75 % (9/12). Test je formativní: po vyhodnocení zobrazí vysvětlení, dovoluje opakování. Postup a poznámky jsou lokální, nejsou evidencí v LMS ani zabezpečeným zkoušením. Doporučené hodnocení praktika: 4 body správné parametry, 3 body pozorování a argumentace, 2 body návrh vlastního profilu, 1 bod přehlednost.

### Klíč testu

1. 2 073 600; 2. 2,25 : 1; 3. 20 ms; 4. první a druhé tvrzení; 5. desetina; 6. oříznutí; 7. 60 MB; 8. H.264 a AV1; 9. všechny čtyři; 10. obtížnější predikce; 11. změna kontejneru bez nové komprese; 12. jeden společný zdroj a změna toku.

## Technické podklady

- `media/test`: devět skutečných MP4 souborů, bez zvuku. Vesmírná scéna je procedurálně nakreslená, kompresní zdroj je syntetický testovací obraz FFmpeg `testsrc2` s časově proměnným šumem. Žádné filmové záběry ani materiály třetích stran.
- `media-metadata.json`: ffprobe z každého přiloženého souboru; `assets/media-data.js` je jeho JS ekvivalent pro offline stránku.
- Videa rozlišení: 50fps master → 25 fps (CRF 14), z něj Lanczos downscale na 640 × 360 a 1280 × 720 (CRF 14). Zpomalení `setpts=2*PTS,fps=25`. Všechna videa H.264, yuv420p; komprese při cílech 300/1000/4000 kbit/s dvouprůchodově, preset veryfast, stejný zdroj 1920 × 1080/25 fps.
- `media/images` a `media/video`: volitelná média, přesné názvy a prompty viz katalog.

## Rozšíření

Pokud budou připraveny JP-01 a SO-02 ve vhodné kvalitě, zopakujte technické experimenty s filmovým materiálem. Originální soubory ponechte beze změny. Pro nový zdroj aktualizujte názvy, metadata a případně výukové tabulky; nepřepisujte stávající testovací soubory při zachování starých naměřených metadat.
