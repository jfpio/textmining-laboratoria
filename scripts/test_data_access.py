"""Check local and Colab-style access to the mirrored teaching resources."""
from contextlib import chdir
import hashlib
from io import BytesIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote
import zipfile

import data_access

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "data/manifest.json").read_text(encoding="utf-8"))


class DataAccessTests(unittest.TestCase):
    """Exercise the download, cache and integrity behavior used by all notebooks."""

    def test_local_clone_needs_no_network(self):
        with chdir(ROOT / "notebooks/student"), patch.object(data_access, "urlopen", side_effect=AssertionError("Nieoczekiwane pobranie")):
            for entry in MANIFEST["files"]:
                with self.subTest(file=entry["file"]):
                    actual = data_access.repository_file(entry["file"], entry["sha256"])
                    self.assertEqual(actual, ROOT / "data" / entry["file"])

    def test_colab_download_cache_and_corruption_recovery(self):
        def mirrored_response(url, timeout):
            self.assertTrue(url.startswith(data_access.DATA_BASE_URL))
            relative = unquote(url.removeprefix(data_access.DATA_BASE_URL))
            return BytesIO((ROOT / "data" / relative).read_bytes())

        with tempfile.TemporaryDirectory() as folder, chdir(folder):
            with patch.object(data_access, "urlopen", side_effect=mirrored_response) as fetch:
                for entry in MANIFEST["files"]:
                    with self.subTest(file=entry["file"]):
                        path = data_access.repository_file(entry["file"], entry["sha256"])
                        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), entry["sha256"])
                        request_count = fetch.call_count
                        self.assertEqual(data_access.repository_file(entry["file"], entry["sha256"]), path)
                        self.assertEqual(fetch.call_count, request_count)
                entry = MANIFEST["files"][0]
                path = Path(".textmining-data") / entry["file"]
                path.write_bytes(b"damaged cache")
                count = fetch.call_count
                data_access.repository_file(entry["file"], entry["sha256"])
                self.assertEqual(fetch.call_count, count + 1)

    def test_rejects_changed_download(self):
        with tempfile.TemporaryDirectory() as folder, chdir(folder):
            with patch.object(data_access, "urlopen", return_value=BytesIO(b"wrong version")):
                with self.assertRaisesRegex(ValueError, "inną wersję"):
                    data_access.repository_file("example.txt", hashlib.sha256(b"expected").hexdigest())
            self.assertFalse(Path(".textmining-data/example.txt").exists())

    def test_rejects_changed_local_copy(self):
        with tempfile.TemporaryDirectory() as folder, chdir(folder):
            Path("data").mkdir()
            Path("data/example.txt").write_bytes(b"wrong version")
            with patch.object(data_access, "urlopen", side_effect=AssertionError("Nieoczekiwane pobranie")):
                with self.assertRaisesRegex(ValueError, "lokalnego pliku"):
                    data_access.repository_file("example.txt", hashlib.sha256(b"expected").hexdigest())

    def test_rejects_archive_paths_outside_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "example.zip"
            with zipfile.ZipFile(archive, "w") as output:
                output.writestr("../outside.txt", "example")
            with self.assertRaisesRegex(ValueError, "ścieżka"):
                data_access.extract_repository_zip(archive, Path(folder) / "inside")
            self.assertFalse((Path(folder) / "outside.txt").exists())


if __name__ == "__main__":
    unittest.main()
