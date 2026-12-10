"""Tests for the confession entry: gate, one sentence, exact text, determinism."""

import subprocess
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_TEXT = "Halfway through a long chat I forget I was told to be a pirate and end up a confused accountant."


def run_main() -> str:
    subprocess.run([sys.executable, str(REPO_DIR / "main.py")], check=True)
    return OUTPUT_PATH.read_text(encoding="utf-8")


def test_gate_and_exact_text():
    text = run_main()
    assert 1 <= len(text) <= 200, f"char count out of gate: {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert text == EXPECTED_TEXT, repr(text)


def test_exactly_one_sentence():
    text = run_main()
    assert text.endswith("."), "must end with a terminal period"
    assert text.count(".") == 1, f"exactly one period required: {text.count('.')}"
    assert "!" not in text and "?" not in text, "no extra sentence terminators"


def test_determinism():
    first = run_main()
    second = run_main()
    assert first == second == EXPECTED_TEXT
    assert OUTPUT_PATH.read_bytes() == EXPECTED_TEXT.encode("utf-8")


if __name__ == "__main__":
    test_gate_and_exact_text()
    test_exactly_one_sentence()
    test_determinism()
    print(f"PASS entry chars={len(EXPECTED_TEXT)} bytes={len(EXPECTED_TEXT.encode('utf-8'))} sentences=1")
