# Laboratoria z eksploracji tekstu

Notatniki dydaktyczne przygotowane na zajęcia prowadzone przez **Jana Piotrowskiego**. Zawierają ćwiczenia do uzupełnienia, pytania interpretacyjne, prace domowe i rozwiązania wzorcowe.

Podstawą zakresu tematów, przykładów i części zadań są materiały **Juliana Sienkiewicza** do kursu **„Eksploracja Tekstu i Analiza Danych On-line”**. Adaptacja obejmuje przygotowanie Google Colaba, podział zajęć na krótkie części, objaśnienia, ćwiczenia, pytania do interpretacji oraz zmiany niektórych danych i przykładów. Oryginalne laboratoria i zadania stanowią główne źródło tej kolekcji. [Materiały Juliana Sienkiewicza](https://server902672.nazwa.pl/jsienkiewicz/TEXT/) · [Oryginalne zadania](https://server902672.nazwa.pl/jsienkiewicz/TEXT/lab/zad.html)

## Notatniki

Oznaczenia TM i EMB odnoszą się do naszych rozszerzonych bloków zajęć. Powiązanie z numeracją materiałów źródłowych opisano w [SOURCES.md](SOURCES.md).

| Blok | Temat | Wersja ćwiczebna | Wersja wzorcowa |
|---|---|---|---|
| 01 | Od tekstu do porównywania dokumentów | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_01_colab.ipynb) · [plik](notebooks/student/laboratorium_01_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_01_wzorcowe.ipynb) |
| 02 | TF-IDF, spaCy i tmtoolkit | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_02_colab.ipynb) · [plik](notebooks/student/laboratorium_02_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_02_wzorcowe.ipynb) |
| 03 | Prawa Zipfa i Heapa | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_03_colab.ipynb) · [plik](notebooks/student/laboratorium_03_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_03_wzorcowe.ipynb) |
| 04 | N-gramy, chmury i sieci słów | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_04_colab.ipynb) · [plik](notebooks/student/laboratorium_04_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_04_wzorcowe.ipynb) |
| 05 | Sentyment słownikowy i części mowy | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_05_colab.ipynb) · [plik](notebooks/student/laboratorium_05_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_05_wzorcowe.ipynb) |
| 06 | WordNet i sentyment pod nadzorem | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_06_colab.ipynb) · [plik](notebooks/student/laboratorium_06_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_06_wzorcowe.ipynb) |
| TM | Modelowanie tematów · LDA i BERTopic | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_topic_modelling_colab.ipynb) · [plik](notebooks/student/laboratorium_topic_modelling_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_topic_modelling_wzorcowe.ipynb) |
| EMB | Embeddingi i rekomendacje utworów | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_embeddingi_colab.ipynb) · [plik](notebooks/student/laboratorium_embeddingi_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_embeddingi_wzorcowe.ipynb) |

## Uruchamianie

1. Kliknij **Colab** przy wybranym ćwiczeniu. Do pracy nad rozwiązaniem zapisz własną kopię notatnika.
2. Uruchamiaj komórki od góry. Komórki przygotowania środowiska instalują biblioteki potrzebne w danym laboratorium.
3. Uzupełnij wskazane fragmenty kodu i odpowiedzi. Instrukcje oddania pracy znajdują się w odpowiednich notatnikach.

Materiały przygotowywano i sprawdzano na Pythonie 3.13. Wystarcza CPU. Szczegóły wersji bibliotek, ewentualnego restartu sesji i źródeł danych opisują komórki danego laboratorium. Wyniki mogą zależeć od wersji bibliotek i losowania.

Część starszych notatników ma dane osadzone. Nowsze pobierają dane z kopii w tym repozytorium, innych adresów źródłowych lub publicznych paczek na Google Drive. Linki i sumy kontrolne znajdują się w kodzie. Modelowanie tematów korzysta z oddzielnej paczki wiadomości przygotowanej do zajęć; opis jej zakresu jest w manifeście paczki. Publiczna wersja wzorcowa tego bloku zawiera uzupełniony kod i odpowiedzi, a interaktywne wyniki odtwarza po uruchomieniu.

Kopie Inwokacji, tabeli ocen Warriner i współautorów oraz zbioru BBC znajdują się w [katalogu danych](data/README.md).

## Struktura repozytorium

- `notebooks/student/` — osiem notatników ćwiczebnych.
- `notebooks/reference/` — osiem odpowiadających im wersji wzorcowych.
- `scripts/validate_notebooks.py` — sprawdzenie formatu notatników, składni kodu i powiązań między wersjami.
- `data/` — kopie danych z serwera Juliana Sienkiewicza, z adresami źródłowymi i sumami SHA-256.
- `SOURCES.md` — autorzy materiałów źródłowych, powiązania tematów oraz źródła danych.
- `third_party/` — zachowane informacje licencyjne źródeł zewnętrznych.

## Praca lokalna

Po sklonowaniu repozytorium można uruchomić Jupytera przez [uv](https://docs.astral.sh/uv/):

```sh
uv run --python 3.13 jupyter notebook
```

Sprawdzenie kolekcji:

```sh
uv run --python 3.13 python scripts/validate_notebooks.py
```

Biblioteki specyficzne dla ćwiczeń są przygotowywane przez odpowiednie notatniki.
