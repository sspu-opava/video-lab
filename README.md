# VIDEO-LAB

VIDEO-LAB je soubor deseti propojených, samostatně spustitelných lekcí o digitálním videu — od obrazových bodů a předprodukce až po střih, export a distribuci. Každá lekce kombinuje výklad, interaktivní modely a úkoly pro skutečnou práci s kamerou nebo příslušným programem.

## Spuštění na počítači

Otevři `index.html` v prohlížeči. Pokud prohlížeč omezí lokální média nebo ukládání postupu, spusť v této složce jednoduchý server:

```bash
python -m http.server 8000
```

Potom otevři `http://localhost:8000`. Lekce nevyžadují registraci ani externí JavaScriptové knihovny. Některé odkazy na dokumentaci vedou na internet; vlastní média jsou součástí složek lekcí.

## Obsah

1. **Principy digitálního videa** — snímky, rozlišení, frekvence, komprese a kontejnery.
2. **Preprodukce** — cíl, publikum, scénář, storyboard a natáčecí plán.
3. **Filmová kamera** — velikost záběru, kompozice, úhly a pohyb kamery.
4. **Světlo a zvuk** — osvětlovací sestava, mikrofony, ruchy a synchronizace.
5. **OBS Studio** — scény, zdroje, vrstvy a zvuk screencastu.
6. **VLC** — kontrola obrazu, stop, titulků a vlastností souboru.
7. **Kdenlive: základy střihu** — zdroje, časová osa, vrstvy, přechody a mix.
8. **Kdenlive: pokročilá postprodukce** — efekty, barvy, masky, klíčování a tracking.
9. **Export a distribuce** — render, titulky, technická kontrola a publikace.
10. **Filmové studio** — závěrečné propojení práce do projektu a portfolia.

Původní pojmenované videoklipy jsou v `video/`. Do složek deseti lekcí je zkopírováno 40 tematických ukázek pod ID očekávanými stránkami. V LAB-07 a LAB-08 je také 17 přehledových snímků u příslušných experimentů. Prázdné mediální bloky zůstávají jako vodítko tam, kde knihovna nemá vhodný podklad.

## GitHub Pages

Repozitář obsahuje workflow pro publikování přes GitHub Actions. Skript `scripts/prepare_pages.py` vytvoří do `dist/` čistý webový balíček tvořený úvodní stránkou a složkami LAB-01 až LAB-10. Nezahrnuje pomocné složky pracovního prostředí ani původní archiv `video/`.

Po nahrání zdrojů do větve `main` nastav v repozitáři **Settings → Pages → Source → GitHub Actions**. Další změny na `main` spustí nové sestavení a publikování. Workflow ani obsah zatím nebyly odeslány na GitHub; tento workspace v tuto chvíli nemá nakonfigurovaný Git remote.

Oficiální postup: [Publikování webu přes GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
