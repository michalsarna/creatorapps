#!/usr/bin/env python3
"""Builds the Creator Apps landing page: index.html (English) and pl/index.html (Polish).

Edit the texts in T below and run `python3 build.py`. The generated pages are committed,
so GitHub Pages serves the repository as it is.
"""
import json
from pathlib import Path

from privacy import PRIVACY, UPDATED

ROOT = Path(__file__).parent
VERSIONS = json.loads((ROOT / "versions.json").read_text())  # from update_versions.py
BASE = "https://michalsarna.github.io/creatorapps/"
GH = "https://github.com/michalsarna/"
BMC = "https://buymeacoffee.com/michalsarna"
PLUGINS = "https://michalsarna.github.io/baseCreator-plugins/"
DRAWING_ROBOT = "https://www.printables.com/model/137296-drawing-robot-arduino-uno-cnc-shield-grbl"
GH_USER = "https://github.com/michalsarna/"
# The contact form: a new discussion of the General category of this repository (its form is .github/DISCUSSION_TEMPLATE/general.yml).
CONTACT = GH_USER + "creatorapps/discussions/new?category=general"


def tested(repo):
    """The list of the machines a program is confirmed to work on."""
    return GH_USER + repo + "/blob/main/TESTS_ON_DEVICES.md"


def new_issue(repo):
    return GH_USER + repo + "/issues/new"

APPS = [
    # id, repo, icon, screenshots
    ("lc", "LightCreator", "lightcreator", ["lc-editor", "lc-preview"]),
    ("mc", "MillCreator", "millcreator", ["mc-3d", "mc-control"]),
    ("pc", "PenCreator", "pencreator", ["pc-plot", "pc-layers"]),
    ("bc", "baseCreator", "basecreator", ["bc-editor", "bc-page"]),
]

# The name of a program, where it differs from the name of its repository.
NAMES = {"baseCreator": "BaseCreator"}


def name_of(repo):
    return NAMES.get(repo, repo)


T = {
    "en": {
        "html_lang": "en",
        "path": "",
        "other": "pl",
        "other_label": "Polski",
        "skip": "Skip to content",
        "title": "Creator Apps · free software for lasers, CNC mills and pen plotters",
        "desc": "LightCreator, MillCreator and PenCreator: free, open-source design and G-code software for laser engravers, CNC mills and pen plotters, and BaseCreator for drawing without a machine. Windows, macOS and Linux, 38 languages.",
        "nav": ["Apps", "Together", "Plugins", "Download", "Support", "Contact"],
        "hero_kicker": "Free · open source · Windows, macOS, Linux",
        "hero_title": "One family of programs for your <em>laser</em>, <em>CNC mill</em> and <em>pen plotter</em>",
        "hero_text": "Design or import a drawing, give every layer a job, look at the result in the preview and send G-code to the machine. The same window, the same tools and the same shortcuts in all the programs. No machine? BaseCreator is the same editor for drawing alone.",
        "cta_download": "Download",
        "cta_support": "Buy me a coffee",
        "apps_title": "Pick your program",
        "apps": {
            "lc": {
                "tag": "Laser engravers and cutters",
                "text": "An open-source program for laser engravers and cutters. Cut layers, line, fill and image engraving with six dithering methods, a camera overlay, a toolpath preview with the time of the job and a G-code viewer.",
                "points": ["GRBL (0.7 to 1.1 and newer) and Marlin over a serial port or the network", "Ruida / Trocen jobs as PLT / DXF", ("", "Tested on a Sculpfun S9 diode laser", tested("LightCreator"), "")],
                "shots": ["The editor with the Properties tab", "The preview of a job"],
            },
            "mc": {
                "tag": "CNC milling machines",
                "text": "Layers with an operation (outside, inside, on the line, pocket, drill) and a bit from the library, a 3D preview of the material, picture engraving and 3D relief, streaming to GRBL (0.7 to 1.1 and newer) with probing and macros.",
                "points": ["Bit library with seven kinds of bits", "3D view and an animated simulation", ("", "Tested on a TwoTrees TTC450Pro", tested("MillCreator"), "")],
                "shots": ["The 3D preview of the cuts", "The Control tab: START / STOP, position, jogging"],
            },
            "pc": {
                "tag": "Pen plotters",
                "text": "Pens as layers: colour, width, speed, outline and fill lines. A plot preview with the pen-up moves, the number of lifts and the time, stroke ordering to shorten the moves, and a pause to change the pen.",
                "points": ["Z axis or a servo pen lift, GRBL 0.7 to 1.1 and newer, AxiDraw / EggBot and HPGL plotters", "Pen library with the mark each pen makes", "Pictures drawn with dots or hatching", ["Tested on a pen plotter built after the ", ("Drawing Robot", DRAWING_ROBOT), " (Arduino UNO, CNC Shield, GRBL) · ", ("tested devices", tested("PenCreator"))]],
                "shots": ["The plot preview", "Pens as layers"],
            },
            "bc": {
                "tag": "Drawing, with no machine",
                "text": "The same editor without devices, G-code or a camera, with a page in place of a work area. It writes the same project files, so a drawing made here can be finished for a machine in the other programs.",
                "points": ["A page of your own: A5 to A1, Letter, Legal or any size", "The same import and export lists as the other programs", "Plugins that make shapes and read files work here too"],
                "shots": ["The editor with the Layers tab", "Page setup"],
                "status": "Drawing only",
            },
        },
        "btn_download": "Download",
        "btn_github": "Source on GitHub",
        "together_title": "Built together, on baseCreator",
        "together_text": "All four programs share one core, so a new tool or fix lands in every one of them.",
        "features": [
            ("38 languages", "Polish, English, German, Spanish, Chinese, Japanese and more."),
            ("Windows, macOS, Linux, FreeBSD", "Installer · .dmg · .deb · .rpm · .tar.gz · x86_64 and ARM64."),
            ("Free and open", "MIT or Apache-2.0 · no account · no subscription · no telemetry."),
            ("The same files everywhere", "LightBurn and MillMage · DXF · SVG · Illustrator and PDF · UGS Designer · PLT · one .cre project for every program."),
            ("Drawing", "Tabs of up to 10 drawings · node editing with keys · a picture under the drawing · print and PDF."),
            ("Pictures", "310 pictures in 9 categories · online icons · paste with Ctrl+V · levels · photo editor · shapes into a picture."),
            ("Picture styles", "21 styles · stippling · one continuous line · flow lines · hatching · live preview."),
            ("Preview and 3D", "G-code viewer · the milled piece in 3D and STL · navigation cube · preview as a tab."),
            ("G-code", "Numbered lines · stages and shapes · lines with errors in red · fast pockets on all cores."),
            ("Machine control", "One Control tab in every program · jogging · probing · macros · start from a line · firmware · USB pads and keyboards."),
            ("Safe jobs", "Trace the work first · one element at a time · only the work area · long lines in parts."),
            ("Camera", "Live view and RTSP · a panel for each camera · photo, video, time-lapse · the head moved aside."),
            ("Plotters and knives", "AxiDraw · EggBot · HPGL · drag knife · knife library · pen change."),
            ("Protected projects", "Owner and open passwords · XChaCha20-Poly1305 · the creator and the contributors."),
            ("3D on the graphics card", "OpenGL with an automatic fallback to the processor · works on older computers too · SpaceMouse · a block in 3D in a second."),
            ("AI assistants (MCP)", "Claude and other assistants draw, open and save projects in all four programs · design only, no machine · can be switched off."),
            ("Pictures of projects", "On the start screen of every program · in the Finder and the Linux file browsers a .cre wears the icon of the program that made it · hidden in protected projects."),
            ("Help and looks", "Quick guide (F1) · 18 colour schemes · Superman, Batman and Joker."),
        ],
        "plugins_title": "Plugins",
        "plugins_text": "Install generators, importers, G-code postprocessors and product previews from the official list with one click: Settings → Plugins… → Official plugins. Each one runs in a sandbox and works in every program that can use it.",
        "plugins_list": ["Your design on a T-shirt, a hoodie, a bag, a mug or a bottle, front and back (LightCreator, PenCreator)", "Circuit boards from KiCad, Gerber, EAGLE and EasyEDA", "Boxes with finger joints for a laser", "Nets of boxes to cut out of card", "Fractals, gears, holes on a circle", "Barcodes, x,y point files", "Postprocessors: line numbers, Mach3 / Mach4 / UCCNC, LinuxCNC"],
        "plugins_btn": "See all plugins",
        "dl_pkg_title": "Or with a package manager",
        "dl_pkg_rows": [
            ("macOS · Homebrew", "brew install --cask michalsarna/tap/lightcreator"),
            ("Windows · Scoop", "scoop bucket add creator https://github.com/michalsarna/scoop-bucket"),
            ("Windows · Scoop", "scoop install lightcreator"),
        ],
        "dl_pkg_note": "Use millcreator, pencreator or basecreator in place of lightcreator for the other programs. The same commands update to every new release. winget (MichalSarna.LightCreator and the others) follows once Microsoft has accepted the packages.",
        "dl_title": "Download",
        "dl_text": "Every release has ready packages. Pick your program and your system; the link takes you to the newest version.",
        "dl_cols": ["Windows", "macOS", "Linux"],
        "dl_win": "Installer (.exe)",
        "dl_mac": "Apple silicon / Intel (.dmg)",
        "dl_linux": ".deb / .rpm / .tar.gz",
        "dl_note": "macOS: the apps are not notarized yet, so open them the first time with right-click → Open. Check downloads with SHA256SUMS.txt. You can also build every program from source with Rust.",
        "dl_safety": "A laser and a milling machine are dangerous. Try every new job in the air first and never leave a running machine alone.",
        "support_title": "Support the project",
        "support_text": "The Creator apps are made after hours by one person and they are free for everyone. If they save you time or money, you can buy me a coffee. Thank you!",
        "support_other_title": "Other ways to help",
        "support_other": [
            ("Star the repositories", "it helps other makers find the programs"),
            ("Report bugs and ideas", "in the Issues of each repository:", [("LightCreator", new_issue("LightCreator")), ("MillCreator", new_issue("MillCreator")), ("PenCreator", new_issue("PenCreator")), ("BaseCreator", new_issue("baseCreator"))]),
            ("Test on your machine", "and tell how it went, especially plotters and Marlin; the machines tested so far:", [("LightCreator", tested("LightCreator")), ("MillCreator", tested("MillCreator")), ("PenCreator", tested("PenCreator"))]),
            ("Improve a translation", "or add clipart and materials"),
        ],
        "contact_title": "Contact",
        "contact_text": "A question, an idea or an offer of cooperation? Write through the form on GitHub: the author gets a notification and answers there. You need a free GitHub account, and the conversation is public, so do not put private data in it.",
        "contact_btn": "Write to the author",
        "contact_bug": "Found a bug? The Issues of the program are the best place for it.",
        "footer": "Made by Michał Sarna · MIT or Apache-2.0",
    },
    "pl": {
        "html_lang": "pl",
        "path": "pl/",
        "other": "en",
        "other_label": "English",
        "skip": "Przejdź do treści",
        "title": "Creator Apps · darmowe programy do laserów, frezarek CNC i ploterów",
        "desc": "LightCreator, MillCreator i PenCreator: darmowe programy open source do projektowania i G-code dla grawerek laserowych, frezarek CNC i ploterów pisakowych, oraz BaseCreator do rysowania bez maszyny. Windows, macOS i Linux, 38 języków.",
        "nav": ["Programy", "Wspólne", "Wtyczki", "Pobierz", "Wesprzyj", "Kontakt"],
        "hero_kicker": "Za darmo · open source · Windows, macOS, Linux",
        "hero_title": "Jedna rodzina programów do <em>lasera</em>, <em>frezarki CNC</em> i <em>plotera</em>",
        "hero_text": "Narysuj lub zaimportuj projekt, przypisz każdej warstwie zadanie, obejrzyj wynik w podglądzie i wyślij G-code do maszyny. To samo okno, te same narzędzia i te same skróty we wszystkich programach. Nie masz maszyny? BaseCreator to ten sam edytor do samego rysowania.",
        "cta_download": "Pobierz",
        "cta_support": "Postaw mi kawę",
        "apps_title": "Wybierz swój program",
        "apps": {
            "lc": {
                "tag": "Grawerki i wycinarki laserowe",
                "text": "Otwartoźródłowy program do grawerek i wycinarek laserowych. Warstwy cięcia, grawerowanie liniami, wypełnieniem i obrazem z sześcioma metodami ditheringu, nakładka z kamery, podgląd ścieżek z czasem pracy i przeglądarka G-code.",
                "points": ["GRBL (od 0.7 do 1.1 i nowszych) i Marlin przez port szeregowy lub sieć", "Zadania dla Ruida / Trocen jako PLT / DXF", ("", "Przetestowany na laserze diodowym Sculpfun S9", tested("LightCreator"), "")],
                "shots": ["Edytor z zakładką Właściwości", "Podgląd zadania"],
            },
            "mc": {
                "tag": "Frezarki CNC",
                "text": "Warstwy z operacją (na zewnątrz, wewnątrz, po linii, kieszeń, wiercenie) i frezem z biblioteki, podgląd materiału w 3D, grawerowanie obrazów i relief 3D, wysyłanie do GRBL (od 0.7 do 1.1 i nowszych) z sondowaniem i makrami.",
                "points": ["Biblioteka frezów, siedem rodzajów", "Widok 3D i animowana symulacja", ("", "Przetestowany na TwoTrees TTC450Pro", tested("MillCreator"), "")],
                "shots": ["Podgląd cięć w 3D", "Zakładka Sterowanie: START / STOP, pozycja, ruch"],
            },
            "pc": {
                "tag": "Plotery pisakowe",
                "text": "Pisaki jako warstwy: kolor, grubość, prędkość, kontur i wypełnienie liniami. Podgląd rysowania z ruchami przy podniesionym pisaku, liczbą podniesień i czasem, porządkowanie kresek i pauza na zmianę pisaka.",
                "points": ["Podnoszenie pisaka osią Z lub serwem, GRBL od 0.7 do 1.1 i nowszych, plotery AxiDraw / EggBot i HPGL", "Biblioteka pisaków ze śladem każdego z nich", "Obrazy rysowane kropkami lub kreskowaniem", ["Testowany na ploterze zbudowanym na wzór ", ("Drawing Robot", DRAWING_ROBOT), " (Arduino UNO, CNC Shield, GRBL) · ", ("sprawdzone urządzenia", tested("PenCreator"))]],
                "shots": ["Podgląd rysowania", "Pisaki jako warstwy"],
            },
            "bc": {
                "tag": "Rysowanie, bez maszyny",
                "text": "Ten sam edytor bez urządzeń, G-code i kamery, ze stroną zamiast pola roboczego. Zapisuje te same pliki projektu, więc rysunek zrobiony tutaj można przygotować dla maszyny w pozostałych programach.",
                "points": ["Własna strona: od A5 do A1, Letter, Legal lub dowolny rozmiar", "Te same listy importu i eksportu co w pozostałych programach", "Wtyczki tworzące kształty i czytające pliki działają także tutaj"],
                "shots": ["Edytor z kartą Warstwy", "Ustawienia strony"],
                "status": "Tylko rysowanie",
            },
        },
        "btn_download": "Pobierz",
        "btn_github": "Kod na GitHubie",
        "together_title": "Zbudowane razem, na baseCreator",
        "together_text": "Wszystkie cztery programy mają wspólny rdzeń, więc nowe narzędzie albo poprawka trafia do każdego z nich.",
        "features": [
            ("38 języków", "Polski, angielski, niemiecki, hiszpański, chiński, japoński i inne."),
            ("Windows, macOS, Linux, FreeBSD", "Instalator · .dmg · .deb · .rpm · .tar.gz · x86_64 i ARM64."),
            ("Darmowe i otwarte", "MIT lub Apache-2.0 · bez konta · bez abonamentu · bez telemetrii."),
            ("Te same pliki wszędzie", "LightBurn i MillMage · DXF · SVG · Illustrator i PDF · UGS Designer · PLT · jeden projekt .cre dla każdego programu."),
            ("Rysowanie", "Do 10 rysunków w zakładkach · edycja węzłów klawiszami · obraz pod rysunkiem · wydruk i PDF."),
            ("Obrazy", "310 obrazków w 9 kategoriach · ikony z sieci · wklejanie Ctrl+V · poziomy · edytor zdjęć · kształty jako obraz."),
            ("Style obrazu", "21 stylów · puentylizm · jedna ciągła linia · linie przepływu · kreskowanie · podgląd na żywo."),
            ("Podgląd i 3D", "Przeglądarka G-code · sfrezowany element w 3D i STL · kostka nawigacyjna · podgląd jako karta."),
            ("G-code", "Numerowane wiersze · etapy i kształty · błędne wiersze na czerwono · szybkie kieszenie na wszystkich rdzeniach."),
            ("Sterowanie maszyną", "Ta sama karta Sterowanie w każdym programie · ruch osiami · sondowanie · makra · start od wiersza · firmware · pady i klawiatury USB."),
            ("Bezpieczna praca", "Obrys przed startem · element po elemencie · tylko obszar roboczy · długie linie w częściach."),
            ("Kamera", "Obraz na żywo i RTSP · panel dla każdej kamery · zdjęcie, wideo, poklatkowe · głowica odsunięta na bok."),
            ("Plotery i noże", "AxiDraw · EggBot · HPGL · nóż wleczony · biblioteka noży · zmiana pisaka."),
            ("Chronione projekty", "Hasło właściciela i hasło otwarcia · XChaCha20-Poly1305 · twórca i współtwórcy."),
            ("3D na karcie graficznej", "OpenGL z automatycznym przejściem na procesor · działa też na starszych komputerach · SpaceMouse · blok w 3D w sekundę."),
            ("Asystenci AI (MCP)", "Claude i inni asystenci rysują, otwierają i zapisują projekty we wszystkich czterech programach · tylko projektowanie, bez maszyny · można wyłączyć."),
            ("Obrazki projektów", "Na ekranie startowym każdego programu · w Finderze i menedżerach plików Linuksa plik .cre ma ikonę programu, w którym powstał · ukryte w chronionych projektach."),
            ("Pomoc i wygląd", "Krótki przewodnik (F1) · 18 schematów kolorów · Superman, Batman i Joker."),
        ],
        "plugins_title": "Wtyczki",
        "plugins_text": "Generatory, importery, postprocesory G-code i podglądy na produkcie instalujesz jednym kliknięciem z oficjalnej listy: Ustawienia → Wtyczki… → Oficjalne wtyczki. Każda działa w piaskownicy i we wszystkich programach, które mogą jej użyć.",
        "plugins_list": ["Twój projekt na koszulce, bluzie, torbie, kubku lub butelce, przód i tył (LightCreator, PenCreator)", "Płytki PCB z KiCad, Gerber, EAGLE i EasyEDA", "Pudełka na wczepy do lasera", "Siatki brył do wycięcia z kartonu", "Fraktale, koła zębate, otwory na okręgu", "Kody kreskowe, pliki punktów x,y", "Postprocesory: numery linii, Mach3 / Mach4 / UCCNC, LinuxCNC"],
        "plugins_btn": "Zobacz wszystkie wtyczki",
        "dl_pkg_title": "Albo przez menedżer pakietów",
        "dl_pkg_rows": [
            ("macOS · Homebrew", "brew install --cask michalsarna/tap/lightcreator"),
            ("Windows · Scoop", "scoop bucket add creator https://github.com/michalsarna/scoop-bucket"),
            ("Windows · Scoop", "scoop install lightcreator"),
        ],
        "dl_pkg_note": "Dla pozostałych programów wpisz millcreator, pencreator lub basecreator zamiast lightcreator. Te same polecenia aktualizują do każdego nowego wydania. winget (MichalSarna.LightCreator i pozostałe) pojawi się, gdy Microsoft przyjmie pakiety.",
        "dl_title": "Pobierz",
        "dl_text": "Każde wydanie ma gotowe paczki. Wybierz program i system; link prowadzi do najnowszej wersji.",
        "dl_cols": ["Windows", "macOS", "Linux"],
        "dl_win": "Instalator (.exe)",
        "dl_mac": "Apple silicon / Intel (.dmg)",
        "dl_linux": ".deb / .rpm / .tar.gz",
        "dl_note": "macOS: programy nie są jeszcze notaryzowane, więc za pierwszym razem otwórz je przez prawy klik → Otwórz. Pobrane pliki sprawdzisz z SHA256SUMS.txt. Każdy program można też zbudować ze źródeł w Rust.",
        "dl_safety": "Laser i frezarka są niebezpieczne. Każde nowe zadanie najpierw sprawdź w powietrzu i nigdy nie zostawiaj pracującej maszyny bez nadzoru.",
        "support_title": "Wesprzyj projekt",
        "support_text": "Programy Creator powstają po godzinach, robi je jedna osoba i są darmowe dla wszystkich. Jeśli oszczędzają ci czas albo pieniądze, możesz postawić mi kawę. Dziękuję!",
        "support_other_title": "Inne sposoby pomocy",
        "support_other": [
            ("Daj gwiazdkę repozytoriom", "dzięki temu inni łatwiej znajdą programy"),
            ("Zgłaszaj błędy i pomysły", "w Issues każdego repozytorium:", [("LightCreator", new_issue("LightCreator")), ("MillCreator", new_issue("MillCreator")), ("PenCreator", new_issue("PenCreator")), ("BaseCreator", new_issue("baseCreator"))]),
            ("Przetestuj na swojej maszynie", "i opisz wynik, zwłaszcza plotery i Marlin; dotąd sprawdzone maszyny:", [("LightCreator", tested("LightCreator")), ("MillCreator", tested("MillCreator")), ("PenCreator", tested("PenCreator"))]),
            ("Popraw tłumaczenie", "albo dodaj cliparty i materiały"),
        ],
        "contact_title": "Kontakt",
        "contact_text": "Pytanie, pomysł albo propozycja współpracy? Napisz przez formularz na GitHubie: autor dostanie powiadomienie i tam odpowie. Potrzebne jest darmowe konto GitHub, a rozmowa jest publiczna, więc nie wpisuj w niej prywatnych danych.",
        "contact_btn": "Napisz do autora",
        "contact_bug": "Znalazłeś błąd? Najlepiej zgłosić go w Issues programu.",
        "footer": "Autor: Michał Sarna · MIT lub Apache-2.0",
    },
}

CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ICONS = {
    0: '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>',
    1: '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
    2: '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Z"/><path d="M9 12l2 2 4-4"/>',
    3: '<path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5Z"/><path d="M14 2v6h6"/><path d="M12 18v-6"/><path d="m9 15 3 3 3-3"/>',
    4: '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 12h18"/><path d="M12 3v18"/>',
    5: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3-3-9 9"/>',
    6: '<path d="M12 22a1 1 0 0 1 0-20 10 9 0 0 1 10 9 5 5 0 0 1-5 5h-2.25a1.75 1.75 0 0 0-1.4 2.8l.3.4a1.75 1.75 0 0 1-1.4 2.8z" /> <circle cx="13.5" cy="6.5" r=".5" fill="currentColor" /> <circle cx="17.5" cy="10.5" r=".5" fill="currentColor" /> <circle cx="6.5" cy="12.5" r=".5" fill="currentColor" /> <circle cx="8.5" cy="7.5" r=".5" fill="currentColor" />',
    7: '<path d="M21 8 12 3 3 8v8l9 5 9-5Z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>',
    8: '<path d="M11 14h10"/><path d="M16 4h2a2 2 0 0 1 2 2v1.344"/><path d="m17 18 4-4-4-4"/><path d="M8 4H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 1.793-1.113"/><rect x="8" y="2" width="8" height="4" rx="1"/>',
    9: '<circle cx="12" cy="12" r="9"/><path d="m12 7 3 3h-2v4h2l-3 3-3-3h2v-4H9Z"/>',
    10: '<path d="M3 3h18v18H3Z" stroke-dasharray="3 3"/><path d="m9 12 2 2 4-4"/>',
    11: '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3Z"/><circle cx="12" cy="13" r="3"/>',
    12: '<path d="m12 19 7-7 3 3-7 7-3-3Z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5Z"/><path d="m2 2 7.6 7.6"/><circle cx="11" cy="11" r="2"/>',
    13: '<rect width="18" height="11" x="3" y="11" rx="2" ry="2" /> <path d="M7 11V7a5 5 0 0 1 10 0v4" />',
    14: '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
    15: '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
    16: '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><circle cx="10" cy="12" r="2"/><path d="m20 17-1.296-1.296a2.41 2.41 0 0 0-3.408 0L9 22"/>',
    17: '<circle cx="13.5" cy="6.5" r=".5"/><circle cx="17.5" cy="10.5" r=".5"/><circle cx="8.5" cy="7.5" r=".5"/><circle cx="6.5" cy="12.5" r=".5"/><path d="M12 2a10 10 0 0 0 0 20c1.7 0 3-1.3 3-3 0-.8-.3-1.5-.8-2-.5-.5-.8-1.2-.8-2 0-1.7 1.3-3 3-3h2.4c2.3 0 4.2-1.9 4.2-4.2C23 4.3 18 2 12 2Z"/>',
}


def json_ld(lang):
    """Structured data for search engines: the programs as free software applications."""
    t = T[lang]
    apps = [
        {
            "@type": "SoftwareApplication",
            "name": name_of(repo),
            "description": t["apps"][aid]["text"],
            "applicationCategory": "DesignApplication",
            "operatingSystem": "Windows, macOS, Linux, FreeBSD",
            "softwareVersion": VERSIONS[repo].lstrip("v"),
            "url": GH + repo,
            "downloadUrl": f"{GH}{repo}/releases/latest",
            "license": ["https://opensource.org/license/mit", "https://www.apache.org/licenses/LICENSE-2.0"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "author": {"@type": "Person", "name": "Michał Sarna"},
        }
        for aid, repo, _, _ in APPS
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": apps}, ensure_ascii=False, indent=1).replace("</", "<\\/")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def point(p):
    """A line of a card: a text, (before, link text, url, after), or a list of texts and (link text, url)."""
    if isinstance(p, str):
        return esc(p)
    if isinstance(p, list):
        return "".join(esc(x) if isinstance(x, str) else f'<a href="{x[1]}">{esc(x[0])}</a>' for x in p)
    before, label, url, after = p
    return f'{esc(before)}<a href="{url}">{esc(label)}</a>{esc(after)}'


def page(lang):
    t = T[lang]
    up = "../" if t["path"] else ""
    other_href = (up + T[t["other"]]["path"]) or "./"
    nav_ids = ["apps", "together", "plugins", "download", "support", "contact"]
    nav = "".join(f'<a href="#{i}">{esc(n)}</a>' for i, n in zip(nav_ids, t["nav"]))

    cards = []
    for i, (aid, repo, icon, shots) in enumerate(APPS):
        a = t["apps"][aid]
        status = f'<span class="status">{esc(a["status"])}</span> ' if a.get("status") else ""
        pts = "".join(f"<li>{CHECK}{point(p)}</li>" for p in a["points"])
        figs = "".join(
            f'<figure><img src="{up}img/{s}.webp" alt="{esc(cap)}" width="1280" height="800" loading="lazy"><figcaption>{esc(cap)}</figcaption></figure>'
            for s, cap in zip(shots, a["shots"])
        )
        cards.append(f"""
      <article class="app app-{aid}" id="{repo.lower()}">
        <div class="app-text">
          <header>
            <img src="{up}img/{icon}.png" alt="" width="64" height="64">
            <div><h3>{name_of(repo)}</h3><p class="tag">{esc(a["tag"])}</p></div>
          </header>
          {status}<span class="ver">{VERSIONS[repo]}</span>
          <p>{esc(a["text"])}</p>
          <ul class="checks">{pts}</ul>
          <div class="actions">
            <a class="btn primary" href="{GH}{repo}/releases/latest">{esc(t["btn_download"])}</a>
            <a class="btn" href="{GH}{repo}">{esc(t["btn_github"])}</a>
          </div>
        </div>
        <div class="shots">{figs}</div>
      </article>""")

    feats = "".join(
        f'<div class="feat"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg><h3>{esc(h)}</h3><p>{esc(p)}</p></div>'
        for i, (h, p) in enumerate(t["features"])
    )
    plist = "".join(f"<li>{CHECK}{esc(p)}</li>" for p in t["plugins_list"])
    rows = "".join(
        f"""<tr><th scope="row"><img src="{up}img/{icon}.png" alt="" width="28" height="28">{name_of(repo)} <span class="ver">{VERSIONS[repo]}</span></th>
          <td><a href="{GH}{repo}/releases/latest">{esc(t["dl_win"])}</a></td>
          <td><a href="{GH}{repo}/releases/latest">{esc(t["dl_mac"])}</a></td>
          <td><a href="{GH}{repo}/releases/latest">{esc(t["dl_linux"])}</a></td></tr>"""
        for _, repo, icon, _ in APPS
    )
    th = "".join(f'<th scope="col">{c}</th>' for c in t["dl_cols"])
    pkg = "".join(f'<tr><th scope="row">{esc(system)}</th><td><code>{esc(cmd)}</code></td></tr>' for system, cmd in t["dl_pkg_rows"])
    def other_item(item):
        h, p, *links = item
        more = " " + " · ".join(f'<a href="{u}">{esc(n)}</a>' for n, u in links[0]) if links else ""
        return f"<li><strong>{esc(h)}</strong> {esc(p)}{more}</li>"
    other = "".join(other_item(i) for i in t["support_other"])
    url = BASE + t["path"]

    return f"""<!doctype html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t["title"])}</title>
<meta name="description" content="{esc(t["desc"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="pl" href="{BASE}pl/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(t["title"])}">
<meta property="og:description" content="{esc(t["desc"])}">
<meta property="og:image" content="{BASE}img/og.jpg">
<meta property="og:locale" content="{"pl_PL" if lang == "pl" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f2125">
<link rel="icon" href="{up}img/favicon.png">
<script type="application/ld+json">{json_ld(lang)}</script>
<link rel="stylesheet" href="{up}style.css">
<script>try{{localStorage.setItem("creatorapps-lang","{lang}")}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="./"><img src="{up}img/basecreator.png" alt="" width="32" height="32">Creator Apps</a>
    <nav>{nav}</nav>
    <a class="lang" href="{other_href}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="wrap">
      <p class="kicker">{esc(t["hero_kicker"])}</p>
      <h1>{t["hero_title"]}</h1>
      <p class="lead">{esc(t["hero_text"])}</p>
      <div class="actions">
        <a class="btn primary big" href="#download">{esc(t["cta_download"])}</a>
        <a class="btn coffee big" href="{BMC}">☕ {esc(t["cta_support"])}</a>
      </div>
      <div class="trio">
        <a href="#lightcreator"><img src="{up}img/lightcreator.png" alt="" width="72" height="72"><span>LightCreator</span></a>
        <a href="#millcreator"><img src="{up}img/millcreator.png" alt="" width="72" height="72"><span>MillCreator</span></a>
        <a href="#pencreator"><img src="{up}img/pencreator.png" alt="" width="72" height="72"><span>PenCreator</span></a>
        <a href="#basecreator"><img src="{up}img/basecreator.png" alt="" width="72" height="72"><span>BaseCreator</span></a>
      </div>
    </div>
  </section>

  <section id="apps" class="wrap">
    <h2>{esc(t["apps_title"])}</h2>{"".join(cards)}
  </section>

  <section id="together" class="band">
    <div class="wrap">
      <h2>{esc(t["together_title"])}</h2>
      <p class="sub">{esc(t["together_text"])}</p>
      <div class="feats">{feats}</div>
    </div>
  </section>

  <section id="plugins" class="wrap split">
    <div>
      <h2>{esc(t["plugins_title"])}</h2>
      <p>{esc(t["plugins_text"])}</p>
      <a class="btn" href="{PLUGINS}">{esc(t["plugins_btn"])}</a>
    </div>
    <ul class="checks">{plist}</ul>
  </section>

  <section id="download" class="band">
    <div class="wrap">
      <h2>{esc(t["dl_title"])}</h2>
      <p class="sub">{esc(t["dl_text"])}</p>
      <div class="table"><table><thead><tr><td></td>{th}</tr></thead><tbody>{rows}</tbody></table></div>
      <h3 class="pkg">{esc(t["dl_pkg_title"])}</h3>
      <div class="table"><table><tbody>{pkg}</tbody></table></div>
      <p class="note">{esc(t["dl_pkg_note"])}</p>
      <p class="note">{esc(t["dl_note"])}</p>
      <p class="note warn">⚠️ {esc(t["dl_safety"])}</p>
    </div>
  </section>

  <section id="support" class="wrap split">
    <div class="coffee-box">
      <h2>{esc(t["support_title"])}</h2>
      <p>{esc(t["support_text"])}</p>
      <a class="btn coffee big" href="{BMC}">☕ buymeacoffee.com/michalsarna</a>
    </div>
    <div>
      <h3>{esc(t["support_other_title"])}</h3>
      <ul class="plain">{other}</ul>
    </div>
  </section>

  <section id="contact" class="band">
    <div class="wrap">
      <h2>{esc(t["contact_title"])}</h2>
      <p class="sub">{esc(t["contact_text"])}</p>
      <a class="btn primary big" href="{CONTACT}">✉️ {esc(t["contact_btn"])}</a>
      <p class="note">{esc(t["contact_bug"])}</p>
    </div>
  </section>
</main>

<footer class="wrap foot">
  <span>{esc(t["footer"])}</span>
  <span><a href="{GH}LightCreator">LightCreator</a> · <a href="{GH}MillCreator">MillCreator</a> · <a href="{GH}PenCreator">PenCreator</a> · <a href="{GH}baseCreator">BaseCreator</a> · <a href="{BMC}">Buy Me a Coffee</a> · <a href="{CONTACT}">{esc(t["contact_title"])}</a> · <a href="privacy/">{esc(PRIVACY[lang]["title"])}</a></span>
</footer>
</body>
</html>
"""


def privacy_part(x):
    """A paragraph, a list or a table of privacy.py."""
    if isinstance(x, str):
        return f"<p>{x.replace('{contact}', CONTACT)}</p>"
    if isinstance(x, list):
        return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    head = "".join(f'<th scope="col">{c}</th>' for c in x[0])
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in x[1:])
    return f'<div class="table"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


def privacy_page(lang):
    t, p = T[lang], PRIVACY[lang]
    up = "../../" if t["path"] else "../"
    other = T[t["other"]]
    body = "".join(f"\n  <h2>{esc(h)}</h2>\n  " + "\n  ".join(privacy_part(x) for x in parts) for h, parts in p["sections"])
    return f"""<!doctype html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])} · LightCreator, MillCreator, PenCreator, BaseCreator</title>
<meta name="description" content="{esc(p["desc"])}">
<link rel="canonical" href="{BASE}{t["path"]}privacy/">
<link rel="alternate" hreflang="en" href="{BASE}privacy/">
<link rel="alternate" hreflang="pl" href="{BASE}pl/privacy/">
<link rel="alternate" hreflang="x-default" href="{BASE}privacy/">
<meta name="theme-color" content="#1f2125">
<link rel="icon" href="{up}img/favicon.png">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<a class="skip" href="#main">{esc(t["skip"])}</a>
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="../"><img src="{up}img/basecreator.png" alt="" width="32" height="32">Creator Apps</a>
    <nav></nav>
    <a class="lang" href="{up}{other["path"]}privacy/" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a>
  </div>
</header>

<main id="main" class="wrap legal">
  <h1>{esc(p["title"])}</h1>
  <p class="note">LightCreator · MillCreator · PenCreator · BaseCreator. {p["updated"].format(UPDATED[lang])}</p>
  <p>{p["lead"]}</p>{body}
</main>

<footer class="wrap foot">
  <span>{esc(t["footer"])}</span>
  <span><a href="../">Creator Apps</a> · <a href="{CONTACT}">{esc(t["contact_title"])}</a></span>
</footer>
</body>
</html>
"""


if __name__ == "__main__":
    for lang in T:
        out = ROOT / T[lang]["path"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        html = page(lang)
        if lang == "en":
            # first visit from a Polish browser goes to the Polish page; a choice made later is kept
            html = html.replace(
                '<script>try{localStorage.setItem("creatorapps-lang","en")}catch(e){}</script>',
                '<script>try{var s=localStorage.getItem("creatorapps-lang");'
                'if(!s&&/^pl\\b/i.test(navigator.language||"")){location.replace("pl/")}'
                'else{localStorage.setItem("creatorapps-lang","en")}}catch(e){}</script>',
            )
        out.write_text(html, encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
        out = ROOT / T[lang]["path"] / "privacy" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(privacy_page(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))

    # For search engines: both languages, each pointing at the other.
    urls = "".join(
        f"""  <url>
    <loc>{BASE}{T[lang]["path"]}{sub}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE}{sub}"/>
    <xhtml:link rel="alternate" hreflang="pl" href="{BASE}pl/{sub}"/>
  </url>
"""
        for sub in ("", "privacy/")
        for lang in T
    )
    (ROOT / "sitemap.xml").write_text(
        f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
{urls}</urlset>
""",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    print("wrote sitemap.xml, robots.txt")
