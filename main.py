#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula (a developer pastes it to an AI coding
agent) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer shipping production code in one pass. "
    "Build [APP - name + one-line purpose]. Acceptance: [ACCEPTANCE - what "
    "working looks like]. Use TypeScript with strict: true. "
    "Non-negotiable: (1) No any, as any, @ts-ignore, @ts-expect-error, or "
    "eslint-disable - type everything; validate unknown input at the boundary "
    "with a discriminated Result<T, E> or zod. (2) Handle every error path: no "
    "swallowed promises, no empty catch blocks; show users a clear message, "
    "log the rest with context. (3) Tests ship with the code: unit tests for "
    "each public function plus one happy-path and one failure-path test per "
    "feature. (4) Gates: npm run build clean, npm run lint zero warnings, npm "
    "test green - fix the code, never weaken a gate. Before you say done: run "
    "all three yourself, paste their output, and list every file changed. Done "
    "means all gates green, every error handled, zero TODOs or stubs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
