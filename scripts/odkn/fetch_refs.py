"""Optional helper to refresh pinned datos-bo/ine-dpa LF reference snapshots."""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import urllib.request

from scripts.odkn.contracts import assert_clean_bytes, sha256_bytes
from scripts.odkn.errors import FailFastError

DEFAULT_COMMIT = "8830db25da58e3a85af8944520c7d6cb309581a2"
REF_FILES = {
    "departamentos.csv": "departamentos.csv",
    "provincias.csv": "provincias.csv",
    "municipios.csv": "municipios.csv",
    "nombres_a_ine.csv": "crosswalks/nombres_a_ine.csv",
    "provincias_a_ine.csv": "crosswalks/provincias_a_ine.csv",
    "municipios_a_ine.csv": "crosswalks/municipios_a_ine.csv",
}


def refresh_refs(repo_root: pathlib.Path, commit_sha: str) -> None:
    if len(commit_sha) != 40 or not all(c in "0123456789abcdef" for c in commit_sha):
        raise FailFastError(
            code="INVALID_COMMIT_SHA",
            file="fetch_refs.py",
            expected="40-hex lowercase commit SHA",
            observed=commit_sha,
        )
    ref_dir = repo_root / "knowledge" / "references" / "ine-dpa"
    ref_dir.mkdir(parents=True, exist_ok=True)
    meta: dict[str, dict[str, object]] = {}
    for local_name, remote_rel in REF_FILES.items():
        url = (
            f"https://raw.githubusercontent.com/andres-chirinos/datos-bo/{commit_sha}"
            f"/knowledge/bundles/ine-dpa/{remote_rel}"
        )
        with urllib.request.urlopen(url, timeout=30) as resp:
            if resp.status != 200:
                raise FailFastError(
                    code="HTTP_ERROR",
                    file=url,
                    expected="HTTP 200",
                    observed=resp.status,
                )
            raw = resp.read()
        had_crlf = b"\r\n" in raw
        norm = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        text = assert_clean_bytes(norm, local_name, forbid_html_comments=True)
        rows = list(csv.DictReader(text.splitlines()))
        if not rows:
            raise FailFastError(
                code="REF_EMPTY",
                file=url,
                sha256=sha256_bytes(raw),
                expected=">= 1 data row",
                observed=0,
            )
        (ref_dir / local_name).write_bytes(norm)
        meta[local_name] = {
            "upstream_url": url,
            "upstream_sha256": sha256_bytes(raw),
            "upstream_bytes": len(raw),
            "normalized_crlf_to_lf": had_crlf,
            "local_sha256": sha256_bytes(norm),
            "local_bytes": len(norm),
            "row_count": len(rows),
            "columns": list(rows[0].keys()),
        }
    manifest = pathlib.Path(__file__).resolve().parent / "ref_hashes.json"
    manifest.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh pinned ine-dpa CSV snapshots.")
    parser.add_argument("--commit", default=DEFAULT_COMMIT)
    parser.add_argument("--repo-root", default=str(pathlib.Path(__file__).resolve().parents[2]))
    args = parser.parse_args()
    refresh_refs(pathlib.Path(args.repo_root), args.commit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
