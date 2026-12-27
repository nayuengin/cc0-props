"""Offline checks using the tracked catalog and small ZIP fixtures."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import release_packs as release


class ReleasePacksTest(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(release.CATALOG_JSON.read_text(encoding="utf-8"))
        self.ledger = json.loads(release.LEDGER_JSON.read_text(encoding="utf-8"))

    def test_complete_inventory(self):
        archives, groups = release.release_plan(self.catalog, self.ledger)
        self.assertEqual(len(archives), self.catalog["total_props"] + len(groups))

    def test_empty_inventory(self):
        self.catalog.update(props=[], categories=[], total_props=0)
        self.ledger.update(props={}, packs={})
        with self.assertRaises(ValueError):
            release.release_plan(self.catalog, self.ledger)

    def test_missing_pack_or_extra_prop(self):
        key, pack = self.ledger["packs"].popitem()
        with self.assertRaises(ValueError):
            release.release_plan(self.catalog, self.ledger)
        self.ledger["packs"][key] = pack
        self.ledger["props"]["extra"] = {}
        with self.assertRaises(ValueError):
            release.release_plan(self.catalog, self.ledger)

    def test_duplicate_id(self):
        self.catalog["props"].append(self.catalog["props"][0])
        with self.assertRaises(ValueError):
            release.release_plan(self.catalog, self.ledger)

    def test_matching_catalog_and_ledger_cannot_redirect_downloads(self):
        prop = self.catalog["props"][0]
        bundle = self.ledger["props"][prop["id"]]["bundle_zip"]
        bundle["url"] = prop["bundle_zip_url"] = bundle["url"].replace(".dev/", ".dev.invalid/")
        with self.assertRaises(ValueError):
            release.release_plan(self.catalog, self.ledger)

    @patch("release_packs.http.client.HTTPSConnection")
    def test_redirect_and_stale_directory(self, connection):
        response = connection.return_value.getresponse.return_value.__enter__.return_value
        response.status = 302
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "out"
            with self.assertRaisesRegex(ValueError, "HTTP 302"):
                release.verify(self.catalog, self.ledger, output=output)
            self.assertFalse((output / "manifest.json").exists())
            with self.assertRaises(FileExistsError):
                release.verify(self.catalog, self.ledger, output=output)
            connection.return_value.request.assert_called_once()

    @patch("release_packs.time.sleep")
    @patch("release_packs.http.client.HTTPSConnection")
    def test_rate_limit_before_download(self, connection, sleep):
        response = connection.return_value.getresponse.return_value.__enter__.return_value
        response.getheader.return_value = "92"
        info = next(iter(release.release_plan(self.catalog, self.ledger)[0].values()))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.zip"
            response.status = 429
            with self.assertRaisesRegex(ValueError, "HTTP 429"):
                release.download(info, path)
            self.assertFalse(path.exists())
            self.assertEqual(connection.call_count, 4)
            self.assertEqual([c.args[0] for c in sleep.call_args_list], [92, 130, 195])

            def recover(_):
                response.status = 200

            sleep.side_effect = recover
            response.read.side_effect = [b"zip", b""]
            release.download(info, path)
            self.assertEqual(path.read_bytes(), b"zip")
            self.assertEqual(connection.call_count, 6)
            self.assertEqual(connection.return_value.close.call_count, 6)

    def test_corrupt_local_header_with_matching_archive_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.zip"
            with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
                zf.writestr("sample/model", b"current")
            data = bytearray(path.read_bytes())
            data[8] = zipfile.ZIP_STORED  # Change only the local compression method.
            path.write_bytes(data)
            info = {"bytes": len(data), "sha256": release.sha256_file(path)}
            with self.assertRaisesRegex(ValueError, "local header"):
                release.check_zip(path, info, {"sample/model": None})

    def test_missing_modified_and_stale_members(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.zip"
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("sample/model", b"current")
            info = {"bytes": path.stat().st_size, "sha256": release.sha256_file(path)}
            expected = {"sample/model": None}
            current = release.check_zip(path, info, expected)
            with self.assertRaisesRegex(ValueError, "missing"):
                release.check_zip(path, info, {**expected, "sample/other": None})
            path.write_bytes(path.read_bytes().replace(b"current", b"changed"))
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                release.check_zip(path, info, current)
            info["sha256"] = release.sha256_file(path)
            with self.assertRaises(zipfile.BadZipFile):
                release.check_zip(path, info, current)
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("sample/model", b"earlier")
            info["sha256"] = release.sha256_file(path)
            with self.assertRaisesRegex(ValueError, "content mismatch"):
                release.check_zip(path, info, current)


if __name__ == "__main__":
    unittest.main()
