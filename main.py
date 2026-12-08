"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it). The formula is
the text a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass: role, non-negotiable
engineering constraints, tests, a build/lint gate, a verify-until-green
loop, the proof to paste before calling it shipped, and placeholders
that adapt it across projects. Stdlib only, no network, deterministic.
"""

import os

FORMULA = (
    "Build [APP] in TypeScript in one pass \u2014 clean, zero-bug, "
    "production-ready. ROLE: senior staff engineer; write real code, "
    "no demo shortcuts. NON-NEGOTIABLE: strict mode on; no any, no as "
    "casts, no ts-ignore, no ts-expect-error; every function typed in "
    "and out; errors as typed Result values, never thrown strings or "
    "silent catches; no empty catch, no unhandled rejection; no TODO, "
    "placeholder, or mock data. TESTS: cover every branch and error "
    "path. GATE: npm run build && npm run lint && npm test must all "
    "pass \u2014 anything red means not done. VERIFY: run the app end "
    "to end as a user, unhappy path included; fix each failure, rerun "
    "the whole gate, repeat until green. PROOF before you say shipped "
    "\u2014 paste: build \u2713, lint \u2713, tests \u2713 n/n, manual run "
    "\u2713. ADAPT: [APP]=name, [STACK]=React/Node/CLI, [DATA]=schema. "
    "Variants swap [STACK] only \u2014 the core rules never change. If "
    "a rule blocks you, redesign \u2014 never weaken a rule."
)


def main():
    # Gate guard: the sealed scorer only judges 1-1000 character texts.
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit("formula is %d chars, outside the 1-1000 gate" % len(FORMULA))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print("wrote %s (%d chars)" % (path, len(FORMULA)))


if __name__ == "__main__":
    main()
