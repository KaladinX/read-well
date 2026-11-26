#!/usr/bin/env python3
"""Controlled variation roller for Read Well.

Breaks mechanical rule-obedience by randomly relaxing 1-2 surface habits or
suggesting a register-appropriate rhetorical move, while keeping the core floor
intact. Zero external dependencies.
"""

from __future__ import annotations

import argparse
import random
import sys

FLOOR_NOTE = (
    "Fixed floor (never dropped): clarity, honesty, facts outrank style, "
    "no clickbait hooks, no invented lived experience, no AI/corporate filler. "
    "Treat any liberty below as permission, not a stunt; never force or announce it."
)

SURFACE_LIBERTIES: list[tuple[str, str]] = [
    (
        "Longer sentences",
        "Relax short-sentence economy where a complex thought deserves room. "
        "Let one or two sentences build across clauses before landing.",
    ),
    (
        "Intentional passive voice",
        "Relax active-only when the person or thing acted upon is the true subject "
        "and naming the actor would distract.",
    ),
    (
        "Unrushed aside",
        "Relax strict trimming enough to keep one brief aside, texture, or "
        "qualification that slows the reader down to think.",
    ),
    (
        "Deliberate em dash",
        "Relax the em-dash ban for one or two genuine turns of thought, "
        "placed by ear rather than habit.",
    ),
    (
        "Sharp negative framing",
        "Relax positive-over-negative where saying plainly what a thing is not "
        "carves a cleaner boundary than naming what it is.",
    ),
]

ESSAY_MOVES: list[tuple[str, str]] = [
    (
        "Begin in the thing itself",
        "Skip the throat-clearing and the clever hook. Open inside a concrete "
        "observation, problem, or scene and let the idea emerge from it.",
    ),
    (
        "One periodic sentence",
        "Build one longer sentence whose main verb or turn arrives near the end, "
        "so the reader feels the thought gather weight.",
    ),
    (
        "Split a blurred concept",
        "Separate two things people routinely lump together (like clarity and "
        "simplification) and let that distinction carry the piece.",
    ),
    (
        "Go one step past the obvious",
        "Push beyond the first-order takeaway. Ask what breaks if you actually "
        "live by the claim, or what the virtue costs.",
    ),
    (
        "Answer the strongest objection first",
        "State the best case against your position fairly before turning to your "
        "own claim; let genuine tension replace strawmen.",
    ),
    (
        "Place two things side by side",
        "Illuminate the point by contrasting two concrete cases, resisting the "
        "'It's not X; it's Y' slogan template.",
    ),
    (
        "One earned image",
        "Anchor an abstract claim in a single fresh, physical image or analogy "
        "(never a worn metaphor) and trust the reader without over-explaining it.",
    ),
    (
        "Quiet ending",
        "Close on an implication, a tension worth sitting with, or a plain image "
        "that deepens after the page ends. No summary, no rallying cry.",
    ),
    (
        "Table-side cadence",
        "Write with the rhythm of one serious person speaking to an equal across "
        "a table: direct, unhurried, and willing to pause or qualify honestly.",
    ),
]

TECH_MOVES: list[tuple[str, str]] = [
    (
        "Lead with the failure mode",
        "Open with what actually breaks or goes wrong before naming the mechanism, "
        "abstraction, or fix.",
    ),
    (
        "Example before rule",
        "Show one concrete command, payload, or scenario first, then state the "
        "general rule in a single plain sentence.",
    ),
    (
        "Name the tradeoff plainly",
        "State what the design gives up right alongside what it buys; skip "
        "salesmanship and false certainty.",
    ),
    (
        "Spoken pairing aside",
        "Keep one brief, candid side note a senior engineer would actually say "
        "aloud while pairing, if it prevents a real mistake.",
    ),
    (
        "Sharp boundary",
        "State explicitly when NOT to use the tool or pattern; clear limits teach "
        "more than broad praise.",
    ),
]

MEMO_MOVES: list[tuple[str, str]] = [
    (
        "Decision first, reasons second",
        "Put the recommendation, ask, or conclusion in the first sentence; let "
        "the supporting facts follow in order of weight.",
    ),
    (
        "Name the open risk",
        "Give one direct sentence to what could still go wrong or what remains "
        "unverified, without hedging the decision itself.",
    ),
    (
        "Table-side cadence",
        "Write like one colleague talking straight across a table: no warm-up "
        "pleasantries, no corporate cushions, no manufactured urgency.",
    ),
    (
        "Contrast two concrete paths",
        "Lay out the real choice by showing what happens under each option, "
        "keeping numbers and dates plain.",
    ),
]

REGISTER_DECKS: dict[str, list[tuple[str, str]]] = {
    "general": ESSAY_MOVES,
    "essay": ESSAY_MOVES,
    "tech": TECH_MOVES,
    "memo": MEMO_MOVES,
}

EDIT_MOVES: list[tuple[str, str]] = [
    (
        "Preserve natural cadence",
        "During Pass 2 and Pass 3, leave one or two slightly imperfect, spoken "
        "turns intact if they sound genuinely human and clear.",
    ),
    (
        "Protect long sentences that work",
        "Do not chop a long sentence simply for being long. Only cut when a clause "
        "loses its footing or adds nothing.",
    ),
    (
        "Hunt hooks first",
        "Pay extra attention to engagement-bait openings, manufactured suspense, "
        "and tidy punchline endings; replace them with plain substance.",
    ),
    (
        "Check for missing tension",
        "Flag any paragraph that states an obvious conclusion without testing it "
        "against a concrete case or counterexample.",
    ),
]


def roll_draft(rng: random.Random, register: str = "general") -> str:
    bucket = rng.random()
    lines = [f"Read Well: variation roll (draft, register={register})"]

    if bucket < 0.30:
        lines.append("Mode: Standard")
        lines.append(
            "- Follow the full standard cleanly. Let structure and clarity carry the piece."
        )
    elif bucket < 0.65:
        count = 1 if rng.random() < 0.65 else 2
        picks = rng.sample(SURFACE_LIBERTIES, k=count)
        lines.append(
            f"Mode: Relaxed surface ({count} {'liberty' if count == 1 else 'liberties'})"
        )
        for title, desc in picks:
            lines.append(f"- {title}: {desc}")
    else:
        deck = REGISTER_DECKS[register]
        title, desc = rng.choice(deck)
        label = (
            "Controlled variation (progymnasmata move)"
            if register in ("general", "essay")
            else f"Controlled variation ({register} move)"
        )
        lines.append(f"Mode: {label}")
        lines.append(f"- {title}: {desc}")

    lines.append(FLOOR_NOTE)
    return "\n".join(lines)


def roll_edit(rng: random.Random) -> str:
    lines = ["Read Well: variation roll (edit)"]
    if rng.random() < 0.50:
        lines.append("Mode: Standard four-pass edit")
        lines.append("- Run all four passes cleanly; leave strong sentences untouched.")
    else:
        title, desc = rng.choice(EDIT_MOVES)
        lines.append("Mode: Editorial bias")
        lines.append(f"- {title}: {desc}")
    lines.append(FLOOR_NOTE)
    return "\n".join(lines)


def list_deck() -> str:
    sections = [
        ("Surface liberties (all draft registers):", SURFACE_LIBERTIES),
        ("Essay / general moves (--register essay):", ESSAY_MOVES),
        ("Technical moves (--register tech):", TECH_MOVES),
        ("Memo / email moves (--register memo):", MEMO_MOVES),
        ("Editorial biases (--mode edit):", EDIT_MOVES),
    ]
    out: list[str] = []
    for header, items in sections:
        if out:
            out.append("")
        out.append(header)
        for title, desc in items:
            out.append(f"  - {title}: {desc}")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Roll a controlled stylistic variation for Read Well."
    )
    parser.add_argument(
        "--mode",
        choices=("draft", "edit"),
        default="draft",
        help="Drafting variation (default) or editing bias.",
    )
    parser.add_argument(
        "--register",
        choices=("general", "essay", "tech", "memo"),
        default="general",
        help="Target register for draft mode (default: general).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional integer seed for reproducible testing.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Print all available liberties and moves and exit.",
    )
    args = parser.parse_args(argv)

    if args.list:
        print(list_deck())
        return 0

    rng: random.Random = (
        random.Random(args.seed) if args.seed is not None else random.SystemRandom()
    )
    print(
        roll_draft(rng, register=args.register)
        if args.mode == "draft"
        else roll_edit(rng)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
