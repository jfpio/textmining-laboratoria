# Warszawskie tramwaje · pomiar z 17 grudnia 2026

Zbieranie trwało od 11:34:06 do 11:35:06 czasu warszawskiego.
API zwróciło 13 z 13 zaplanowanych migawek. [Źródło: Miasto Stołeczne Warszawa / ZTM](https://dane.um.warszawa.pl/).

- [tram_snapshots.csv](tram_snapshots.csv) zawiera wszystkie 3387 odczytów, łącznie z powtórkami.
- [tram_changes.csv](tram_changes.csv) zawiera 1505 odcinków między nowymi odczytami GPS, w tym odcinki z zerowym przemieszczeniem.
- [tram_top5.csv](tram_top5.csv) i [tram_top5.html](tram_top5.html) przedstawiają po jednym najszybszym odcinku dla każdego z pięciu najwyżej sklasyfikowanych pojazdów.

Znaczniki czasu w CSV zapisano w UTC. Do porównań zachowano odczyty GPS mające
maksymalnie 120 s w chwili pobrania. Po odrzuceniu powtórzeń tego samego czasu
dla tego samego pojazdu porównano kolejne pozycje w odstępach do 30 s. Prędkość
to odległość po powierzchni Ziemi między punktami podzielona przez różnicę
czasów GPS. Na wynik wpływają jakość pomiaru oraz przebieg torów. Podkład to
[ortofotomapa GUGiK / Geoportal](https://www.geoportal.gov.pl/pl/dane/ortofotomapa-orto/).
