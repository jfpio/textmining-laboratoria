"""Collect consecutive GPS fixes of one Warsaw tram from the current city API."""

import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo


POSITION_URL = "https://dane.um.warszawa.pl/api/action/get_ztm_lokalizacja_pojazdow"
SECRET_NAME = "WARSAW_API_KEY"
WARSAW = ZoneInfo("Europe/Warsaw")
CSV_FIELDS = ["vehicle_id", "line", "brigade", "time", "fetched_at", "lat", "lon"]


def read_colab_key():
    """Get the city token from the notebook's authorized Colab secrets."""
    try:
        from google.colab import userdata
    except ImportError:
        raise RuntimeError("Uruchom zbieranie pomiarów w Google Colab.") from None

    try:
        token = (userdata.get(SECRET_NAME) or "").strip()
    except (userdata.SecretNotFoundError, userdata.NotebookAccessError):
        raise RuntimeError(f"Dodaj sekret {SECRET_NAME} i włącz dostęp dla tego notatnika.") from None

    if not token or any(char.isspace() for char in token):
        raise RuntimeError(f"Zapisz w sekrecie {SECRET_NAME} sam token pobrany z portalu.")
    return token


def fetch_positions(token):
    """Fetch tram positions and return validated fixes with UTC timestamps."""
    request = Request(
        POSITION_URL,
        data=json.dumps({"type": 2}).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    request.add_unredirected_header("Authorization", token)
    try:
        with urlopen(request, timeout=15) as response:
            payload = json.load(response)
    except HTTPError as error:
        if error.code in (408, 429, 502, 503, 504):
            raise ConnectionError(f"API zwróciło HTTP {error.code}.") from None
        raise RuntimeError(
            f"API zwróciło HTTP {error.code}. Sprawdź token z nowego portalu miasta."
        ) from None
    except (URLError, TimeoutError):
        raise ConnectionError("Brak odpowiedzi z API.") from None
    except (ValueError, UnicodeError):
        raise RuntimeError("Odpowiedź API nie jest poprawnym JSON-em.") from None

    records = payload.get("result") if isinstance(payload, dict) else payload
    if not isinstance(records, list):
        raise RuntimeError("API nie zwróciło listy pozycji. Sprawdź token i dostępność usługi.")

    positions = []
    for record in records:
        try:
            if not isinstance(record, dict) or record.get("VehicleNumber") in (None, ""):
                continue
            measured_at = datetime.fromisoformat(record["Time"])
            if measured_at.tzinfo is None:
                measured_at = measured_at.replace(tzinfo=WARSAW)
            lat, lon = float(record["Lat"]), float(record["Lon"])
            vehicle_id = str(record["VehicleNumber"]).strip()
            if not vehicle_id or not (-90 <= lat <= 90 and -180 <= lon <= 180):
                continue
        except (KeyError, TypeError, ValueError):
            continue
        positions.append({
            "vehicle_id": vehicle_id,
            "line": str(record.get("Lines") or "").strip(),
            "brigade": str(record.get("Brigade") or "").strip(),
            "time": measured_at.astimezone(timezone.utc),
            "lat": lat,
            "lon": lon,
        })
    if records and not positions:
        raise RuntimeError("Format rekordów API różni się od oczekiwanego formatu pozycji tramwajów.")
    return positions


def collect_tram_positions(output_path, *, line="", vehicle_id=""):
    """Poll every minute for up to 60 attempts and save up to 36 valid fixes."""
    token = read_colab_key()
    output_path = Path(output_path)
    selected_vehicle = str(vehicle_id).strip()
    requested_line = str(line).strip()
    last_fix = None
    count = 0
    next_poll = time.monotonic()

    with output_path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        try:
            for attempt in range(1, 61):
                time.sleep(max(0, next_poll - time.monotonic()))
                next_poll = time.monotonic() + 60
                try:
                    positions = fetch_positions(token)
                except ConnectionError as error:
                    print(f"Próba {attempt}: {error} Następna za minutę.", flush=True)
                    continue

                fetched_at = datetime.now(timezone.utc)
                candidates = [
                    row for row in positions
                    if 0 <= (fetched_at - row["time"]).total_seconds() <= 120
                    and (not selected_vehicle or row["vehicle_id"] == selected_vehicle)
                    and (last_fix is not None or not requested_line or row["line"] == requested_line)
                    and (last_fix is None or row["time"] > last_fix)
                ]
                if not candidates:
                    print(f"Próba {attempt}: brak nowej pozycji. Zapisano {count}/36.", flush=True)
                    continue

                fix = max(candidates, key=lambda row: row["time"])
                if last_fix is None:
                    selected_vehicle = fix["vehicle_id"]
                    print(f"Śledzę tramwaj {selected_vehicle}, linia {fix['line']}.", flush=True)
                last_fix = fix["time"]
                writer.writerow({**fix, "time": last_fix.isoformat(), "fetched_at": fetched_at.isoformat()})
                handle.flush()
                count += 1
                print(f"Zapisano {count}/36 · GPS {last_fix.astimezone(WARSAW):%H:%M:%S}.", flush=True)
                if count == 36:
                    break
        except KeyboardInterrupt:
            print("Przerwano zbieranie pomiarów.", flush=True)
        finally:
            status = "Komplet" if count == 36 else "Niepełny zapis"
            print(f"{status}: {count}/36 · {output_path}", flush=True)

    return count
