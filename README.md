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
| 09 | Analiza danych online · Reddit, przystanki i tramwaje | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_09_colab.ipynb) · [plik](notebooks/student/laboratorium_09_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_09_wzorcowe.ipynb) |
| 10 | Fake news · cechy stylu i TF-IDF | [Colab](https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/notebooks/student/laboratorium_10_colab.ipynb) · [plik](notebooks/student/laboratorium_10_colab.ipynb) | [Wzorzec](notebooks/reference/laboratorium_10_wzorcowe.ipynb) |

## Uruchamianie

1. Kliknij **Colab** przy wybranym ćwiczeniu. Do pracy nad rozwiązaniem zapisz własną kopię notatnika.
2. Uruchamiaj komórki od góry. Komórki przygotowania środowiska instalują biblioteki potrzebne w danym laboratorium.
3. Uzupełnij wskazane fragmenty kodu i odpowiedzi. Instrukcje oddania pracy znajdują się w odpowiednich notatnikach.

Materiały przygotowywano i sprawdzano na Pythonie 3.13. Wystarcza CPU. Szczegóły wersji bibliotek, ewentualnego restartu sesji i źródeł danych opisują komórki danego laboratorium. Wyniki mogą zależeć od wersji bibliotek i losowania.

Wszystkie dane i modele językowe potrzebne do ćwiczeń znajdują się w [katalogu data](data/README.md). Notatniki w lokalnym klonie odczytują je z tego katalogu, a w Colabie pobierają kopie z tego repozytorium i sprawdzają sumy SHA-256. Paczki z Drive, duże bloki Base64 i automatyczne pobieranie danych z innych domen zostały zastąpione wspólnym sposobem wczytywania. Biblioteki Pythona są instalowane przez pip.

W laboratoriach 3 i 4 do własnych prób dostępnych jest 25 wydań książek z paczki. Informacje o pochodzeniu korpusów, leksykonów i modeli znajdują się w [SOURCES.md](SOURCES.md) oraz [manifeście danych](data/manifest.json). Publiczna wersja wzorcowa modelowania tematów odtwarza wyniki interaktywne po uruchomieniu.

## Struktura repozytorium

- `notebooks/student/` — dziesięć notatników ćwiczebnych.
- `notebooks/reference/` — dziesięć odpowiadających im wersji wzorcowych.
- `scripts/data_access.py` — wspólny kod wczytywania danych, dołączony także do samodzielnych notatników Colaba.
- `scripts/validate_notebooks.py` — sprawdzenie formatu notatników, składni kodu, powiązań i integralności danych.
- `data/` — wszystkie korpusy, leksykony i modele językowe, z adresami źródłowymi i sumami SHA-256.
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
uv run --python 3.13 python scripts/test_data_access.py
```

Biblioteki specyficzne dla ćwiczeń są przygotowywane przez odpowiednie notatniki.
