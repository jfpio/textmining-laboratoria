"""Validate the public notebook collection and mirrored teaching data."""
from pathlib import Path
import ast
import csv
import hashlib
import json
import re
import sys
from urllib.parse import unquote, urlsplit

import nbformat

ROOT = Path(__file__).resolve().parents[1]
STUDENT_DIR = ROOT / 'notebooks/student'
REFERENCE_DIR = ROOT / 'notebooks/reference'
REPOSITORY = 'https://github.com/jfpio/textmining-laboratoria'
COLAB_PREFIX = 'https://colab.research.google.com/github/jfpio/textmining-laboratoria/blob/main/'


def check_notebooks():
    """Check notebook structure, executable syntax and the student/reference pairs."""
    students = sorted(STUDENT_DIR.glob('*.ipynb'))
    references = sorted(REFERENCE_DIR.glob('*.ipynb'))
    assert len(students) == len(references) == 10, 'Oczekiwano dziesięciu par notatników.'
    expected_references = {path.name.replace('_colab.ipynb', '_wzorcowe.ipynb') for path in students}
    assert expected_references == {path.name for path in references}, 'Brakuje odpowiadających wersji wzorcowych.'
    for path in students + references:
        notebook = nbformat.read(path, as_version=4)
        nbformat.validate(notebook)
        assert notebook.metadata['colab']['name'] == path.name, f'Niezgodna nazwa Colaba w {path.name}.'
        for cell in notebook.cells:
            if cell.cell_type != 'code':
                continue
            tree = ast.parse(cell.source)
            assert all(output.output_type != 'error' for output in cell.outputs), f'Zapisany błąd w {path.name}.'
            if path.parent == STUDENT_DIR:
                assert cell.execution_count is None and not cell.outputs, f'Wyniki w wersji ćwiczebnej {path.name}.'
            else:
                assert not any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree)), f'Nieuzupełniony kod w {path.name}.'
            assert not re.search(r'(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}', cell.source), f'Token w {path.name}.'
            assert '/Users/janpiotrowski/' not in cell.source, f'Lokalna ścieżka w {path.name}.'
    topic_reference = nbformat.read(REFERENCE_DIR / 'laboratorium_topic_modelling_wzorcowe.ipynb', as_version=4)
    assert all(not cell.outputs for cell in topic_reference.cells if cell.cell_type == 'code'), 'Zapisane fragmenty artykułów w publicznym wzorcu TM.'
    return students, references


def check_links(students):
    """Check local documentation links and every published Colab target."""
    documents = [ROOT / 'README.md', ROOT / 'SOURCES.md', ROOT / 'data/README.md']
    for path in documents:
        for target in re.findall(r'\]\(([^\s)]+)\)', path.read_text(encoding='utf-8')):
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            destination = (path.parent / unquote(parsed.path)).resolve()
            assert destination.is_relative_to(ROOT) and destination.exists(), f'Niepoprawny link {target} w {path.name}.'
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    colab_links = re.findall(re.escape(COLAB_PREFIX) + r'([^\s)]+)', readme)
    assert len(colab_links) == len(students), 'Niepełna lista linków do Colaba.'
    assert {ROOT / path for path in colab_links} == set(students), 'Linki do Colaba wskazują inne pliki.'
    for path in STUDENT_DIR.glob('laboratorium_0[156]_colab.ipynb'):
        notebook = nbformat.read(path, as_version=4)
        for cell in notebook.cells:
            if cell.cell_type == 'markdown':
                for target in re.findall(r'\]\(([^\s)]+)\)', cell.source):
                    parsed = urlsplit(target)
                    if parsed.scheme or not parsed.path:
                        continue
                    assert (path.parent / unquote(parsed.path)).resolve().exists(), f'Niepoprawny link w {path.name}: {target}.'


def check_data():
    """Verify original bytes, CSV schemas and notebook download checksums."""
    manifest = json.loads((ROOT / 'data/manifest.json').read_text(encoding='utf-8'))
    entries = {Path(entry['file']).name: entry for entry in manifest['files']}
    assert {'inwokacja.txt', 'Ratings_Warriner_et_al.csv', 'data_bbc.csv', 'dane_lab01.zip', 'dane_lab05.zip', 'dane_topic_modelling_TK.zip', 'train.txt', 'song_hash.txt'}.issubset(entries)
    for entry in manifest['files']:
        path = ROOT / 'data' / entry['file']
        data = path.read_bytes()
        assert len(data) == entry['bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256'], f'Niezgodna kopia {path.name}.'
        assert entry['mirror_url'] == REPOSITORY.replace('github.com/', 'raw.githubusercontent.com/') + '/main/data/' + entry['file']
    with (ROOT / 'data' / entries['data_bbc.csv']['file']).open(encoding='ISO-8859-1', newline='') as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == ['doc', 'text', 'emo']
        rows = list(reader)
        assert len(rows) == 8867 and {row['emo'] for row in rows} == {'-1', '0', '1'}
    with (ROOT / 'data' / entries['Ratings_Warriner_et_al.csv']['file']).open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        assert {'Word', 'V.Mean.Sum', 'A.Mean.Sum'}.issubset(reader.fieldnames)
        assert sum(1 for _ in reader) == 13915
    for folder in (STUDENT_DIR, REFERENCE_DIR):
        notebook = nbformat.read(folder / ('laboratorium_06_colab.ipynb' if folder == STUDENT_DIR else 'laboratorium_06_wzorcowe.ipynb'), as_version=4)
        source = next(cell.source for cell in notebook.cells if cell.id == 'data')
        assert entries['data_bbc.csv']['file'] in source
        assert entries['data_bbc.csv']['sha256'] in source
    import gzip
    import zipfile
    for entry in manifest['files']:
        path = ROOT / 'data' / entry['file']
        if path.name.endswith('.json.gz'):
            json.loads(gzip.decompress(path.read_bytes()))
        if path.name == 'data_fn.csv.gz':
            with gzip.open(path, 'rt', encoding='utf-8-sig', newline='') as handle:
                reader = csv.DictReader(handle)
                assert {'id', 'title', 'text', 'label'}.issubset(reader.fieldnames)
                labels = [row['label'] for row in reader]
                assert len(labels) == 2000 and set(labels) == {'0', '1'}
        if path.suffix == '.zip':
            with zipfile.ZipFile(path) as archive:
                assert archive.testzip() is None, f'Uszkodzone archiwum {path.name}.'
                manifest_names = [name for name in archive.namelist() if name.endswith('/manifest.json') or name == 'manifest.json']
                for manifest_name in manifest_names:
                    package = json.loads(archive.read(manifest_name))
                    prefix = manifest_name.removesuffix('manifest.json')
                    for filename, digest in package.get('sha256', {}).items():
                        assert hashlib.sha256(archive.read(prefix + filename)).hexdigest() == digest
    all_sources = '\n'.join(cell.source for folder in (STUDENT_DIR, REFERENCE_DIR) for file in folder.glob('*.ipynb') for cell in nbformat.read(file, as_version=4).cells if cell.cell_type == 'code')
    for forbidden in ('gdown.download', 'nltk.download', 'storage.googleapis.com', 'PAKIET_B64', '_dane_b64', 'from_builtin_corpus'):
        assert forbidden not in all_sources, f'Pozostało stare wczytywanie danych: {forbidden}.'
    for entry in manifest['files']:
        assert entry['sha256'] in all_sources or entry.get('usage') == 'source_backup', f'Brak sumy kontrolnej zasobu w notatnikach: {entry["file"]}.'
    helper = (ROOT / 'scripts/data_access.py').read_text().strip()
    for folder in (STUDENT_DIR, REFERENCE_DIR):
        for file in folder.glob('*.ipynb'):
            first_code = next(cell for cell in nbformat.read(file, as_version=4).cells if cell.cell_type == 'code')
            assert helper in first_code.source, f'Niespójny kod dostępu do danych w {file.name}.'
    return len(manifest['files'])


def main():
    students, references = check_notebooks()
    check_links(students)
    data_count = check_data()
    print(f'Sprawdzono {len(students)} notatników ćwiczebnych, {len(references)} wzorcowych i {data_count} zasobów danych.')
    print('Format, składnia, linki, pary notatników oraz sumy kontrolne są poprawne.')


if __name__ == '__main__':
    try:
        main()
    except (AssertionError, ValueError, SyntaxError) as error:
        print(f'Błąd weryfikacji: {error}', file=sys.stderr)
        sys.exit(1)
