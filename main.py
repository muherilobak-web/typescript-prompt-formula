#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula for building a clean, bug-free
TypeScript application in a single pass to entry.txt in the output
directory given by the MAKEFUN_OUTPUT_DIR environment variable.
Deterministic, no network, no clock, no randomness, no dependencies.
"""

import os
import sys

FORMULA = """You are a senior TypeScript engineer. Build this production app in one pass - no revisions.
PROJECT: <name> | FEATURES: <one-line description> | STACK: <framework, runtime, deps>
NON-NEGOTIABLES: strict mode on; no any, no ts-ignore/ts-expect-error, no unchecked casts. Validate inputs at every boundary. Parse external data with a schema. Never swallow an error: every failure surfaces a clear message and a safe fallback. Every behavior gets a test before you call it done. Ship no TODOs, stubs, or dead code. Keep functions small, pure, and typed end to end. Build and lint must pass clean before you stop.
VERIFY: run tests, build, and lint; read the output yourself; fix every failure; repeat the full suite until green. Only then say done.
PROOF BEFORE DONE: paste commands with results; files changed; tests passed.
THROWAWAY SCRIPTS: tests optional; apps always tested. EXISTING CODEBASES: follow its conventions and stack; touch only what the feature needs."""


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    data = FORMULA.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
