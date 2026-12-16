# Dane i modele językowe

Katalog zawiera wszystkie korpusy, leksykony i modele językowe potrzebne do przygotowanych ćwiczeń. Notatniki korzystają z plików lokalnego klonu lub pobierają ich kopie z tego repozytorium do pamięci podręcznej `.textmining-data`. Każde pobranie jest sprawdzane przez SHA-256. Biblioteki Pythona są instalowane przez pip.

| Katalog | Zawartość | Blok |
|---|---|---|
| [julian_sienkiewicz](julian_sienkiewicz) | Inwokacja, pełna tabela Warriner i współautorów, wpisy BBC | 01, 05, 06 |
| [lab01](lab01) | Paczka tekstów, stopwords i korpusów NLTK, wcześniej osadzona w notatniku | 01 |
| [lab02](lab02) | Cztery utwory z Wolnych Lektur, korpus News100 i oryginalny wheel tmtoolkit używany do przygotowania poprawki | 02 |
| [lab03](lab03) | 25 wydań książek i 11 par EN–FR z Projektu Gutenberg | 03, 04 |
| [lab04](lab04) | Mowy inauguracyjne, dwa wydania książek i angielskie stopwords | 04 |
| [lab05](lab05) | Książki, mowy i leksykony sentymentu z wcześniejszej paczki Drive | 05 |
| [lab09](lab09) | Metadane wątków Reddita, przystanki ZTM, wycinek archiwalnych pozycji tramwajów i ortofotomapa Warszawy z [Geoportalu](https://www.geoportal.gov.pl/pl/dane/ortofotomapa-orto/) | 09 |
| [lab10](lab10) | Oryginalny plik z 2000 wiadomościami i etykietami klasy, skompresowany gzipem | 10 |
| [embeddings](embeddings) | Oryginalne pliki `train.txt` i `song_hash.txt` zbioru YES | EMB |
| [topic_modelling](topic_modelling) | Fragmenty wiadomości, lematy, wyniki BERTopic, rzut UMAP i kod eksploratorów z pilota prowadzącego | TM |
| [nltk](nltk) | WordNet, punkt_tab, angielski tagger i mapowanie części mowy | 05, 06 |
| [models/spacy](models/spacy) | Modele EN/PL w wersjach używanych przez laboratorium 2 | 02 |

[manifest.json](manifest.json) zapisuje adresy pochodzenia, rozmiary, sumy SHA-256 i powiązania zasobów z laboratoriami. Paczki zachowują wcześniejsze dane analityczne. W paczce modelowania tematów zaktualizowano opis publikacji na polecenie prowadzącego. Adresy i metadane źródeł artykułów są w tej paczce.

Kod mapy pyLDAvis w paczce modelowania tematów używa symetrycznego solvera `eigh` dla klasycznego MDS. Usuwa to błąd zapisu zespolonych współrzędnych przy nowszym NumPy; model LDA i jego wyniki pozostają takie same.

## Materiały Juliana Sienkiewicza

W `julian_sienkiewicz/` zachowano niezmienione pliki z serwera kursu „Eksploracja Tekstu i Analiza Danych On-line”. Ich autorzy i źródła są opisani w [SOURCES.md](../SOURCES.md). [Materiały kursowe](https://server902672.nazwa.pl/jsienkiewicz/TEXT/)

## Książki do własnych prób

W laboratoriach 3 i 4 można wybrać identyfikatory spośród 25 wydań w tabeli `METADANE`. Funkcja `wczytaj_ksiazke` odczytuje wersje dołączone do repozytorium. Nowe wydania można dołączyć do paczek i manifestu przy rozwijaniu materiałów.

## Autorzy i warunki zasobów

Zasoby zachowują swoich autorów, oznaczenia i warunki udostępniania. Informacje licencyjne i README źródłowych korpusów są zachowane w paczkach i modelach. Dane NRC pochodzą z NRCLex 3.0.0, oceny słów angielskich z pracy Warriner, Kupermana i Brysbaerta, modele z projektu spaCy, a dane WordNet i taggerów z repozytorium NLTK. [Źródła i cytowania](../SOURCES.md)
