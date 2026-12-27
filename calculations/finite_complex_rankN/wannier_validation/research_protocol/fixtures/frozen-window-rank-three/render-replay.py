"""Render one Lean replay from the exact, digest-pinned Stage 2 JSON fixture."""

import json
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from typing import TypedDict, cast

_FIXTURE_SHA256 = "10925dfe6b58e9b1482bfc8463dffee5c46080fab89575a952aae86c12dd8852"
_FORMAL_REVISION = "cab1641f4295c5dfad03cbe69fbc662005311946"


class _Coordinates(TypedDict):
    ambient_basis: list[str]
    basis_metric: str
    index_origin: int
    window_columns: list[int]
    retained_rank: int
    neighbor_comparison_maps: dict[str, str]


class _Projectors(TypedDict):
    entry_order: list[str]
    denominator: int
    unlisted_entries: str
    neighbor_u: list[list[int]]
    neighbor_v: list[list[int]]


class _Case(TypedDict):
    name: str
    weights: dict[str, str]
    compressed_eigenvalues_descending: list[str]
    cutoff_gap: str
    maximum_trace_score: str
    minimum_weighted_spillage: str
    outside_window_component_of_K_e1_along_e5: str
    opposite_cutoff_line_trace_score: str
    opposite_cutoff_line_projector_squared_frobenius_difference: str


class _Fixture(TypedDict):
    status: str
    coordinates: _Coordinates
    neighbor_projectors: _Projectors
    cases: list[_Case]


def _rational(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator} / {value.denominator}"


def _projector(name: str, entries: list[list[int]], denominator: int) -> str:
    dense: dict[tuple[int, int], tuple[int, int]] = {}
    for row, col, real, imag in entries:
        if not (0 <= row < 5 and 0 <= col < 5) or (row, col) in dense:
            raise ValueError(f"invalid or repeated index in {name}")
        dense[row, col] = (real, imag)
    rows = []
    for row in range(5):
        terms = []
        for col in range(5):
            real, imag = dense.get((row, col), (0, 0))
            terms.append(
                f"q ({_rational(Fraction(real, denominator))}) ({_rational(Fraction(imag, denominator))})"
            )
        rows.append(", ".join(terms))
    return (
        f"private def {name} : Matrix (Fin 5) (Fin 5) Exact := !![\n  "
        + ";\n  ".join(rows)
        + "]"
    )


def _case(case: _Case) -> str:
    scores = [
        _rational(Fraction(value))
        for value in case["compressed_eigenvalues_descending"]
    ]
    fields = {
        "weightU": case["weights"]["neighbor_u"],
        "weightV": case["weights"]["neighbor_v"],
        "cutoffGap": case["cutoff_gap"],
        "maximumScore": case["maximum_trace_score"],
        "minimumSpillage": case["minimum_weighted_spillage"],
        "oppositeScore": case["opposite_cutoff_line_trace_score"],
        "oppositeDistanceSq": case[
            "opposite_cutoff_line_projector_squared_frobenius_difference"
        ],
        "outsideE1": case["outside_window_component_of_K_e1_along_e5"],
    }
    values = [
        f"  {name} := {_rational(Fraction(value))}" for name, value in fields.items()
    ]
    values.append(f"  spectrum := ![{', '.join(scores)}]")
    return f"private def {case['name']} : Case where\n" + "\n".join(values)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="a new scratch Lean file")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    body = (directory / "fixture.json").read_bytes()
    if sha256(body).hexdigest() != _FIXTURE_SHA256:
        raise ValueError("fixture bytes do not match the replay pin")
    data = cast(_Fixture, json.loads(body))
    coordinates = data["coordinates"]
    if (
        data["status"] != "proposed_unexecuted"
        or coordinates["ambient_basis"] != ["e1", "e2", "e3", "e4", "e5"]
        or coordinates["basis_metric"] != "identity"
        or coordinates["index_origin"] != 0
        or coordinates["window_columns"] != [0, 1, 2, 3]
        or coordinates["retained_rank"] != 3
        or coordinates["neighbor_comparison_maps"]
        != {"neighbor_u": "identity", "neighbor_v": "identity"}
    ):
        raise ValueError("unsupported fixture coordinate convention")
    projectors = data["neighbor_projectors"]
    if (
        projectors["entry_order"]
        != ["row", "column", "real_numerator", "imaginary_numerator"]
        or projectors["unlisted_entries"] != "zero"
        or projectors["denominator"] <= 0
    ):
        raise ValueError("unsupported projector encoding")
    if [case["name"] for case in data["cases"]] != ["gapped", "tied_cutoff"]:
        raise ValueError("unsupported fixture cases")
    data_blocks = [
        _projector("neighborU", projectors["neighbor_u"], projectors["denominator"]),
        _projector("neighborV", projectors["neighbor_v"], projectors["denominator"]),
        *(_case(case) for case in data["cases"]),
    ]
    template = (directory / "Replay.lean.in").read_text(encoding="utf-8")
    if template.count("@DATA@") != 1:
        raise ValueError("expected one generated data block")
    with args.output.open("x", encoding="utf-8") as output:
        output.write(
            f"-- fixture.json SHA-256: {_FIXTURE_SHA256}\n-- Formal revision: {_FORMAL_REVISION}\n"
        )
        output.write(template.replace("@DATA@", "\n\n".join(data_blocks)))


if __name__ == "__main__":
    main()
