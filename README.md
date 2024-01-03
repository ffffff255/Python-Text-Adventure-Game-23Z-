# Opis projektu  
**Autor:** *Filip Fijałkowski*  
Projektem jest tekstowa gra przygodowa, ze światem konfigurowalnym z pliku JSON oraz możliwością zapisu i wczytania stanu gry. Program oferuje szeroki zakres możliwości dostosowywania zawartości gry. 

---
# Struktura projektu  
  - folder *classes* z modułami definiującymi klasy obiektów stworzone na potrzeby gry:  
    - moduł *character_classes* definiuje obiekty reprezentujące postać gracza i wrogie postacie w świecie gry (Player, Enemy)  
    - moduł *dungeon_content_classes* definiuje obiekty "budujące" świat gry (Container, Interaction, Connection, Room, ExitRoom)  
    - moduł *errors* definiuje błędy, do których może dojść poprzez nieodpowiedni input gracza  
    - moduł *fundamental_classes* definiuje nadklasy dziedziczone przez niektóre obiekty (NamedObject, MayHaveLimitedUses, MayRequireItems)  
    - moduł *item_classes* definiuje obiekty, które postać gracza może trzymać w ekwipunku i używać (Item, Weapon, Armour, HealingItem)  
  - folder *config_files* z plikami konfigurującymi grę:  
    - moduł *cfg* zawiera funkcje odczytujące pliki konfiguracyjne oraz globalne zmienne, które są modyfikowane w trakcie gry przez pozostałe moduły  
    - moduł *decoder* definiuje dekoder plików JSON używany, by wczytywać dane z plików konfiguracyjnych (GameStateDecoder)  
    - plik *game_config.json* zawiera dane konfigurujące świat gry - tu właśnie zapisujemy konfigurację własnej gry  
    - plik *save_file.json* powstaje w momencie zapisania stanu gry i pozwala na jego wczytanie  
    - plik *title_screen.txt* zawiera tekst wyświetlany w momencie włączenia gry (usunięcie go sprawia, że gra nie wyświetla ekranu tytułowego)  
  - folder *functions* z modułami definiującymi funkcje wykonujące komendy gracza:  
    - moduł *combat_functions* zawiera funkcje wykorzystywane, by przeprowadzić walkę pomiędzy graczem a wrogimi postaciami  
    - moduł *command_getters* zawiera funkcje wywoływane, by zebrać komendę gracza i sprawdzić, czy jest ona przewidziana przez grę, funkcje wyświetlające zestaw możliwych komend gracza oraz słowniki zawierające te zestawy *(komenda: help)*  
    - moduł *description_functions* zawiera funkcje wyświetlające teksty opisujące elementy świata gry *(komendy: look around, inspect, inventory, stats)*  
    - moduł *item_req_functions* zawiera funkcje wywoływane przy obsługiwaniu interakcji gracza z obiektami typu MayRequireItems  
    - pozostałe moduły zawierają funkcje obsługujące komendy w nazwie modułu  
  - folder *tests* z testami jednostkowymi programu  
  - "narzędzia deweloperskie" ułatwiające konfigurację i debugowanie gry:  
    - plik *configure_game.py*, w którym można w wygodny sposób opisać konfigurację świata gry poprzez stworzenie odpowiednich zmiennych - uruchomienie go tworzy *game_config.json* z podanymi danymi  
    - plik *json_file_indenter.py* tworzy wcięcia w plikach JSON gry, by uczynić je czytelnymi  
  - plik *game.py*, którego uruchomienie włącza grę  

---
# Opisy klas obiektów  
  - **NamedObject** - obiekt, który posiada nazwę.  
  - **MayHaveLimitedUses** - obiekt, który może mieć ograniczoną liczbę użyć.  
  Podanie liczby użyć jako None sprawia, że nie ma tego ograniczenia. Można również podać własny komunikat wyczerpania liczby użyć obiektu.  
  - **MayRequireItems** - obiekt, który może wymagać posiadania przez gracza pewnych przedmiotów do wejścia z nim w interakcję.  
  Można podać własny komunikat niespełnienia wymagań. W trakcie gry obiekt może zostać "odblokowany", tj. lista wymaganych przedmiotów może zostać opróżniona.  
  - **Player** - postać gracza, obiekt zapisuje jego statystyki (HP, ATK, DEF), ekwipunek i wyposażenie (broń, zbroja).  
  HP określa ile obrażeń może otrzymać gracz, zanim umrze.  
  Można je odzyskać przedmiotami leczącymi.  
  ATK określa ile obrażeń zadaje atak gracza.  
  Ujemne obrażenia *nie* leczą, są traktowane jako 0 obrażeń.
  Wartość None natychmiastowo zabija wroga, niezależnie od jego zdrowia czy obrony.  
  DEF redukuje otrzymywane obrażenia o swoją wartość.  
  Wartość None sprawia, że gracz jest niewrażliwy na obrażenia, niezależnie od ATK wroga.  
  - **Enemy(*NamedObject*)** - wroga postać, obiekt zapisuje jego nazwę i statystyki.  
  Również może mieć None ATK/DEF, lecz w przypadku konfliktu dwóch wartości None posiada mniejszy priorytet niż statystyka gracza (None gracza > None wroga).  
  - **Container(*NamedObject, MayRequireItems*)** - obiekt zawierający w sobie przedmioty, który gracz może przeszukać, by dodać jego zawartość do swojego ekwipunku.  
  Można podać własny komunikat przeszukania obiektu.  
  Przykładem takiego obiektu może być skrzynia, jakiś określony fragment pomieszczenia, bądź też zwłoki pokonanego wroga.  
  - **Interaction(*MayRequireItems, MayHaveLimitedUses*)** - obiekt, z którym gracz może wejść w interakcję, by dostać "nagrodę" (przedmioty).  
  Różnica między tą klasą, a klasą Container polega na tym, że Interaction może opisywać obiekty, z którymi wchodzi się w dowolny (wyjaśniony graczowi poprzez *interact_msg*) sort interakcji (po wprowadzeniu komendy z ogólnikową nazwą "interact"), a nie koniecznie przeszukiwanie (komenda "search"). Dodatkowo, Container można przeszukać raz, zaś z Interaction można skorzystać n razy, bądź też nieskończoną ilość razy, i za każdym razem wymagane są potrzebne przedmioty (interakcja nie może zostać odblokowana).  
  Przykładowym Interaction może być dźwignia, oderwanie nogi od stołu, czy nawet handel z nie-wrogą postacią.  
  - **Connection(*MayRequireItems*)** - obiekt służący jako połączenie między dwoma pomieszczeniami.  
  Zapisuje nazwę pomieszczenia, do którego prowadzi oraz, jeśli wymaga przedmiotów, może zawierać komunikat opisujący odblokowanie drogi.  
  W przypadku, gdy pewne pomieszczenie ma kilka połączeń, które do niego prowadzą, pozwala to na wyświetlenie różnych komunikatów zależnie od  
  użytego przez gracza połączenia.  
  Warto zaznaczyć, że połączenie jest jednokierunkowe. Można to wykorzystać, tworząc opisy takie jak "drzwi się za Tobą zatrzaskują na amen", itp.  
  Aby zapewnić graczowi możliwość powrotu po przejściu z pokoju A do B, należy w pokoju B stworzyć połączenie do A.  
  Przykładowym Connection mogą być drzwi do nast. pomieszczenia bądź też szeroko pojęte pójście w danym kierunku.  
  - **Room(*NamedObject*)** - obiekt opisujący daną lokalizację w świecie gry.  
  Należy zapewnić adekwatne opisy pierwszego wejścia, rozejrzenia się i powrotu do lokalizacji, a także połączenia z innymi pomieszczeniami. Może zawierać pojemniki, interakcje, luźno leżące przedmioty (tj. niebędące zawartością innych obiektów) i przeciwników.  
  Można podać własny opis rozpoczęcia walki.  
  Obiekt zapisuje, czy gracz już w nim wcześniej był.  
  Przykładowym Room może być jakiś pokój lochu, bądź dany skrawek nieco bardziej otwartej przestrzeni.  
  - **ExitRoom(*NamedObject*)** - obiekt opisujący lokalizację stanowiącą zakończenie rozgrywki.  
  Należy w nim podać adekwatny opis zakończenia gry.  
  W grze może istnieć wiele takich obiektów, w takim przypadku gra może mieć wiele zakończeń.  
  Rzecz jasna gra może się również zakończyć w momencie śmierci postaci gracza podczas walki, lecz wtedy jedyny komunikat to "You died!".  
  - **Item(*NamedObject, MayHaveLimitedUses*)** - obiekt, który może zostać dołączony do ekwipunku gracza.  
  Można podać opis przedmiotu wyświetlany przy komendach "pick up" i "inspect" oraz opis położenia przedmiotu w pomieszczeniu wyświetlany przy "look around" (jeśli znajduje się luźno w danym pomieszczeniu), a także własny komunikat skorzystania z przedmiotu.  
  Item może mieć ograniczoną ilość użyć - traci je w momencie akcji, do której jest wymagany.  
  Gra pozwala na modyfikację nazwy ilości użyć - można je opisać jako amunicję, ładunki (można ustalić, czy wyraz jest policzalny, czy niepoliczalny), czy nawet podać samą liczbę bez elaboracji, lub ogólnie ukryć przed graczem informację o ilości użyć ustawiając wartość None. W podobny sposób ukryć można komunikaty o użyciu czy wyczerpaniu przedmiotu.  
  Item nie musi być fizycznym przedmiotem widocznym dla gracza - danie przedmiotowi nazwy zaczynającej się od '_' ukrywa go w ekwipunku postaci. Jest to przydatne, gdy chcemy skrycie zapisać to, że gracz wykonał daną akcję (np. nagrodą interakcji z dźwignią może być przedmiot "_lever pulled").  
  Przykładowym Itemem może być klucz, bądź karteczka z informacją, którą gracz może przeczytać przy podniesieniu/inspekcji.  
  - **Weapon(*Item*)** - przedmiot, który może zostać użyty jako broń.  
  Należy podać wartość ataku broni, która jest używana zamiast domyślnej wartości ataku gracza, gdy ten trzyma broń.  
  Broń może mieć ograniczoną wytrzymałość (ilość użyć), którą traci w momencie atakowania wroga (bądź użycia jej do innej akcji). Rzecz jasna tak jak w przypadku Itemu można tę wartość opisać własnymi słowami.  
  Przykładową bronią jest cokolwiek, co może wyrządzić krzywdę, ale bronią może być też coś z mniejszym ATK od gracza, np. zabawkowy miecz.  
  - **Armour(*Item*)** - przedmiot, który może zostać użyty do obrony.  
  Należy podać wartość obrony, która jest używana zamiast domyślnej wartości obrony gracza, gdy ten nosi zbroję.  
  Zbroja może mieć ograniczoną wytrzymałość, którą traci w momencie otrzymania obrażeń przez gracza.  
  Przykładową zbroją jest cokolwiek, co może służyć do obrony, ale zbroją może być też coś z mniejszym DEF od gracza, np. przebity pancerz powodujący więcej szkody niż pożytku.  
  - **HealingItem(*Item*)** - przedmiot, który może zostać użyty do odzyskania zdrowia.  
  Należy podać wartość leczenia. Domyślnie przedmiot ma 1 użycie, by uniknąć niezamierzonego nielimitowanego leczenia (można to zmienić).  
  Wartość None leczenia sprawia, że przedmiot leczy gracza do pełni zdrowia niezależnie od jego stanu.  
  Przykładowym przedmiotem leczniczym jest cokolwiek, co może wpłynąć na korzyść organizmu postaci gracza, ale można też np. dać zatrutemu jabłkowi ujemne leczenie (gra wtedy pokazuje komunikat utraty zdrowia zamiast odzyskania minusowej wartości zdrowia).  
  - **GameStateDecoder(*JSONDecoder*)** - dekoder plików JSON, który wczytuje plik jako obiekt stanu gry (słownik).  

---
# Opis formatu konfiguracji gry  
Stan gry zapisywany jest jako słownik z czterema kluczami:  
  - "player": (Player) wartość określa stan postaci gracza do wczytania w momencie rozpoczęcia gry  
  - "start room name": (str) wartość określa nazwę pomieszczenia, w którym ma się rozpocząć gra  
  - "combat round": (int) wartość określa rundę walki, od której ma się zacząć gra (w przypadku braku walki wartość None)  
  - "rooms": (dict[str, Room]) wartość to słownik pomieszczeń stanowiących świat gry:  
    - w tym słowniku jako klucze podajemy nazwy pomieszczeń, zaś jako wartości odpowiednie obiekty Room  

Grę można w wygodny i intuicyjny sposób skonfigurować, tworząc odpowiednie zmienne w pliku *configure_game.py*.   
Standardowo plik ten zawiera zmienne do konfiguracji przykładowej gry demonstrującej możliwości programu (zapisanej w *game_config.json*).  
Przykładowy tytuł gry to *Escape the Dungeon*, lecz to również można zmienić modyfikując *title_screen.txt*.  

---
# Instrukcja gracza  
Żeby włączyć grę, należy uruchomić plik *game.py*.  
Włączenie gry wyświetla tzw. ekran tytułowy (jeśli istnieje).  
Jeśli gra uruchamiana jest po raz pierwszy, tj. nie istnieje plik zapisu gry, to program od razu przechodzi do opisu początku gry.  
Jeśli w *config_files* istnieje plik zapisu gry (*save_file.json*), gra pyta gracza, czy ma go wczytać.  
Jeśli podczas wczytywania zapisu wystąpi błąd, plik zapisu jest usuwany i rozpoczynana jest nowa gra.  

Gra przewiduje poniższy zestaw komend (poza walką):  
  - *look around* - wyświetlenie opisu aktualnego pomieszczenia  
  - *pick up* - podniesienie wybranego przedmiotu (umieszczonego luźno w pomieszczeniu)  
  - *inspect* - wyświetlenie opisu wybranego przedmiotu (w ekwipunku)  
  - *search* - przeszukanie wybranego pojemnika  
  - *interact* - interakcja z wybranym obiektem  
  - *inventory* - wyświetlenie ekwipunku gracza  
  - *equip* - wyekwipowanie wybranego przedmiotu  
  - *unequip* - zdjęcie wybranego przedmiotu  
  - *move* - przejście do innego pomieszczenia  
  - *stats* - wyświetlenie statystyk gracza (w tym wyposażenia)  
  - *use* - użycie wybranego przedmiotu (leczniczego)  
  - *help* - wyświetlenie listy możliwych komend  
  - *save* - zapisanie stanu gry  
  - *exit* - wyjście z gry  

W walce dostępne są poniższe komendy (*attack* i *use* kończą turę gracza):  
  - *enemies* - wyświetlenie listy wrogów  
  - *attack* - zaatakowanie wybranego wroga  
  - *inventory, stats, use, equip, unequip, help, save, exit*  

Celem gry jest dotarcie do lokacji określonej przez twórcę gry jako zakończenie rozgrywki.  
W przykładowym *Escape the Dungeon* celem jest tytułowe wydostanie się z lochu.  

---
# Część refleksyjna  
Struktura gry została zaprojektowana w taki sposób, by być możliwie jak najbardziej elastyczną.  
Grę można skonfigurować z opisami explicite zaznaczającymi nazwy obiektów z którymi można wejść w interakcję (moje przykładowe *EscTG* realizuje to nawiasami kwadratowymi), zawrzeć w niej pewne "ukryte" informacje/przedmioty/lokacje, by zaskoczyć ciekawskiego gracza, bądź też w całości polegać na tym, że przekaz jest wystarczająco jednoznaczny dla odbiorcy i nie będzie powodował frustracji wynikającej z podawania niedokładnej nazwy obiektu w komendzie.  

Myślę, że gra dalej ma potencjał rozszerzenia o większą ilość funkcjonalności, lecz w niektórych przypadkach mogłoby to wymagać pewnej restrukturyzacji projektu (których przeprowadziłem już tyle, że przestałem je liczyć).  
Przykładowe możliwe rozszerzenia funkcjonalności:  
  - "stackowanie" przedmiotów w ekwipunku gracza (lista potrafi zrobić się długa, choć można próbować temu zapobiec wprowadzając ograniczone użycia przedmiotów)  
  - pokazywanie "kosztu" interakcji z obiektem typu MayRequireItems + potwierdzanie chęci wykonania akcji przez gracza z tą świadomością  
  - system "waluty" (np. złota) i "kupowania" przedmiotów (najpewniej wymagałby wprowadzenia albo stackowania wszystkich przedmiotów, albo stworzenia oddzielnej klasy na przechowywanie waluty)
  - zmodyfikowanie funkcji wyświetlających opisy tak, by zawsze miały odpowiednie odstępy (choć sądzę, że własne wstawianie odstępów jest wystarczająco intuicyjne)

Podejrzewam, że dobre ustalenie struktury projektu na samym początku i zdyscyplinowane zastosowanie się do założeń *test-driven development* mogło było ułatwić i przyspieszyć pracę nad nim (przynajmniej redukując ilość reworków danych klas/funkcji oraz scrollowania, by znaleźć szukaną funkcję), stąd projekt z pewnością nauczył mnie wartości dobrej organizacji pracy i *test-driven developmentu*.  
Oprócz tego nauczyłem się, żeby w obliczu nadciągającego deadline'u trzymać się tego, co jest ode mnie wymagane, a nie dokładać coraz bardziej skomplikowane, niekoniecznie oczekiwane funkcjonalności - często drobna zmiana wpływała efektem motyla na cały projekt, co wręcz wykładniczo zwiększało ilość potrzebnej pracy.
