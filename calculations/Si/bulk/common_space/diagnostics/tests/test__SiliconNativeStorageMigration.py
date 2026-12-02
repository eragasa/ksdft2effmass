"""Storage-location contract tests; no electronic-structure calculation or replay."""

import ast
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest
from common_space.native_storage import SiliconNativeStorageMigration


class TestSiliconNativeStorageMigration:
    @staticmethod
    def migration(tmp_path: Path) -> SiliconNativeStorageMigration:
        return SiliconNativeStorageMigration(
            historical_root=tmp_path / "native",
            canonical_root=tmp_path / "native/Si/bulk",
            occurrence_names=("occurrence-001",),
            excluded_roots=(tmp_path / "native/structures",),
        )

    def test__historical_identity__has_one_canonical_location(
        self, tmp_path: Path
    ) -> None:
        migration = self.migration(tmp_path)
        recorded = migration.historical_root / "occurrence-001/run/tmp/system.wfc1"
        assert migration.locate(recorded) == (
            migration.canonical_root / "occurrence-001/run/tmp/system.wfc1"
        )

    def test__existing_legacy_file__is_never_a_fallback(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        recorded = migration.historical_root / "occurrence-001/run/native.dat"
        recorded.parent.mkdir(parents=True)
        recorded.write_bytes(b"synthetic legacy payload")
        located = migration.locate(recorded)
        assert located != recorded
        with pytest.raises(FileNotFoundError):
            located.read_bytes()

    def test__canonical_path__is_idempotent(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        canonical = migration.canonical_root / "occurrence-001/run/native.dat"
        assert migration.locate(canonical) == canonical

    def test__unrelated_source__is_unchanged(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        repository = tmp_path / "repository/source.json"
        assert migration.locate(repository) == repository

    def test__shared_structure_catalog__is_not_migrated(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        catalog = migration.historical_root / "structures/structure-catalog.sqlite3"
        assert migration.locate(catalog) == catalog

    def test__unknown_occurrence__is_rejected(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        with pytest.raises(ValueError, match="not in the migration contract"):
            migration.locate(migration.historical_root / "unregistered/run/native.dat")

    def test__traversal__is_rejected(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        with pytest.raises(ValueError, match="traversal"):
            migration.locate(migration.historical_root / "occurrence-001/../other")

    def test__relative_source__is_rejected(self, tmp_path: Path) -> None:
        with pytest.raises(TypeError, match="absolute pathlib"):
            self.migration(tmp_path).locate(Path("relative/native.dat"))

    def test__migration_record__is_immutable(self, tmp_path: Path) -> None:
        migration = self.migration(tmp_path)
        with pytest.raises(FrozenInstanceError):
            migration.canonical_root = tmp_path / "replacement"  # type: ignore[misc]

    @staticmethod
    def source_pair(
        relative: str, maintained_relative: str
    ) -> tuple[ast.Module, ast.Module]:
        bulk = Path(__file__).resolve().parents[3]
        archived = (
            bulk
            / "protocol/path-migrations/native-storage-001/as-run-source/calculations/Si/bulk"
            / (relative + ".txt")
        )
        before = ast.parse(archived.read_text())
        after = ast.parse((bulk / maintained_relative).read_text())
        after.body = [
            node
            for node in after.body
            if not (
                isinstance(node, ast.ImportFrom)
                and node.module == "common_space.native_storage"
            )
        ]
        return before, after

    def test__producer_adaptation__changes_only_storage_resolution(self) -> None:
        before, after = self.source_pair(
            "common_space/diagnostics/diagnosis.py",
            "common_space/diagnostics/diagnosis.py",
        )
        original = next(
            node
            for node in ast.walk(before)
            if isinstance(node, ast.FunctionDef) and node.name == "resolve"
        )
        changed = next(
            node
            for node in ast.walk(after)
            if isinstance(node, ast.FunctionDef) and node.name == "resolve"
        )
        changed.body[0] = original.body[0]
        statement = changed.body[-2]
        assert isinstance(statement, ast.If)
        assert ast.dump(statement.body[0]) == ast.dump(
            ast.parse(
                "return SiliconNativeStorageMigration.retained().locate(path)"
            ).body[0]
        )
        statement.body = [ast.parse("return path").body[0]]
        assert ast.dump(after) == ast.dump(before)

    def test__verifier_adaptation__changes_only_input_location(self) -> None:
        before, after = self.source_pair(
            "analysis/common-space-verification/run_verification.py",
            "reduction/common-space/independent-verification/run_verification.py",
        )
        bulk_assignment = next(
            node
            for node in after.body
            if isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "BULK"
        )
        assert ast.dump(bulk_assignment) == ast.dump(
            ast.parse("BULK = Path(__file__).resolve().parents[3]").body[0]
        )
        bulk_assignment.value = (
            ast.parse("BULK = Path(__file__).resolve().parents[2]").body[0].value
        )
        changed = next(
            node
            for node in ast.walk(after)
            if isinstance(node, ast.FunctionDef) and node.name == "_load"
        )
        assert ast.dump(changed.body.pop(0)) == ast.dump(
            ast.parse(
                "path = SiliconNativeStorageMigration.retained().locate(path)"
            ).body[0]
        )
        relocated = [
            node
            for node in ast.walk(after)
            if isinstance(node, ast.Constant)
            and node.value
            == "reduction/common-space/rank-diagnosis/executions/csd1-run-001"
        ]
        assert len(relocated) == 1
        relocated[0].value = "analysis/common-space-producer/run-001"
        declaration_locations = [
            node
            for node in ast.walk(after)
            if isinstance(node, ast.Constant)
            and node.value == "protocol/input-records/source-state-assertions.json"
        ]
        assert len(declaration_locations) == 1
        declaration_locations[
            0
        ].value = "analysis/wannier-window-remedy/source-state-assertions.json"
        assert ast.dump(after) == ast.dump(before)

    def test__retained_policy__declares_41_occurrences(self) -> None:
        migration = SiliconNativeStorageMigration.retained()
        assert len(migration.occurrence_names) == 41
        assert migration.historical_root == Path("/Users/eugene/projects/ksdft2effmass")
        assert migration.canonical_root == migration.historical_root / "Si/bulk"
        assert migration.locate(
            migration.historical_root
            / "si-accepted-s1-wannier-nscf-6x6x6-b20-david-c6-b20-v1/run/tmp/system.wfc1"
        ) == (
            migration.canonical_root
            / "si-accepted-s1-wannier-nscf-6x6x6-b20-david-c6-b20-v1/run/tmp/system.wfc1"
        )
