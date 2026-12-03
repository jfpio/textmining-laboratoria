# Źródła materiałów

## Materiały Juliana Sienkiewicza

Głównym źródłem programu laboratoriów są materiały **Juliana Sienkiewicza** do kursu **„Eksploracja Tekstu i Analiza Danych On-line”**. Obejmują wprowadzenia do narzędzi, przykłady i zadania, do których odwołują się nasze notatniki. [Strona kursu](https://server902672.nazwa.pl/jsienkiewicz/TEXT/) · [Strona autora](https://jsienkiewicz.pl/) · [Zadania](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/zad.html)

| Nasz blok | Odpowiednie materiały źródłowe |
|---|---|
| 01 · podstawy przetwarzania tekstu | [Laboratorium 1](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_01.html) |
| 02 · TF-IDF, spaCy i tmtoolkit | [Laboratorium 2](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_02.html) |
| 03 · prawa Zipfa i Heapa | [Laboratorium 3](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_03.html) |
| 04 · n-gramy i sieci słów | [Laboratorium 4](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_04.html) |
| 05 · sentyment słownikowy i POS | [Laboratorium 5](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_05.html) |
| 06 · WordNet i uczenie pod nadzorem | [Laboratorium 6](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_06.html) |
| TM · modelowanie tematów | [Laboratorium 7](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_07.html) i [BERTopic z laboratorium 8](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_08.html) |
| EMB · embeddingi utworów | Temat Word2Vec z [laboratorium 8](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_08.html), przykład muzyczny z książki opisanej poniżej |
| 09 · analiza danych online | [Laboratorium 9](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_09.html) |
| 10 · fake news | [Laboratorium 10](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_10.html) |

Za przygotowanie adaptacji do tych zajęć odpowiada **Jan Piotrowski**. Zmieniono przebieg ćwiczeń, dodano pytania interpretacyjne, przygotowano warianty ćwiczebne i wzorcowe oraz dostosowano kod do używanych środowisk. Źródła i szczegóły zmian są również opisane w końcowych sekcjach notatników.

## Hands-On Large Language Models

Ćwiczenie Word2Vec na playlistach nawiązuje do przykładu rekomendacji utworów z rozdziału 2 książki **Hands-On Large Language Models** autorstwa **Jaya Alammara i Maartena Grootendorsta**. Korzysta z tego samego zbioru YES i adresów danych wskazanych przez autorów. Repozytorium źródłowe jest udostępnione na licencji Apache 2.0, której kopię zachowano w `third_party/HandsOnLLMs-LICENSE`. [Notebook autorów](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models/blob/main/chapter02/Chapter%202%20-%20Tokens%20and%20Token%20Embeddings.ipynb) · [Licencja](third_party/HandsOnLLMs-LICENSE)

## Teksty, korpusy i leksykony

- **Project Gutenberg** — wydania książek analizowanych w laboratoriach. Ich identyfikatory, adresy i informacje o wydaniu znajdują się w notatnikach oraz danych. [Projekt Gutenberg](https://www.gutenberg.org/)
- **Wolne Lektury** — utwory Mickiewicza i Słowackiego wykorzystane w przykładzie TF-IDF. [Wolne Lektury](https://wolnelektury.pl/)
- **NLTK** — korpus mów inauguracyjnych, listy słów funkcyjnych, tokenizatory, WordNet i słownik Hu–Liu. [Korpusy NLTK](https://www.nltk.org/howto/corpus.html) · [WordNet](https://www.nltk.org/howto/wordnet.html)
- **NRC / Saif M. Mohammad i Peter D. Turney** — leksykon skojarzeń emocjonalnych używany w laboratorium 5, w wersji dołączonej do NRCLex 3.0.0. [NRC Emotion Lexicon i warunki użycia](https://www.saifmohammad.com/WebPages/NRC-Emotion-Lexicon.htm)
- **Amy Beth Warriner, Victor Kuperman i Marc Brysbaert** — oceny walencji i pobudzenia słów angielskich. [Publikacja z 2013 r.](https://doi.org/10.3758/s13428-012-0314-x)
- **Forum BBC** — zbiór `data_bbc.csv` udostępniony w materiałach Juliana Sienkiewicza. Opis źródłowy podaje automatyczne pochodzenie etykiet. [Laboratorium opisujące dane](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_06.html)
- **Reddit, ZTM i Otwarte Dane Warszawy** — metadane 30 wątków i 10 pozycji pojazdów przepisane z tabel źródłowych oraz kopia pliku przystanków. [Tabele źródłowe](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_09.html) · [Plik przystanków](https://www.if.pw.edu.pl/~julas/TEXT/lab/stops.txt)
- **Wiadomości z etykietami fake/true** — 2000 rekordów z pliku Juliana Sienkiewicza. Jego opis wskazuje na Kaggle jako źródło i zaznacza brak pełnego opisu sposobu nadania etykiet. [Opis zbioru](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/textp_10.html) · [Oryginalny plik](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/data_fn.csv)
- **Pilot modelowania tematów przygotowany przez prowadzącego** — próbka wiadomości RMF24, TVP Info i Zero.pl. Pochodzenie dokumentów, zakres fragmentów i informacje o przetwarzaniu zawiera paczka danych używana przez notatnik.

Informacje o autorach, cytowaniu i warunkach korzystania z poszczególnych zasobów znajdują się w podanych źródłach, opisach danych i zachowanych plikach licencyjnych.


## Kopie danych

Wszystkie dane i modele językowe używane przez notatniki zachowano w katalogu `data/`, z adresami źródłowymi i sumami kontrolnymi w manifeście. Trzy oryginalne pliki z serwera Juliana Sienkiewicza są w `data/julian_sienkiewicz/`. [Opis danych](data/README.md) · [Manifest](data/manifest.json)

Modele spaCy są kopiami oficjalnych plików wheel z repozytorium explosion/spacy-models. Ich metadane i licencje pozostają w plikach. Zasoby NLTK zachowano w oryginalnych archiwach. News100 wyodrębniono z oficjalnego tmtoolkit 0.12.0. [Modele spaCy](https://github.com/explosion/spacy-models) · [Zasoby NLTK](https://github.com/nltk/nltk_data) · [tmtoolkit](https://pypi.org/project/tmtoolkit/0.12.0/)
