"""Treści podstron aplikacji LeoKodum (generator: tools/strony_aplikacji.py).
status: test (test zamknięty, grupa testerów), sprawdzanie (u Google), wewnetrzny (testy
wewnętrzne, lista e-mail), przygotowanie. pakiet: identyfikator w Google Play (strona /testuj/). Zrzuty: ścieżki od katalogu repo, 9:16."""

GRUPA = "https://groups.google.com/g/testerzy-leokodum/about"
# Zgłoszenia do testów (Formularz Google na koncie LeoKodum, zbiera zweryfikowany adres konta Google)
FORMULARZ = "https://docs.google.com/forms/d/e/1FAIpQLSd1Bbr5Vi16ea9eRQMGxrsRrHzWg1b1k4rmXl7nEIobA3SL-Q/viewform"
MAIL = "leokodum@mail.com"
TEL = "+48 884 322 324"
TEL_LINK = "+48884322324"


def zrzuty(katalog, pliki):
    return [(f"{katalog}/{p}", o) for p, o in pliki]


APLIKACJE = [
    {
        "slug": "opp-assist",
        "seo_tytul": "Odcinkowy pomiar prędkości: aplikacja OPP Assist",
        "seo_opis": "Aplikacja na odcinkowy pomiar prędkości. Liczy średnią prędkość z GPS, daje sygnał przed odcinkiem i podpowiada, ile możesz jechać. Działa z Android Auto.", "pakiet": "pl.leokodum.oppassist", "nazwa": "OPP Assist", "tag": "Dla kierowców", "ikona": "ikona-opp.png?v=2",
        "status": "test",
        "krotko": "Pilnuje średniej prędkości na odcinkowym pomiarze prędkości.",
        "zrzuty": zrzuty("opp-assist/sklep", [
            ("1-ready.png", "Gotowy do jazdy, wybrany limit"), ("2-approach.png", "Sygnał przed odcinkiem"),
            ("3-auto.png", "Pomiar: średnia i ile wolno jechać do końca"), ("4-over.png", "Średnia powyżej limitu"),
            ("5-done.png", "Wynik po przejeździe"),
        ]),
        "wstep": "Pilnuje Twojej średniej prędkości na odcinkowym pomiarze prędkości (OPP). Sam rozpoznaje znane odcinki, daje sygnał przed wjazdem i podpowiada, z jaką prędkością możesz jechać do końca odcinka.",
        "sekcje": [
            ("Uczy się Twoich odcinków", [
                "Pierwszy przejazd zaznaczasz przyciskami START i STOP.",
                "Przy kolejnych aplikacja sama rozpoznaje odcinek, także kierunek jazdy, i mierzy średnią od wjazdu do wyjazdu.",
            ]),
            ("Sygnał przed odcinkiem", [
                "Około 10 sekund przed wjazdem na zapamiętany odcinek słyszysz sygnał, a przy wyjeździe inny.",
                "Dźwięki grają kanałem nawigacji, więc w samochodzie lecą przez głośniki.",
            ]),
            ("Limit z wyboru", [
                "Dopuszczalną prędkość wybierasz jednym dotknięciem, od 30 do 140 km/h.",
                "Średnia świeci na zielono albo na czerwono, a aplikacja podpowiada, ile możesz jechać do końca odcinka.",
            ]),
            ("Android Auto", [
                "Stan pomiaru, średnia i podpowiedź na ekranie samochodu.",
                "Po połączeniu z autem aplikacja pyta, czy ją uruchomić.",
            ]),
            ("Oficjalne odcinki z krajowej bazy", [
                "Odcinki pochodzą z oficjalnego wykazu odcinkowych pomiarów prędkości Głównego Inspektoratu Transportu Drogowego (GITD), razem z obowiązującymi limitami.",
                "Kierowcy tylko uzupełniają bazę: przejazdy są anonimowo porównywane z wykazem, a do innych trafiają wyłącznie odcinki z wykazu. Udostępnianie wymaga Twojej zgody.",
                "Odcinki z okolicy pobierasz jednym przyciskiem. Darmowa wersja pobiera odcinki w promieniu 150 km, wersja płatna nie będzie miała ograniczenia zasięgu.",
            ]),
            ("Kilka telefonów", [
                "Odcinki synchronizują się między Twoimi telefonami po wpisaniu wspólnego kodu.",
            ]),
        ],
        "uwaga": "Bez reklam, bez kont i logowania. Średnia jest liczona z prędkości GPS, więc nie skacze przy słabym sygnale. Aplikacja nie zastępuje uwagi kierowcy: zawsze przestrzegaj przepisów i znaków drogowych.",
    },
    {
        "slug": "mecz",
        "seo_tytul": "Nagrywanie meczu z wynikiem na filmie: aplikacja Mecz",
        "seo_opis": "Nagraj mecz dziecka telefonem z tablicą wyniku, nazwami drużyn i czasem gry od razu w filmie. Bez montażu po meczu. Aplikacja na Androida.", "pakiet": "pl.leokodum.mecz", "nazwa": "Mecz", "tag": "Dla rodziców i trenerów", "ikona": "ikona-mecz.png?v=2",
        "status": "test", "poziome": True,
        "zrzuty": zrzuty("mecz/sklep", [
            ("1-nagrywanie.png", "Nagrywanie z przyciskami GOL i zegarem"), ("2-gol.png", "Po bramce: wynik miga, można cofnąć"),
            ("3-przerwa.png", "Zatrzymany zegar w przerwie"), ("4-gotowy-film.png", "Gotowy film z tablicą"),
        ]),
        "krotko": "Nagrywanie meczów telefonem z tablicą wyniku i czasem gry od razu w filmie.",
        "wstep": "Nagrywasz mecz telefonem, a nazwy drużyn, wynik i czas gry są wypalane w filmie na żywo. Po meczu nie trzeba nic montować.",
        "sekcje": [
            ("Tablica wyniku w filmie", [
                "Wpisujesz drużyny i wybierasz ich kolory, a nazwy zostają zapamiętane na kolejne mecze.",
                "Szeroki pasek u góry kadru: nazwy, wynik pośrodku i zegar meczu w rogu.",
                "Po bramce wynik przez chwilę miga, żeby było ją widać na nagraniu.",
            ]),
            ("Proste przyciski", [
                "GOL po lewej i po prawej dodaje bramkę gospodarzom albo gościom.",
                "Cofnij zdejmuje ostatnią bramkę, jeśli kliknąłeś za wcześnie.",
                "Zegar meczu włączasz i zatrzymujesz jednym dotknięciem, a przytrzymanie go zeruje, np. przed drugą połową.",
                "Nagrywanie ma osobny przycisk, niezależny od zegara.",
                "Przybliżanie dwoma palcami, podwójne stuknięcie wraca do 1×.",
            ]),
            ("Przerwy, czołówka i zakończenie", [
                "Przycisk stop pyta: przerwa czy koniec meczu. W przerwie zegar staje, a po wznowieniu film ma planszę „Część 2” i zegar biegnie dalej.",
                "Na początku filmu 5-sekundowa czołówka z drużynami, a na końcu wynik i plansza LeoKodum.",
            ]),
            ("Tablica do nagranego wcześniej filmu", [
                "Wybierasz z galerii mecz nagrany bez tablicy i klikasz gole oraz zegar w chwilach, w których dzieją się na filmie.",
                "Aplikacja zapisuje nowy film z tablicą w każdej klatce, a oryginał zostaje.",
            ]),
            ("Gotowe pliki", [
                "Filmy trafiają do galerii, do folderu Mecze, z datą i nazwami drużyn w nazwie pliku.",
                "Działa bez internetu.",
            ]),
        ],
        "uwaga": "Najlepiej nagrywać w poziomie, z telefonem na statywie lub uchwycie.",
    },
    {
        "slug": "kafelki",
        "seo_tytul": "Gra dla dzieci 3-6 lat na Androida: Kafelki | LeoKodum",
        "seo_opis": "Spokojna gra dla przedszkolaka: kolory, kształty, liczenie i balony. Pięć trybów zabawy, polskie polecenia głosowe, bez reklam i bez przegrywania.", "pakiet": "pl.leokodum.kafelki", "nazwa": "Kafelki", "tag": "Dla przedszkolaków", "ikona": "ikona-kafelki.png?v=2",
        "status": "test",
        "krotko": "Spokojna, wesoła gra dla dzieci w wieku 3-6 lat: kolory, kształty, liczenie i balony.",
        "wstep": "Spokojna, wesoła gra dla dzieci w wieku 3-6 lat. Pięć trybów zabawy, a w każdym kafelki z buziami, które kołyszą się i mrugają. Za postępy dziecko dostaje naklejki, rangi i awatary. Tu nie da się przegrać.",
        "zrzuty": zrzuty("kafelki/sklep", [
            ("1-menu-916.png", "Menu z pięcioma trybami"), ("2-lap-916.png", "Łap kafelki"),
            ("3-kolory-916.png", "Kolory"), ("4-liczenie-916.png", "Liczenie"),
            ("5-ksztalty-916.png", "Kształty"), ("6-balony-916.png", "Balony"),
        ]),
        "sekcje": [
            ("Pięć trybów zabawy", [
                "<strong>Łap kafelki:</strong> dotknięcie daje konfetti, gwiazdkę i dźwięk jak na cymbałkach, a szybkie łapanie gra melodię.",
                "<strong>Kolory:</strong> szukasz koloru z polecenia, a pomyłka uczy jego nazwy.",
                "<strong>Liczenie:</strong> cyfry dotykane po kolei, głos liczy razem z dzieckiem, od 3 do 10.",
                "<strong>Kształty:</strong> kółko, kwadrat, trójkąt, gwiazdka i serduszko.",
                "<strong>Balony:</strong> kolorowe balony z buziami do przebijania, zanim odlecą.",
            ]),
            ("Nagrody i postępy", [
                "Za każdy nowy poziom „BRAWO!”, fanfara, fajerwerki i tańczący lew.",
                "Album 80 naklejek: każda kolejna wymaga więcej poziomów, a kropki pokazują, ile zostało do następnej.",
                "20 rang do zdobycia i 22 awatary, nowe za kolejne rangi.",
                "Rekord poziomu w każdym trybie zabawy.",
            ]),
            ("Coraz ciekawiej", [
                "Trzy poziomy trudności na start: 🐢, 🐇 i 🚀.",
                "Z kolejnymi poziomami dochodzą nowe kolory i kształty, pływające kafelki, złote kafelki za 3 gwiazdki, odliczanie, a w Balonach wiatr.",
                "Gra sama dopasowuje tempo do dziecka.",
                "Lektor nie przeszkadza: milczy, gdy dziecku idzie dobrze, i podpowiada dopiero, gdy coś nie wychodzi.",
            ]),
            ("Dla rodzica", [
                "Bez reklam, bez zakupów w aplikacji, bez internetu.",
                "Nie zbiera żadnych danych.",
                "Wyjście z gry: przytrzymaj ✕, więc maluch nie wyjdzie przypadkiem.",
                "Pełny ekran, dotyk wieloma palcami (można grać we dwoje), działa na telefonach składanych.",
            ]),
        ],
        "uwaga": "Polecenia głosowe korzystają z polskiego syntezatora mowy w telefonie.",
    },
    {
        "slug": "test-iq",
        "seo_tytul": "Test IQ na wesoło: łamigłówki dla dzieci i dorosłych",
        "seo_opis": "Łamigłówki logiczne ułożone jak w teście inteligencji, w trzech zeszytach wiekowych. Na końcu wynik i profil zdolności. Zabawa, nie diagnoza.", "pakiet": "pl.leokodum.testiq", "nazwa": "Test IQ na wesoło", "tag": "Dla dzieci i dorosłych", "ikona": "ikona-testiq.png?v=1",
        "status": "test",
        "krotko": "Łamigłówki ułożone jak w prawdziwym teście inteligencji, w trzech zeszytach wiekowych.",
        "wstep": "Łamigłówki ułożone jak w prawdziwym teście inteligencji. Każda dobra odpowiedź podnosi poziom trudności, a na końcu dostajesz wynik w skali IQ, krzywą wyników i profil zdolności.",
        "zrzuty": zrzuty("test-iq/sklep", [
            ("1-start.png", "Wybór zeszytu"), ("2-przedszkole.png", "Zeszyt Przedszkole"),
            ("3-szkola.png", "Zeszyt Szkoła"), ("4-dorosli.png", "Zeszyt Dorośli"),
            ("5-wynik.png", "Wynik i profil zdolności"), ("6-ciemny.png", "Ciemny motyw"),
        ]),
        "sekcje": [
            ("Trzy zeszyty", [
                "<strong>Przedszkole (4-6 lat):</strong> 10 zadań z obrazkami, bez limitu czasu, czytane na głos.",
                "<strong>Szkoła (7-15 lat):</strong> 15 zadań, 60 sekund na każde.",
                "<strong>Dorośli:</strong> 20 zadań, 45 sekund na każde.",
                "Szkoła i Dorośli mają osobne pytania, więc nic się między nimi nie powtarza.",
            ]),
            ("Rośnie razem z graczem", [
                "Każdy zeszyt ma stopnie trudności: dobry wynik przenosi wyżej, dwie słabsze gry z rzędu obniżają stopień.",
                "Aplikacja pamięta ostatnie pytania, więc w kolejnych grach rzadko się powtarzają.",
                "Rangi za czas spędzony na łamigłówkach.",
            ]),
            ("Rodzaje zadań", [
                "Ciągi liczb, matryce figur, analogie słowne i „co nie pasuje”.",
                "Obracanie figur w wyobraźni, liczenie, zagadki logiczne i wnioskowanie.",
                "Zadania na pamięć: zapamiętaj obrazki albo cyfry.",
            ]),
            ("Wynik", [
                "Wynik w skali IQ i miejsce na krzywej wyników.",
                "Profil zdolności: liczby, logika, język, pamięć, wyobraźnia, spostrzegawczość.",
                "Przegląd zadań z wyjaśnieniem poprawnej odpowiedzi i najlepszy wynik w każdym zeszycie.",
            ]),
            ("Dla rodzica", [
                "Bez reklam, bez zakupów w aplikacji, bez internetu.",
                "Nie zbiera żadnych danych i nie wymaga uprawnień.",
                "Za każdym razem inne zadania, jasny i ciemny motyw.",
            ]),
        ],
        "uwaga": "To zabawa inspirowana testami inteligencji. Wynik nie jest diagnozą ani prawdziwym pomiarem IQ.",
    },
    {
        "slug": "matlogika", "pakiet": "pl.leokodum.matlogika", "nazwa": "Matlogika", "tag": "Dla uczniów klas 1-8", "ikona": "ikona-matlogika.png?v=1",
        "status": "test",
        "krotko": "Matematyka i logika bez końca: zadania, ixcoiny, rangi i codzienna skrzynia.",
        "wstep": "Matematyka i logika dla szkoły podstawowej, która nie ma mety. Zadania płyną bez końca, trudność dopasowuje się do dziecka, a za dobre rozwiązania są ixcoiny i coraz wyższe rangi.",
        "zrzuty": zrzuty("matlogika/sklep", [
            ("1-start.png", "Ekran główny: ranga, seria dni, cel dnia"), ("2-geometria.png", "Geometria z rysunkiem"),
            ("3-zagadka.png", "Zagadka, trudne zadanie za podwójną nagrodę"), ("4-kwadrat.png", "Kwadrat magiczny, ciemny motyw"),
            ("5-rangi.png", "Rangi"), ("6-ciekawostki.png", "Kolekcja ciekawostek"),
        ]),
        "sekcje": [
            ("Siedem tematów", [
                "Działania, ułamki, procenty, geometria z rysunkami, zadania tekstowe, ciągi oraz zagadki i łamigłówki.",
                "Zadania są generowane, więc za każdym razem są inne. Program sięga od klasy 1 do klasy 8.",
            ]),
            ("Dopasowuje się do dziecka", [
                "Na starcie dziecko podaje wiek, a potem trudność ustawia się sama: dobre odpowiedzi podnoszą poziom, a pomyłki go obniżają.",
                "Mniej więcej co czwarte zadanie jest trudniejsze i warte podwójnie.",
            ]),
            ("Ixcoiny i rangi", [
                "+1 ixcoin za zadanie, +2 za trudne, bonusy za serię bez pomyłki i za nowy poziom.",
                "Podpowiedzi w trzech stopniach kosztują 1, 2 i 3 ixcoiny.",
                "20 rang, skrzynia dnia rosnąca z każdym kolejnym dniem i cel dnia: 15 zadań.",
            ]),
            ("Lektor i ciekawostki", [
                "Za cel dnia jest ciekawostka „Czy wiesz, że…” czytana przez lektora, z muzyką. Ciekawostki trafiają do kolekcji.",
                "Gdy zadanie się nie uda, Marta tłumaczy, jak się rozwiązuje takie zadania.",
            ]),
            ("Dla rodzica", [
                "Bez reklam, bez zakupów w aplikacji, bez internetu.",
                "Nie zbiera żadnych danych i nie wymaga uprawnień.",
            ]),
        ],
        "uwaga": "Ixcoiny to punkty w grze: nie da się ich kupić ani wymienić na pieniądze. Lektor i muzyka są zapisane w aplikacji, więc działa bez internetu.",
    },
    {
        "slug": "niko-19",
        "seo_tytul": "Trening dla dzieci w domu: aplikacja Niko 19 | LeoKodum",
        "seo_opis": "Codzienny trening dla młodych sportowców: 36 ćwiczeń z obrazkami, rangi, test sprawności co dwa tygodnie i rady o jedzeniu. Aplikacja na Androida.", "pakiet": "pl.leokodum.niko19", "nazwa": "Niko 19", "tag": "Dla młodych sportowców", "ikona": "ikona-torpedo.png?v=3",
        "status": "test", "kwadratowe": True,
        "krotko": "Codzienny trening dla dzieci z diamencikami, rangami, testem sprawności i radami o jedzeniu sportowca.",
        "wstep": "Codzienny trening dla młodych sportowców. Krótkie ćwiczenia jedno po drugim, każde z obrazkiem pokazującym poprawną technikę. Za każdy trening dziecko zbiera diamenciki, rangi i nowe awatary, a co dwa tygodnie sprawdza w teście sprawności, ile już potrafi.",
        "zrzuty": zrzuty("niko-19/zrzuty", [
            ("1-start.png", "Ekran główny: ranga, seria dni i cel tygodnia"),
            ("2-test-sprawnosci.png", "Test sprawności z wykresem postępu"),
            ("3-nowy-rekord.png", "Nowy rekord w przysiadach"),
            ("4-jedzenie.png", "Jedzenie sportowca"),
        ]),
        "sekcje": [
            ("Trening krok po kroku", [
                "36 ćwiczeń, po 12 na każdą rangę: przysiady, pompki, deski, wykroki, mostki, skoki, pajacyki, krab, wspinaczka i wiele innych.",
                "Trening dnia układa się sam, a kolejne dni się nie powtarzają.",
                "Każde ćwiczenie ma obrazek z poprawną techniką, więc od razu widać, jak je zrobić.",
                "Przy każdym ćwiczeniu odliczanie czasu i podpowiedź, co będzie dalej.",
                "Drugi trening tego samego dnia daje połowę diamencików, a kolejne liczą się już tylko do formy.",
            ]),
            ("Motywacja", [
                "Diamenciki za każdy zaliczony trening i mnożnik za serię dni.",
                "Rangi do zdobycia i cel tygodnia.",
                "Awatary do odblokowania za zebrane diamenciki.",
            ]),
            ("Karta piłkarza", [
                "Każdy zawodnik ma kartę jak w grach piłkarskich: szybkość, siła, skoczność, równowaga i wytrzymałość.",
                "Każde ćwiczenie buduje konkretne cechy, a po treningu widać, ile punktów przybyło.",
                "Karta przechodzi z brązu do srebra, złota i diamentu. Złoto to kilkanaście treningów, diament wymaga paru miesięcy regularnej pracy.",
            ]),
            ("Słowniczek ćwiczeń", [
                "Przy każdym ćwiczeniu: jak je zrobić, po co i na co uważać.",
            ]),
            ("Test sprawności", [
                "Co 14 dni krótki test: przysiady i pompki na kolanach w 30 sekund oraz deska na czas, mierzona przez aplikację.",
                "Rekordy i wykres ostatnich wyników pokazują postęp.",
                "Dziecko porównuje się tylko ze sobą, bez rankingów i porównań z innymi.",
            ]),
            ("Jedzenie sportowca", [
                "Proste zasady: zdrowy talerz, regularne posiłki, woda, co zjeść przed treningiem i po nim.",
                "Ogólne zalecenia oparte na rekomendacjach żywieniowych dla dzieci, bez liczenia kalorii, odchudzania i suplementów.",
                "Osobna karta z informacjami dla rodzica.",
            ]),
            ("Dla rodzica", [
                "Kilku zawodników na jednym telefonie, każdy ze swoimi wynikami.",
                "Kopia postępu do pliku, którą można wczytać na innym telefonie. Wczytanie wymaga PIN-u rodzica.",
                "Działa w całości na telefonie, bez internetu i bez kont. Bez reklam.",
            ]),
        ],
        "uwaga": "Ćwicz w bezpiecznym miejscu, z wolną przestrzenią wokół. Przy bólu lub urazie przerwij trening.",
    },
    {
        "slug": "kids-locknet",
        "seo_tytul": "Blokada internetu na telefonie dziecka: Kids LockNet",
        "seo_opis": "Zablokuj internet i hotspot na telefonie dziecka z Androidem. Harmonogram i odblokowanie tylko PIN-em rodzica. Zobacz, jak działa Kids LockNet.", "pakiet": "pl.leokodum.kidslocknet", "nazwa": "Kids LockNet", "tag": "Dla rodziców", "ikona": "ikona-kidslocknet.png?v=1",
        "status": "test", "film": "GIfikOUxhIA",
        "krotko": "Blokada internetu i hotspotu na telefonie dziecka, odblokowanie tylko PIN-em rodzica.",
        "wstep": "Ochrona rodzicielska, która blokuje cały internet na telefonie dziecka, także udostępnianie go przez hotspot. Odblokować może tylko rodzic, wpisując PIN na tym telefonie.",
        "zrzuty": zrzuty("kids-locknet/sklep", [
            ("1-zablokowany.png", "Internet zablokowany"), ("2-kod-pin.png", "Wpisywanie PIN-u"),
            ("3-czas.png", "Wybór czasu odblokowania"), ("4-otwarta-play.png", "Internet odblokowany"),
        ]),
        "sekcje": [
            ("Jak to działa", [
                "Jeden duży przycisk: czerwony, gdy internet jest zablokowany, zielony, gdy odblokowany.",
                "Po podaniu PIN-u wybierasz czas: 15 minut, godzinę albo do ręcznego włączenia blokady.",
                "Po upływie czasu blokada wraca sama, także po restarcie telefonu.",
                "Po kilku błędnych próbach PIN-u wpisywanie jest czasowo blokowane.",
            ]),
            ("Hotspot pod kontrolą", [
                "Hotspot można zablokować razem z internetem albo osobno, gdy internet ma działać.",
                "Próba włączenia hotspotu kończy się jego wyłączeniem i powiadomieniem, a ekran ustawień hotspotu prosi o PIN.",
            ]),
            ("Harmonogram", [
                "Blokada w wybranych godzinach, np. na noc albo na czas lekcji.",
                "Do wyboru: blokada internetu i hotspotu albo tylko hotspotu.",
                "Zmiana daty i godziny w telefonie jest chroniona, więc nie da się w ten sposób przesunąć harmonogramu.",
            ]),
            ("Ochrona ustawień", [
                "Ustawienia aplikacji są chronione PIN-em rodzica, także gdy internet jest odblokowany.",
                "Po podaniu PIN-u ustawienia są dostępne przez 10 minut.",
            ]),
            ("Sprawdzone przez niezależny audyt", [
                "Wersja 0.5.0 przeszła niezależny audyt, który szukał sposobów na obejście blokady. Wszystkie 11 znalezionych słabych miejsc jest poprawionych.",
                "Ekrany ustawień daty, użytkowników, opcji programisty i Przestrzeni prywatnej w Androidzie 15 są zasłonięte do podania PIN-u.",
                "Działa obok Family Link.",
            ]),
            ("Prywatność", [
                "Bez chmury, kont i zdalnego sterowania.",
                "Aplikacja nie ma dostępu do internetu i nie zbiera żadnych danych.",
                "Blokada działa przez lokalny VPN, który odrzuca ruch na tym telefonie i z niczym się nie łączy.",
            ]),
        ],
        "uwaga": "Blokadę da się obejść, np. przez tryb awaryjny lub reset telefonu. Zapomnianego PIN-u nie da się przywrócić. Podczas rozmów ekran pozostaje odsłonięty, a na nakładce jest przycisk połączenia alarmowego.",
    },
    {
        "slug": "szatnia-pro",
        "seo_tytul": "Aplikacja dla trenera piłki nożnej: Szatnia Pro",
        "seo_opis": "Kadra, treningi, powołania, tablica taktyczna i mecz na żywo z dwiema kamerami. Aplikacja dla trenera piłki nożnej, od dzieci po seniorów.", "pakiet": "pl.leokodum.szatniapro", "nazwa": "Szatnia Pro", "tag": "Dla trenerów piłki nożnej", "ikona": "ikona-szatniapro.png?v=1",
        "status": "wewnetrzny", "film": "O35yNIdf53Q",
        "krotko": "Asystent trenera piłkarskiego: kadra, powołania, tablica taktyczna i mecz na żywo z kamerami.",
        "zrzuty": zrzuty("szatnia-pro/sklep", [
            ("1-powolania.png", "Powołania przez WhatsApp lub SMS"), ("2-tablica.png", "Tablica: podania, biegi, rywale"),
            ("3-strzelec.png", "Gol: wybór strzelca i asysty"), ("4-mecz.png", "Mecz na żywo z kamerami"),
            ("5-analizy.png", "Forma, frekwencja, strzelcy"), ("6-kadra.png", "Kadra drużyny"),
        ]),
        "wstep": "Wszystko, czego potrzebuje trener piłki nożnej: od drużyn dzieci grających 5×5 po seniorów w składzie 11×11. Kadra, treningi, powołania, tablica taktyczna, a w meczu telefon trenera steruje dwiema kamerami.",
        "sekcje": [
            ("Kadra i powołania", [
                "Zawodnicy z numerem, pozycją i kontaktem, obecność na treningach jednym dotknięciem.",
                "Gotowa wiadomość z powołaniem: data, zbiórka, strój. Wysyłasz sam przez WhatsApp lub SMS.",
            ]),
            ("Tablica taktyczna", [
                "Formacje dla 5×5, 7×7, 9×9 i 11×11, rywale i piłka.",
                "Strzałki podań, biegów i prowadzenia piłki, gotowa tablica do udostępnienia.",
            ]),
            ("Mecz na żywo", [
                "Telefon trenera jest pilotem dwóch kamer 4K na statywie, bez internetu.",
                "Gol ze strzelcem i asystą, zmiany i rzuty jednym dotknięciem. Wynik, statystyki i minuty liczą się same.",
            ]),
            ("Prywatność", [
                "Bez kont i reklam. Dane drużyny i nagrania zostają w telefonach.",
            ]),
        ],
        "uwaga": "Abonament przez Google Play: pierwsze 7 dni za darmo, potem miesięcznie albo rocznie.",
    },
    {
        "slug": "styl-jazdy",
        "seo_tytul": "Ocena stylu jazdy kierowcy: aplikacja Styl Jazdy",
        "seo_opis": "Aplikacja ocenia styl jazdy w skali 0-100: przyspieszanie, hamowanie, zakręty i płynność. Porównanie kierowców w rodzinie lub firmie, Android Auto.", "pakiet": "pl.leokodum.styljazdy", "nazwa": "Styl Jazdy", "tag": "Dla kierowców", "ikona": "ikona-styljazdy.png?v=1",
        "status": "test",
        "krotko": "Ocena stylu jazdy kierowców w rodzinie lub firmie w skali 0-100.",
        "zrzuty": zrzuty("styl-jazdy/sklep", [
            ("1-drive.png", "Ocena stylu jazdy na żywo"), ("2-opp.png", "Odcinek: średnia, limit i dystans"),
            ("3-launch.png", "0-100 km/h z międzyczasami"), ("4-g.png", "Przeciążenia i rekordy"),
            ("5-drivers.png", "Ranking kierowców"),
        ]),
        "wstep": "Wybierz, kto jedzie, i ruszaj. Styl Jazdy ocenia przyspieszanie, hamowanie, zakręty, płynność i tempo, a potem porównuje kierowców w rodzinie lub firmie.",
        "sekcje": [
            ("Ocena każdej jazdy", [
                "Wynik w skali 0-100 i wskazówka, co poprawić.",
                "Osobne wyniki i ranking dla wielu kierowców.",
                "Auta rozpoznawane po Bluetooth, więc wyniki są też osobno dla każdego auta.",
            ]),
            ("Pomiary", [
                "Przeciążenia na żywo i rekordy.",
                "Pomiar 0-100 km/h z międzyczasami, tylko na zamkniętym terenie.",
                "Duży zegar na ekranie telefonu i w aucie.",
            ]),
            ("Odcinkowe pomiary prędkości", [
                "Oficjalne odcinki z wykazu Głównego Inspektoratu Transportu Drogowego (GITD), z obowiązującymi limitami. Z subskrypcją pobierasz je dla całej Polski.",
                "Komunikat głosowy ok. 10 sekund przed odcinkiem, duża średnia, odległość do końca i wynik po przejeździe.",
                "Pomiar startuje na właściwym punkcie, a zjazd z odcinka przed końcem przerywa go z komunikatem.",
                "Gdy masz zapas na średniej, aplikacja daje znać z przymrużeniem oka.",
            ]),
            ("Android Auto", [
                "Średnia, limit i wynik odcinka na ekranie samochodu.",
                "Pomiar można włączyć prosto z ekranu auta.",
            ]),
            ("Prywatność", [
                "Wyniki zostają w telefonie, trasy nie zapisujemy.",
                "Odcinki wysyłamy do wspólnej bazy tylko za Twoją zgodą.",
                "Wystarczy telefon w uchwycie.",
            ]),
        ],
        "uwaga": "Wyniki pomiarów z telefonu są orientacyjne, a o prędkości zawsze decydują znaki i przepisy. Aplikacja jest płatna w subskrypcji: 7 dni za darmo, potem plan miesięczny albo roczny, do anulowania w każdej chwili w Sklepie Play.",
    },
    {
        "slug": "skaner-sieci",
        "seo_tytul": "Skaner sieci Wi-Fi na Androida: kto jest w Twojej sieci",
        "seo_opis": "Sprawdź, jakie urządzenia są podłączone do Twojego Wi-Fi, co jest zagrożeniem i jak to poprawić. Skan sieci lokalnej i raport PDF z telefonu.", "pakiet": "pl.leokodum.skanersieci", "nazwa": "Skaner Sieci", "tag": "Dla domu i instalatorów", "ikona": "ikona-skanersieci.png?v=1",
        "status": "test",
        "krotko": "Urządzenia w sieci, stan Wi-Fi, możliwe zagrożenia i raport PDF.",
        "zrzuty": zrzuty("skaner-sieci/sklep", [
            ("1-siec.png", "Urządzenia w sieci"), ("2-ryzyka.png", "Zagrożenia i zalecenia"),
            ("3-wifi.png", "Sieci Wi-Fi i kanały"), ("4-zdrowie.png", "Zdrowie sieci"), ("5-czuwanie.png", "Czuwanie"),
        ]),
        "wstep": "Pokazuje, co jest w Twojej sieci: urządzenia, ich nazwy i otwarte usługi. Wskazuje możliwe zagrożenia i podpowiada, co poprawić, sprawdza Wi-Fi i połączenie z internetem, a w tle może czuwać nad siecią.",
        "sekcje": [
            ("Urządzenia w sieci", [
                "Skan całej sieci lokalnej w kilkadziesiąt sekund.",
                "Nazwy, producenci i rodzaje urządzeń: routery, drukarki, kamery, telewizory, NAS i inne.",
                "Własne opisy urządzeń i historia skanów: co doszło, a co zniknęło.",
            ]),
            ("Zagrożenia i zalecenia", [
                "Kamery i panele dostępne z internetu oraz porty otwarte w routerze przez UPnP.",
                "Usługi bez hasła lub bez szyfrowania, możliwy konflikt adresów IP i drugi router w sieci.",
                "Przy każdym ustaleniu zalecenie, co zrobić.",
            ]),
            ("Wi-Fi i zdrowie sieci", [
                "Sieci w okolicy, siła sygnału i wykres kanałów, który pomaga wybrać mniej zatłoczony kanał.",
                "Opóźnienia do routera i do internetu, DNS, DHCP, podwójny NAT i CGNAT.",
            ]),
            ("Czuwanie", [
                "Co 15, 30 albo 60 minut sprawdza sieć i daje znać o nowym urządzeniu, z jego nazwą i producentem.",
                "Urządzenia oznaczone jako znane nie są zgłaszane.",
                "Cisza nocna zbiera zdarzenia z nocy w jedno poranne powiadomienie.",
            ]),
            ("Narzędzia i raporty", [
                "Przy każdym urządzeniu: ping z wykresem, trasa, test portu i Wake-on-LAN.",
                "Raport PDF i eksport do CSV, np. dla klienta po montażu.",
            ]),
        ],
        "uwaga": "Skanuj tylko sieci, którymi zarządzasz lub na które masz zgodę właściciela.",
    },
    {
        "slug": "minus34",
        "seo_tytul": "Minus 34: strzelanka na Androida bez reklam i internetu",
        "seo_opis": "Strzelanka z widokiem z góry, sterowana jednym kciukiem. Agent Kret zjeżdża 34 poziomy pod ziemię. Bez reklam, bez zakupów, działa offline.", "pakiet": "pl.leokodum.minus34", "nazwa": "Minus 34", "tag": "Gra zręcznościowa", "ikona": "ikona-minus34.png?v=1",
        "status": "test",
        "krotko": "Strzelanka z widokiem z góry: agent Kret zjeżdża 34 poziomy pod ziemię, żeby wyłączyć Rdzeń.",
        "zrzuty": zrzuty("minus34/sklep", [
            ("1-boss.png", "Strażnik szybu: Mech-Strażnik na poziomie -8"), ("2-poziom.png", "Poziom -5: walka z ochroną"),
            ("3-historia.png", "Wstęp: Rdzeń na dnie Ośrodka Zenit"), ("4-tytul.png", "Ekran tytułowy"),
            ("5-winda.png", "Winda i radio z Bazy"), ("6-zasady.png", "Zasady z lektorem: znajdźki"),
        ]),
        "wstep": "Ośrodek Zenit milczy od 72 godzin. Agent Kret zjeżdża 34 poziomy pod ziemię, żeby wyłączyć Rdzeń - maszynę, która uczy się od ludzi. Strzelanka z widokiem z góry w duchu starych automatów, sterowana jednym kciukiem.",
        "sekcje": [
            ("Jeden kciuk", [
                "Joystick w panelu pod planszą, palec nie zasłania akcji.",
                "Broń celuje i strzela sama - ty wybierasz, gdzie stanąć, kiedy zrobić zryw i rzucić bombę.",
            ]),
            ("34 poziomy w dół", [
                "Na każdym piętrze karta dostępu, bez niej winda nie ruszy. Radar i strzałka wskażą drogę.",
                "Biura, laboratoria, hale maszyn, komory izolacji i Rdzeń - każdy sektor ma swoich wrogów.",
                "Po każdym piętrze wybierasz w windzie jedno z trzech ulepszeń, np. tarczę, rykoszet, magnes albo szybsze strzelanie.",
            ]),
            ("Strażnicy szybu", [
                "Mech-Strażnik, Królowa Roju, Prototyp X i sam Rdzeń.",
                "Po każdym bossie punkt kontrolny i więcej zdrowia.",
                "Gra zapisuje misję na początku każdego piętra. Po zamknięciu wracasz na to samo piętro, z punktami i ulepszeniami.",
            ]),
            ("Historia z lektorem", [
                "Wstęp i zasady czytane przez lektora, radio z Bazy w każdej windzie.",
                "Pikselowa grafika i muzyka jak z automatu.",
            ]),
        ],
        "uwaga": "Bez reklam, bez zakupów w aplikacji, bez internetu. PEGI 7.",
    },
    {
        "slug": "trasa", "pakiet": "pl.leokodum.trasa", "nazwa": "Trasa", "tag": "Dla kierowców", "ikona": "ikona-trasa.png?v=1",
        "status": "test",
        "krotko": "Radio internetowe i podcasty w samochodzie - grają przy zgaszonym ekranie telefonu.",
        "wstep": "Radio internetowe i podcasty do auta. Trasa gra przy zgaszonym ekranie, pokazuje tytuł utworu na radiu samochodowym i słucha przycisków na kierownicy.",
        "sekcje": [
            ("Tysiące stacji", [
                "Popularne polskie stacje, gatunki i wyszukiwarka; można też dodać własny adres strumienia.",
                "Ulubione pod ręką - „następny” i „poprzedni” na kierownicy przełączają między nimi.",
            ]),
            ("W każdym aucie", [
                "Radio z Bluetooth: tytuł, wykonawca i stacja na ekranie radia, przyciski na kierownicy.",
                "Android Auto: ulubione, popularne, gatunki, podcasty i wyszukiwanie głosowe.",
                "Starsze radio z AUX: tryb auta z dużymi przyciskami na telefonie.",
            ]),
            ("Podcasty", [
                "Wyszukiwanie i subskrypcje, Trasa pamięta, w którym miejscu przerwano słuchanie.",
            ]),
            ("Bez niespodzianek", [
                "Gra przy zgaszonym ekranie i sama łączy się ponownie po utracie zasięgu.",
                "Po połączeniu z wybranym autem może sama wznowić ostatnią stację.",
            ]),
        ],
        "uwaga": "Bez reklam, bez kont i logowania. Stacje pochodzą z publicznego katalogu radio-browser.info.",
    },
    {
        "slug": "odplyw", "pakiet": "pl.leokodum.odplyw", "nazwa": "Odpływ", "tag": "Gra strategiczna", "ikona": "ikona-odplyw.png?v=1",
        "status": "test",
        "krotko": "Nurkowanie w zatopionym mieście i osada na tratwach. Strategia bez przemocy.",
        "zrzuty": zrzuty("odplyw/sklep", [
            ("1-wstep.png", "Wstęp: osada na tratwach i zatopione miasto"), ("2-wyprawa.png", "Wyprawa do zatopionego supermarketu"),
            ("3-siega.png", "Zbieranie do siatki, zapas powietrza"), ("4-glebiej.png", "Schodzenie głębiej"),
            ("6-raport.png", "Raport po turze"),
        ]),
        "wstep": "Świat zalała woda. Z miasta zostały dachy, a pod falami wciąż leżą sklepy, magazyny i apteki. Prowadzisz Przystań, osadę na tratwach, i wysyłasz nurków po wszystko, czego ludzie potrzebują do życia.",
        "sekcje": [
            ("Wyprawy pod wodę", [
                "Nurek schodzi pomieszczenie po pomieszczeniu. Stuknij przedmiot, a podpłynie i włoży go do siatki.",
                "Powietrze się kończy, a siatka ma ograniczone miejsce. Im głębiej, tym cenniejsze łupy, ale powrót też kosztuje.",
                "Rekiny nie atakują, ale trzeba je ostrożnie omijać.",
            ]),
            ("Pływy i pory roku", [
                "Przy niskiej wodzie otwierają się najgłębsze, najbogatsze ruiny. Prognoza pływów podpowiada, kiedy płynąć.",
                "Jesienią osada potrzebuje paliwa do ogrzewania, a w sztormy głębia jest zamknięta.",
            ]),
            ("Rywal i trudne decyzje", [
                "Szara Mewa, ekipa Kapitana Rdzy, licytuje wraki i podkupuje nurków. Możesz ją wyprzedzić, przechytrzyć albo jej pomóc.",
                "Każdy wybór zmienia zaufanie mieszkańców osady.",
            ]),
            ("Kampania", [
                "Dwie plansze uczą gry, potem czeka 18 tur do Wielkiego Sztormu i Falochron do zbudowania na czas.",
                "Trzy poziomy trudności, osiągnięcia i rangi. Polski lektor i muzyka.",
            ]),
        ],
        "uwaga": "Bez reklam, bez zakupów w aplikacji, bez internetu. Gra nie zbiera żadnych danych.",
    },
    {
        "slug": "ostoja", "pakiet": "pl.leokodum.ostoja", "nazwa": "Ostoja", "tag": "Gra strategiczna", "ikona": "ikona-ostoja.png?v=1",
        "status": "test",
        "krotko": "Osada nad jeziorem po kataklizmie. Zdobywasz teren i bronisz się nocą: spryt zamiast przemocy.",
        "zrzuty": zrzuty("ostoja/sklep", [
            ("1-start.png", "Ekran startowy"), ("2-mapa.png", "Ostoja: ludzie przy pracy, spiżarnia i nowe pola"),
            ("3-wyprawa.png", "Kogo wysłać: czas wyprawy i łup"), ("4-oboz.png", "Obóz: kucharka i budowlaniec"),
            ("5-dolina.png", "Wielka dolina i inne grupy"),
        ]),
        "wstep": "Po kataklizmie garstka ludzi zakłada osadę nad jeziorem. Wysyłasz ich na ryby, polowanie i po jagody, zajmujesz nowe pola i bronisz się nocą przed sąsiadami. Czas płynie także wtedy, gdy gra jest zamknięta.",
        "sekcje": [
            ("Każdy ma swój fach", [
                "Ola łowi ryby dwa razy szybciej, Jan tropi zwierzynę i nie chybia, Staszek i Kasia zbierają jagody i grzyby.",
                "Przy każdej osobie widać, ile potrwa wyprawa i co przyniesie.",
            ]),
            ("Czas płynie", [
                "Doba trwa 10 minut. Zlecasz pracę i wracasz, kiedy chcesz: ludzie sami ruszają na kolejne wyprawy.",
                "Powiadomienia dają znać, gdy ktoś wróci albo gdy złodziej zakrada się do obozu.",
            ]),
            ("Bez przemocy", [
                "Rywalizacja to spryt: nocny wypad po worek jedzenia, warty, dzwonki i pościg za złodziejem.",
                "Nikt nie ginie. Złapany trafia do niewoli i wraca po wykupie albo sam ucieka.",
            ]),
            ("Obóz i rozwój", [
                "Kucharka gotuje i wędzi, budowlaniec stawia wędzarnię, większe kosze i dzwonki.",
                "Na kolejnych planszach zagroda, oswajanie kóz i koni, a dalej łódź i morze.",
            ]),
        ],
        "uwaga": "Bez reklam, bez zakupów w aplikacji, bez internetu. Grafika: papierowa wycinanka LeoKodum.",
    },
    {
        "slug": "blisko", "pakiet": "pl.leokodum.blisko", "nazwa": "Blisko", "tag": "Dla rodziców", "ikona": "ikona-blisko.png?v=1",
        "status": "wewnetrzny", "bez_testuj": True,
        "krotko": "Rodzic widzi, gdzie są dzieci - jawnie, za zgodą i z szyfrowaniem od telefonu do telefonu.",
        "wstep": "Blisko to aplikacja rodzicielska do udostępniania lokalizacji w rodzinie. Rodzic widzi na mapie swoje dzieci, a dziecko wie, że jego lokalizację widzą rodzice - telefon pokazuje to stałym powiadomieniem.",
        "sekcje": [
            ("Dla rodzica", [
                "Mapa z pozycją, baterią i czasem ostatniego raportu każdego dziecka.",
                "„Pokaż teraz” - prośba o świeżą pozycję.",
                "Historia pobytów z wybranego dnia: trasa i miejsca, w których telefon był dłużej.",
                "Powiadomienia, gdy telefon dziecka wyłączy lokalizację, zostanie wyłączony albo długo milczy.",
            ]),
            ("Jawnie i za zgodą", [
                "Każda osoba dołącza sama, skanując kod QR rodzica na swoim telefonie.",
                "Telefon udostępniający lokalizację zawsze pokazuje powiadomienie; aplikacja się nie ukrywa.",
                "Dziecko widzi tylko siebie, rodzic widzi całą rodzinę.",
            ]),
            ("Prywatność", [
                "Pozycje są szyfrowane na telefonie kluczem rodziny; serwer przechowuje tylko szyfrogramy.",
                "Historia jest kasowana z serwera po 30 dniach.",
            ]),
        ],
        "uwaga": "Bez reklam, bez kont i haseł. Aplikacja służy do nadzoru rodzicielskiego, nie do śledzenia dorosłych bez ich wiedzy.",
    },
]
