# Opis projektu

**Autor:**  *Filip Fijałkowski*

Projektem jest **tekstowa gra przygodowa**, ze światem konfigurowalnym z pliku JSON oraz możliwością zapisu i wczytania stanu gry. Gra oferuje szeroki zakres możliwości dostosowywania swojej zawartości.

---
# Instalacja gry

```
git clone https://gitlab-stud.elka.pw.edu.pl/ffijalko/text-adventure-game.git
cd text-adventure-game
```
Alternatywnie, można pobrać repozytorium gry z GitLab i otworzyć rozpakowany folder.

Do poprawnego działania gry konieczne są:
- folder ***classes*** z całą swoją zawartością;
- folder ***config_files*** z plikami ***cfg.py***, ***decoder.py*** oraz ***game_config.json***;
	- Aby zagrać w wersję gry inną od przykładowej, należy zastąpić obecne w nim pliki *game_config.json* (i opcjonalnie *title_screen.txt*) własnymi.
- folder ***functions*** z całą swoją zawartością;
- plik ***game.py***.

---
# Instrukcja gracza

Żeby włączyć grę, należy uruchomić plik ***game.py***.
(wykonując to z terminala warto upewnić się, że jest się w pobranym folderze ***text-adventure-game***)
Windows: `py game.py` lub `python game.py`
Linux: `python3 game.py`

Włączenie gry wyświetla tzw. ekran tytułowy (jeśli w *config_files* istnieje plik *title_screen.txt*).
Jeśli gra uruchamiana jest po raz pierwszy, tj. nie istnieje plik zapisu gry, to program od razu przechodzi do opisu początku gry.
Jeśli w *config_files* istnieje plik zapisu gry (*save_file.json*), gra pyta gracza, czy ma go wczytać.
Jeśli podczas wczytywania zapisu wystąpi błąd, plik zapisu jest usuwany i rozpoczynana jest nowa gra.

Gra przewiduje poniższy zestaw komend (poza walką):
-  ***look around*** - wyświetlenie opisu aktualnego pomieszczenia
-  ***pick up*** - podniesienie wybranego przedmiotu (umieszczonego luźno w pomieszczeniu)
-  ***inspect*** - wyświetlenie opisu wybranego przedmiotu (z ekwipunku)
-  ***search*** - przeszukanie wybranego pojemnika
-  ***interact*** - szeroko pojęta interakcja z wybranym obiektem w pomieszczeniu (inna niż przeszukanie go)
-  ***inventory*** - wyświetlenie ekwipunku gracza
-  ***equip*** - wyekwipowanie wybranej broni/zbroi
-  ***unequip*** - zdjęcie wybranej broni/zbroi
-  ***move*** - przejście do innego pomieszczenia
-  ***stats*** - wyświetlenie statystyk gracza (w tym wyposażenia)
-  ***use*** - użycie wybranego przedmiotu leczniczego
-  ***help*** - wyświetlenie listy możliwych komend
-  ***save*** - zapisanie stanu gry
-  ***exit*** - wyjście z gry

W walce dostępne są poniższe komendy (*attack* i *use* kończą turę gracza):
-  ***enemies*** - wyświetlenie listy wrogów
-  ***attack*** - zaatakowanie wybranego wroga
-  ***inventory, stats, use, equip, unequip, help, save, exit***

Komendy wykonuje się wprowadzając najpierw samą nazwę wybranej komendy, i dopiero po ewentualnym dopytaniu się gry nazwę obiektu, z którym chce się wejść w interakcję.

Celem gry jest dotarcie do lokacji określonej przez twórcę gry jako zakończenie rozgrywki (możliwe jest stworzenie wielu różnych zakończeń).
W przykładowym ***Escape the Dungeon*** celem jest tytułowe wydostanie się z lochu.

---
# Obiekty w świecie gry

Gracz w trakcie rozgrywki może napotkać następujące rodzaje obiektów:
- **Wrogów**, z którymi może walczyć;
- **Pojemniki**, które może przeszukać, by zdobyć przedmioty;
- **Interakcje**, które może wykonać, by otrzymać nagrodę;
- **Połączenia**, dzięki którym może się przemieszczać między lokacjami;
- **Przedmioty**, które może podnieść:
	- **Bronie**, które może wyekwipować, by silniej atakować;
	- **Zbroje**, które może wyekwipować, by uzyskać ochronę;
	- **Przedmioty lecznicze**, których może użyć, by odzyskać zdrowie.

Niektóre obiekty wymagają od gracza posiadania pewnych przedmiotów lub wykonania pewnych akcji, by mógł z nich skorzystać (np. drzwi/skrzynie zamknięte na klucz, wrota otwierane dźwignią)
