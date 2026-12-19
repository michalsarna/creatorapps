"""The privacy policy of the programs, in the languages of the page. `build.py` makes privacy/index.html and pl/privacy/index.html.

The address https://michalsarna.github.io/creatorapps/privacy/ is in the manifests of the winget packages: keep it. When a program
starts to keep or send something new, say it here and change UPDATED.

A paragraph is a string (HTML), a list is a list of strings, a table is a tuple of rows (the first one is the head).
"""

UPDATED = {"en": "20 December 2026", "pl": "20 grudnia 2026"}

_FOLDERS = (
    ("Windows", "<code>%APPDATA%\\baseCreator</code>"),
    ("macOS", "<code>~/Library/Application Support/baseCreator</code>"),
    ("Linux, FreeBSD", "<code>$XDG_DATA_HOME/baseCreator</code>, <code>~/.local/share/baseCreator</code>"),
)

_GITHUB = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
_REPORT = "https://github.com/michalsarna/LightCreator/security/advisories/new"

PRIVACY = {
    "en": {
        "title": "Privacy policy",
        "desc": "What LightCreator, MillCreator, PenCreator and BaseCreator keep on your computer, what they send over the network and how to delete it.",
        "updated": "In force from {}.",
        "lead": "This policy covers the programs LightCreator, MillCreator, PenCreator and BaseCreator, their official plugins and this website. In short: <strong>your data stays on your computer</strong>. There is no account, no telemetry, no advertising and no analytics, and the author does not receive your projects, settings, pictures or any other data from the programs.",
        "sections": [
            ("Who is responsible", [
                "The programs are made by Michał Sarna as free, open-source software. They run on your computer and have no server of their own, so the author does not collect, store, sell or share personal information from them. You can check this in the source code: <a href=\"https://github.com/michalsarna/LightCreator\">LightCreator</a>, <a href=\"https://github.com/michalsarna/MillCreator\">MillCreator</a>, <a href=\"https://github.com/michalsarna/PenCreator\">PenCreator</a>, <a href=\"https://github.com/michalsarna/baseCreator\">BaseCreator</a>.",
            ]),
            ("What is kept on your computer", [
                "The programs keep what they need to work in one folder, which they share:",
                (("System", "Folder"),) + _FOLDERS,
                [
                    "<strong>Settings</strong> of each program (<code>apps/&lt;program&gt;/app.ron</code>): the language and the look, the size of the window, and the list of recently opened files with their paths.",
                    "<strong>Devices</strong>, in the same file: the name and the settings of your machines, the serial port or the network address, and the addresses and settings of your cameras. An address of a camera or a machine that has a user name and a password in it is kept as you typed it, not encrypted.",
                    "<strong>Your name, e-mail address and a free text</strong> (<code>author.json</code>), only if you type them in under <em>Program options → Author</em>.",
                    "<strong>Unsaved work</strong>: a recovery file for a drawing that has no file yet. It is removed when you save or discard the drawing.",
                    "<strong>Libraries</strong>: your clipart gallery, materials, bits or pens, layer presets, saved positions, control devices, plugins and copies of the settings of a controller.",
                    "<strong>Photos and videos</strong> of a project that has no file yet (<code>camera</code>).",
                ],
            ]),
            ("What is in the files you save", [
                "Projects, G-code, exports, backups and recordings are saved where you choose. Think of what is in them before you give them to somebody:",
                [
                    "<strong>A project</strong> (<code>.cre</code>) holds the drawing, your notes, the settings of the layers, the name and the size of the machine it was made for, a small picture of the drawing, and who created and edited it: the program, its version, the time and, if you have set them, your name, e-mail address and the free text. The address and the port of the machine and the addresses of the cameras are not written into it. A project can be protected with a password; it is then encrypted.",
                    "<strong>A backup</strong> (<em>Help → Download backup…</em>) holds the settings, with the devices, the addresses of the cameras and the recent files, and the clipart gallery.",
                    "<strong>Diagnostics</strong> (<em>Help → Export diagnostics (zip)…</em>, in LightCreator, MillCreator and PenCreator) hold the version, the settings of the device and of its controller, the messages exchanged with the machine and the open project (LightCreator) or the last G-code (MillCreator, PenCreator). The user names and the passwords in the addresses of cameras are hidden. <strong>In MillCreator and PenCreator up to version 1.3.5 they are not</strong>, so update the program before you make such a file. Look through it before you give it to somebody: it holds your work. The program only saves the file; it is sent nowhere unless you attach it to a report.",
                ],
            ]),
            ("Cameras and recordings", [
                "A camera is used only when you have set one up, and its picture is read only for the camera view, the overlay under the drawing, the recordings you switch on and the built-in web server described below. An overlay picture is saved in the project with the drawing. Pictures are processed on your computer. Photos, time-lapse pictures and videos are saved next to the project or in the folder you choose, and are never uploaded. A camera in your network (RTSP, HTTP and others) is connected to directly, from your computer to the address you typed; the connection is only as private as the camera makes it, and many cameras send the picture and the password without encryption. If the camera shows people, it is up to you to tell them and to follow the law of your country.",
            ]),
            ("What goes over the network", [
                "The programs work without the internet. They connect only here:",
                (
                    ("When", "Where", "What is sent"),
                    ("The program starts, or you choose <em>Check for updates…</em>", "api.github.com (GitHub)", "A question about the newest release, with the name of the program. Can be switched off in <em>Program options</em>."),
                    ("The program starts, or you open the list of plugins", "michalsarna.github.io (GitHub Pages)", "A request for the list of official plugins, and the plugin you choose to install. The check at the start can be switched off in the <em>Plugins</em> window."),
                    ("You search for clipart online", "api.iconify.design (Iconify)", "The words you search for, and requests for the pictures found."),
                    ("You download a picture from an address", "The address you typed", "A request for that file."),
                    ("You connect a machine or a camera", "The serial port or the network address you set", "Commands and the job; the camera gets your user name and password if its address has them."),
                    ("You click a link (help, download, video…)", "Your web browser", "The browser opens the page."),
                ),
                "As with every connection, the server you connect to sees your IP address. Your drawings, files, settings, name and e-mail address are not part of any of these requests to GitHub or Iconify. What these services do with the requests is in their own rules: see the <a href=\"" + _GITHUB + "\">privacy statement of GitHub</a> and <a href=\"https://iconify.design/\">Iconify</a>.",
            ]),
            ("The built-in web server", [
                "Each program has a small web server that is <strong>off until you switch it on</strong>. It shows the state of the machine, the project (its name, description and picture) and the cameras (their names, the picture, and the address, unless it has a user name and a password in it), and can stop or move the machine. Up to LightCreator 1.4.5 and MillCreator and PenCreator 1.3.5 the address is given with its password. It answers only on your own computer unless you allow other computers in the network, and every request needs the access phrase. The connection is not encrypted, so allow it only in a network you trust, and change the phrase first. Nothing is sent to the author or to any other server.",
            ]),
            ("AI assistants (MCP)", [
                "If you set up an AI assistant to start a program as an MCP server, the assistant can make and read drawings and open and save projects for you. The program itself sends nothing over the network for this, but what the assistant reads is handled by the assistant and the company behind it, under their rules. It can be switched off in <em>Program options</em>.",
            ]),
            ("Plugins", [
                "Plugins are small scripts that run inside the program and have no access to the network or to your files, apart from a file you open with them.",
            ]),
            ("How long it is kept, and how to delete it", [
                [
                    "Everything stays on your computer until you delete it. Removing a program leaves your settings in place, so that they are there when you install it again.",
                    "To delete the data of one program, close it and delete its folder in <code>apps</code>; to delete everything, delete the whole <code>baseCreator</code> folder. The folder of the programs is listed above.",
                    "The list of recent files can be emptied in the <em>Open recent</em> menu. Your name and e-mail address can be cleared under <em>Program options → Author</em>; in projects you have saved before they stay until you change or delete those files.",
                    "Files you have saved elsewhere (projects, exports, backups, recordings) are yours to delete.",
                ],
                "The author holds no data about you from the programs, so there is nothing to ask for, correct or delete on the author's side.",
            ]),
            ("This website and reports on GitHub", [
                "This website has no cookies, no analytics and no forms. It remembers the chosen language in your browser. It is hosted on GitHub Pages, and GitHub may log the IP address of visitors. When you write an issue or a discussion on GitHub, it is public and is kept by GitHub under its privacy statement; look through what you attach.",
            ]),
            ("Children", [
                "The programs are tools for everybody and do not knowingly collect information from anybody, children included.",
            ]),
            ("Changes and questions", [
                "When the programs start to keep or send something new, this page is changed and gets a new date. Earlier versions are in the <a href=\"https://github.com/michalsarna/creatorapps/commits/main/privacy.py\">history of the page</a>.",
                "Questions: <a href=\"{contact}\">write in the discussions</a> (public), or use a <a href=\"" + _REPORT + "\">private report on GitHub</a> for something that should not be public.",
            ]),
        ],
    },
    "pl": {
        "title": "Polityka prywatności",
        "desc": "Co LightCreator, MillCreator, PenCreator i BaseCreator zapisują na Twoim komputerze, co wysyłają przez sieć i jak to usunąć.",
        "updated": "Obowiązuje od {}.",
        "lead": "Ta polityka dotyczy programów LightCreator, MillCreator, PenCreator i BaseCreator, ich oficjalnych wtyczek oraz tej strony. W skrócie: <strong>Twoje dane zostają na Twoim komputerze</strong>. Nie ma konta, telemetrii, reklam ani statystyk, a autor nie otrzymuje z programów Twoich projektów, ustawień, zdjęć ani żadnych innych danych.",
        "sections": [
            ("Kto odpowiada", [
                "Programy tworzy Michał Sarna jako wolne oprogramowanie o otwartym kodzie. Działają na Twoim komputerze i nie mają własnego serwera, więc autor nie zbiera z nich, nie przechowuje, nie sprzedaje ani nie udostępnia danych osobowych. Możesz to sprawdzić w kodzie źródłowym: <a href=\"https://github.com/michalsarna/LightCreator\">LightCreator</a>, <a href=\"https://github.com/michalsarna/MillCreator\">MillCreator</a>, <a href=\"https://github.com/michalsarna/PenCreator\">PenCreator</a>, <a href=\"https://github.com/michalsarna/baseCreator\">BaseCreator</a>.",
            ]),
            ("Co jest zapisywane na Twoim komputerze", [
                "Programy trzymają to, co jest im potrzebne do pracy, w jednym wspólnym folderze:",
                (("System", "Folder"),) + _FOLDERS,
                [
                    "<strong>Ustawienia</strong> każdego programu (<code>apps/&lt;program&gt;/app.ron</code>): język i wygląd, rozmiar okna oraz lista ostatnio otwieranych plików ze ścieżkami.",
                    "<strong>Urządzenia</strong>, w tym samym pliku: nazwa i ustawienia maszyn, port szeregowy lub adres sieciowy oraz adresy i ustawienia kamer. Adres kamery lub maszyny, w którym jest nazwa użytkownika i hasło, jest zapisany tak, jak go wpiszesz, bez szyfrowania.",
                    "<strong>Imię i nazwisko, adres e-mail i dowolny tekst</strong> (<code>author.json</code>), tylko jeśli je wpiszesz w <em>Opcje programu → Autor</em>.",
                    "<strong>Niezapisana praca</strong>: plik odzyskiwania dla rysunku, który nie ma jeszcze pliku. Znika po zapisaniu lub odrzuceniu rysunku.",
                    "<strong>Biblioteki</strong>: galeria clipartów, materiały, frezy lub pisaki, presety warstw, zapisane pozycje, urządzenia sterujące, wtyczki i kopie ustawień sterownika.",
                    "<strong>Zdjęcia i filmy</strong> projektu, który nie ma jeszcze pliku (<code>camera</code>).",
                ],
            ]),
            ("Co jest w plikach, które zapisujesz", [
                "Projekty, G-code, eksporty, kopie zapasowe i nagrania zapisują się tam, gdzie wskażesz. Zanim je komuś przekażesz, pomyśl, co w nich jest:",
                [
                    "<strong>Projekt</strong> (<code>.cre</code>) zawiera rysunek, notatki, ustawienia warstw, nazwę i rozmiar maszyny, dla której powstał, mały obrazek rysunku oraz informację, kto go utworzył i edytował: program, jego wersję, czas i, jeśli je ustawisz, imię i nazwisko, adres e-mail oraz dowolny tekst. Adres i port maszyny ani adresy kamer nie są w nim zapisywane. Projekt można zabezpieczyć hasłem; jest wtedy zaszyfrowany.",
                    "<strong>Kopia zapasowa</strong> (<em>Pomoc → Pobierz kopię zapasową…</em>) zawiera ustawienia, w tym urządzenia, adresy kamer i ostatnie pliki, oraz galerię clipartów.",
                    "<strong>Diagnostyka</strong> (<em>Pomoc → Eksportuj diagnostykę (zip)…</em>, w LightCreatorze, MillCreatorze i PenCreatorze) zawiera wersję, ustawienia urządzenia i jego sterownika, komunikaty wymieniane z maszyną oraz otwarty projekt (LightCreator) lub ostatni G-code (MillCreator, PenCreator). Nazwy użytkownika i hasła w adresach kamer są ukryte. <strong>W MillCreatorze i PenCreatorze do wersji 1.3.5 nie są</strong>, więc zaktualizuj program, zanim utworzysz taki plik. Przejrzyj go, zanim go komuś przekażesz: zawiera Twoją pracę. Program tylko zapisuje plik; nigdzie go nie wysyła, trafi do innych tylko wtedy, gdy sam dołączysz go do zgłoszenia.",
                ],
            ]),
            ("Kamery i nagrania", [
                "Kamera jest używana tylko wtedy, gdy ją ustawisz, a jej obraz jest odczytywany tylko dla widoku z kamery, nakładki pod rysunkiem, nagrań, które włączysz, i wbudowanego serwera WWW opisanego niżej. Obraz nakładki jest zapisywany w projekcie razem z rysunkiem. Obraz jest przetwarzany na Twoim komputerze. Zdjęcia, zdjęcia poklatkowe i filmy zapisują się obok projektu lub w wybranym folderze i nigdy nie są wysyłane. Z kamerą w Twojej sieci (RTSP, HTTP i inne) komputer łączy się bezpośrednio, pod wpisanym adresem; połączenie jest tak prywatne, jak pozwala na to kamera, a wiele kamer przesyła obraz i hasło bez szyfrowania. Jeśli kamera pokazuje ludzi, to Ty odpowiadasz za poinformowanie ich i przestrzeganie prawa swojego kraju.",
            ]),
            ("Co jest wysyłane przez sieć", [
                "Programy działają bez internetu. Łączą się tylko tutaj:",
                (
                    ("Kiedy", "Dokąd", "Co jest wysyłane"),
                    ("Program startuje albo wybierasz <em>Sprawdź aktualizacje…</em>", "api.github.com (GitHub)", "Pytanie o najnowsze wydanie, z nazwą programu. Można to wyłączyć w <em>Opcjach programu</em>."),
                    ("Program startuje albo otwierasz listę wtyczek", "michalsarna.github.io (GitHub Pages)", "Prośba o listę oficjalnych wtyczek i o wtyczkę, którą chcesz zainstalować. Sprawdzanie przy starcie można wyłączyć w oknie <em>Wtyczki</em>."),
                    ("Szukasz clipartów w internecie", "api.iconify.design (Iconify)", "Szukane słowa i prośby o znalezione obrazki."),
                    ("Pobierasz obrazek z adresu", "Wpisany adres", "Prośba o ten plik."),
                    ("Łączysz się z maszyną lub kamerą", "Ustawiony port szeregowy lub adres sieciowy", "Polecenia i zadanie; kamera dostaje nazwę użytkownika i hasło, jeśli są w jej adresie."),
                    ("Klikasz odnośnik (pomoc, pobieranie, film…)", "Twoja przeglądarka", "Przeglądarka otwiera stronę."),
                ),
                "Jak przy każdym połączeniu, serwer, z którym się łączysz, widzi Twój adres IP. Żadne z tych zapytań do GitHuba i Iconify nie zawiera Twoich rysunków, plików, ustawień, imienia i nazwiska ani adresu e-mail. O tym, co te usługi robią z zapytaniami, mówią ich własne zasady: zobacz <a href=\"" + _GITHUB + "\">oświadczenie GitHuba o prywatności</a> i <a href=\"https://iconify.design/\">Iconify</a>.",
            ]),
            ("Wbudowany serwer WWW", [
                "Każdy program ma mały serwer WWW, który jest <strong>wyłączony, dopóki go nie włączysz</strong>. Pokazuje stan maszyny, projekt (nazwę, opis i obrazek) i kamery (nazwy, obraz oraz adres, o ile nie ma w nim nazwy użytkownika i hasła), a także pozwala zatrzymać lub przesunąć maszynę. Do wersji LightCreator 1.4.5 oraz MillCreator i PenCreator 1.3.5 adres jest podawany razem z hasłem. Odpowiada tylko na Twoim komputerze, chyba że dopuścisz inne komputery w sieci, a każde zapytanie wymaga hasła dostępu. Połączenie nie jest szyfrowane, więc dopuszczaj je tylko w zaufanej sieci i najpierw zmień hasło. Nic nie trafia do autora ani na żaden inny serwer.",
            ]),
            ("Asystenci AI (MCP)", [
                "Jeśli ustawisz asystenta AI tak, by uruchamiał program jako serwer MCP, asystent może tworzyć i czytać rysunki oraz otwierać i zapisywać projekty. Sam program nic w tym celu nie wysyła przez sieć, ale tym, co asystent przeczyta, zajmuje się asystent i stojąca za nim firma, według swoich zasad. Można to wyłączyć w <em>Opcjach programu</em>.",
            ]),
            ("Wtyczki", [
                "Wtyczki to małe skrypty, które działają wewnątrz programu i nie mają dostępu do sieci ani do Twoich plików, poza plikiem, który nimi otworzysz.",
            ]),
            ("Jak długo to zostaje i jak to usunąć", [
                [
                    "Wszystko zostaje na Twoim komputerze, dopóki tego nie usuniesz. Odinstalowanie programu nie usuwa ustawień, żeby były na miejscu po ponownej instalacji.",
                    "Aby usunąć dane jednego programu, zamknij go i usuń jego folder w <code>apps</code>; aby usunąć wszystko, usuń cały folder <code>baseCreator</code>. Położenie folderu jest podane wyżej.",
                    "Listę ostatnich plików można wyczyścić w menu <em>Otwórz ostatnie</em>. Imię i nazwisko oraz adres e-mail można usunąć w <em>Opcje programu → Autor</em>; w projektach zapisanych wcześniej zostają, dopóki nie zmienisz lub nie usuniesz tych plików.",
                    "Pliki zapisane gdzie indziej (projekty, eksporty, kopie zapasowe, nagrania) usuwasz sam.",
                ],
                "Autor nie ma żadnych danych o Tobie z programów, więc po jego stronie nie ma czego udostępniać, poprawiać ani usuwać.",
            ]),
            ("Ta strona i zgłoszenia na GitHubie", [
                "Ta strona nie ma ciasteczek, statystyk ani formularzy. Zapamiętuje w przeglądarce wybrany język. Działa na GitHub Pages, a GitHub może zapisywać adresy IP odwiedzających. Zgłoszenie lub dyskusja na GitHubie są publiczne i przechowuje je GitHub według swojego oświadczenia o prywatności; przejrzyj to, co dołączasz.",
            ]),
            ("Dzieci", [
                "Programy są narzędziami dla wszystkich i świadomie nie zbierają informacji od nikogo, także od dzieci.",
            ]),
            ("Zmiany i pytania", [
                "Gdy programy zaczną zapisywać lub wysyłać coś nowego, ta strona zostanie zmieniona i dostanie nową datę. Wcześniejsze wersje są w <a href=\"https://github.com/michalsarna/creatorapps/commits/main/privacy.py\">historii strony</a>.",
                "Pytania: <a href=\"{contact}\">napisz w dyskusjach</a> (publicznie) albo użyj <a href=\"" + _REPORT + "\">prywatnego zgłoszenia na GitHubie</a>, jeśli coś nie powinno być publiczne.",
            ]),
        ],
    },
}
