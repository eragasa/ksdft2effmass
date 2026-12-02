"""Trace the empirical-control chapter to its existing source and table."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]


class TestBulkSiliconVoglProtocol:
    """Document existing model controls without implying material validation."""

    def test_chapter__preserves_structure_conventions_and_provenance_limits(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        text = (protocol / "chapters/vogl-empirical-control-and-lcao.tex").read_text()
        master = (protocol / "protocol.tex").read_text()
        assert master.count(r"\input{chapters/vogl-empirical-control-and-lcao}") == 1
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        words = " ".join(text.split())
        for phrase in [
            "spinless, non-SOC",
            "dimensionless Cartesian wavevector",
            "not automatically the primitive reciprocal-coordinate",
            "spectral periodicity, not a claim",
            "No Gist or notebook code was copied",
            "no fourteenth fitted table parameter",
            "does not validate QE",
        ]:
            assert phrase in words
        assert "203 of the 208" in words
        assert "not newly calculated material parameters" in words

    def test_all_ten_bound_files__keep_their_exact_bytes(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        value: JsonValue = json.loads(
            (bulk / "protocol/vogl-control-chapter-sources.json").read_bytes()
        )
        assert type(value) is dict
        for field in ["source_changes", "parameter_changes", "external_code_imported"]:
            assert value[field] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 10
        for row in sources:
            assert type(row) is dict
            path = row["path"]
            assert type(path) is str
            payload = (repository_root / path).read_bytes()
            assert len(payload) == row["bytes"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]
        payload = (bulk / "controls/vogl-sp3s-star/table1.json").read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        assert (
            digest == "77d1766661d76778239a13e45e701c892c2ee4db0f74c43fb21df292da60ef27"
        )
        text = (
            bulk / "protocol/chapters/vogl-empirical-control-and-lcao.tex"
        ).read_text()
        assert digest in text
        table: JsonValue = json.loads(payload)
        assert type(table) is dict
        rows, order = table["rows"], table["parameter_order"]
        assert type(rows) is list and len(rows) == 16
        assert type(order) is list and len(order) == 13
        for row in rows:
            assert type(row) is dict
            parameters = row["values"]
            assert type(parameters) is dict and set(parameters) == set(order)

    def test_citations_and_reported_corrections__retain_the_source_boundary(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        text = (
            bulk / "protocol/chapters/vogl-empirical-control-and-lcao.tex"
        ).read_text()
        bibliography = (bulk / "technical-report/references.bib").read_text()
        keys = {
            key.strip()
            for group in re.findall(r"\\cite\{([^}]+)\}", text)
            for key in group.split(",")
        }
        assert keys == {
            "Vogl1983",
            "Harrison1980",
            "ChadiCohen1975",
            "MahdisadjadiGist",
            "Phillpot2026",
        }
        for key in keys:
            assert re.search(r"@\w+\{" + key + r",", bibliography)
        assert (
            r"\addbibresource{../technical-report/references.bib}"
            in (bulk / "protocol/protocol.tex").read_text()
        )
        build_config = (bulk / "protocol/.latexmkrc").read_text()
        assert "abs_path('../technical-report')" in build_config
        assert "$ENV{'BIBINPUTS'}" in build_config
        assert "openout_any" not in build_config
        for accepted, notebook in [
            ("-7.5273", "-7.5270"),
            ("6.7607", "6.7606"),
            ("-5.6448", "-5.6488"),
            ("-8.1124", "-8.1224"),
            ("4.6541", "4.6451"),
        ]:
            assert "$" + accepted + "$ & $" + notebook + "$" in text
