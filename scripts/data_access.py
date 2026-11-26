"""Load checksum-verified course data from a local clone or the GitHub mirror."""
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import quote
import hashlib
import os
import tempfile
import zipfile

DATA_BASE_URL = "https://raw.githubusercontent.com/jfpio/textmining-laboratoria/main/data/"
NLTK_RESOURCES = {'averaged_perceptron_tagger_eng': {'category': 'taggers',
                                    'file': 'nltk/averaged_perceptron_tagger_eng.zip',
                                    'sha256': '6025f530624335c67d6547d44757b357b4e79bae030a0383e9887a92c1718f0b'},
 'punkt_tab': {'category': 'tokenizers',
               'file': 'nltk/punkt_tab.zip',
               'sha256': 'e57f64187974277726a3417ca6f181ec5403676c717672eef6a748a7b20e0106'},
 'universal_tagset': {'category': 'taggers',
                      'file': 'nltk/universal_tagset.zip',
                      'sha256': 'd490e1ae8f5625dcdfdda04be15c22a2aade8c2561a36a61edcdf0c7d6aa8352'},
 'wordnet': {'category': 'corpora',
             'file': 'nltk/wordnet.zip',
             'sha256': 'cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59'}}


def repository_file(relative_path, expected_sha256):
    """Return an unchanged local data file or a verified cached download."""
    current = Path.cwd().resolve()
    for parent in (current, *current.parents):
        candidate = parent / "data" / relative_path
        if candidate.is_file():
            if hashlib.sha256(candidate.read_bytes()).hexdigest() != expected_sha256:
                raise ValueError(f"Niezgodna suma kontrolna lokalnego pliku {relative_path}.")
            return candidate
    cached = current / ".textmining-data" / relative_path
    if cached.is_file() and hashlib.sha256(cached.read_bytes()).hexdigest() == expected_sha256:
        return cached
    url = DATA_BASE_URL + quote(relative_path, safe="/")
    print(f"Pobieram z repozytorium: {relative_path}")
    with urlopen(url, timeout=120) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != expected_sha256:
        raise ValueError(f"Pobrany plik {relative_path} ma inną wersję niż wymagana przez notatnik.")
    cached.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(dir=cached.parent, delete=False) as temporary:
            temporary_path = Path(temporary.name)
            temporary.write(data)
        os.replace(temporary_path, cached)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
    return cached


def extract_repository_zip(archive_path, destination):
    """Extract a verified course archive while keeping all paths inside its folder."""
    destination = Path(destination).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path) as archive:
        for member in archive.infolist():
            target = (destination / member.filename).resolve()
            if target != destination and destination not in target.parents:
                raise ValueError("Nieprawidłowa ścieżka w paczce danych.")
        archive.extractall(destination)
    return destination


def prepare_repository_nltk(resource_name):
    """Install an exact NLTK resource from the repository data mirror."""
    import nltk
    resource = NLTK_RESOURCES[resource_name]
    archive = repository_file(resource["file"], resource["sha256"])
    destination = Path.cwd() / ".textmining-data" / "nltk_data"
    extract_repository_zip(archive, destination / resource["category"])
    if str(destination.resolve()) not in nltk.data.path:
        nltk.data.path.insert(0, str(destination.resolve()))
    return destination.resolve()
