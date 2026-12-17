#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Two-stage builder:
  Stage 1 - generate candidate one-liners, each naming a modern job and
            translating it into an everyday, kitchen-table image.
  Stage 2 - score every candidate the way the brief asks a reader to:
            one sentence, at most 25 words, plain words, a relatable
            comparison, a specific funny detail, and the job still
            recognisable at the end.  The best line is written out.

Standard library only.  Deterministic: the same line every run.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

MAX_WORDS = 25
MAX_CHARS = 200  # the gate accepts 1..200 characters of UTF-8 text

# ---------------------------------------------------------------------------
# Stage 1: candidates.
# Each candidate names the job up front (so Gran knows what it is), then
# re-tells the work with objects she already owns: shopping lists, biscuit
# tins, filing cabinets, cat videos.  A specific detail (Friday, soup,
# Uncle) is the punchline; vague cleverness is left out on purpose.
# ---------------------------------------------------------------------------

CANDIDATES: tuple[str, ...] = (
    # Data analyst: prediction retold as reading everybody's shopping.
    # The second telling is tighter and lets the shop "know" things,
    # which is the surveillance joke a grandma already suspects.
    "Gran, I'm a data analyst: I read ten thousand shopping lists "
    "to tell the shop you'll buy biscuits again on Friday.",
    "Gran, I'm a data analyst: I read everyone's shopping lists "
    "so the shop knows you'll buy biscuits again on Friday.",
    "Gran, I'm a data analyst: I study spreadsheets all day to "
    "predict what customers might purchase next quarter.",
    # Cloud engineer: other people's computers, kept in the sky.
    "Gran, I'm a cloud engineer: I keep the company's filing "
    "cabinets in the sky and fetch folders whenever anyone loses one.",
    # Cybersecurity analyst: locks, plus the thing worth stealing.
    "Gran, I'm a cybersecurity analyst: I lock the company's doors, "
    "windows and biscuit tin before burglars who never leave home arrive.",
    # Prompt engineer: polite persistence with a robot.
    "Gran, I'm a prompt engineer: I talk very politely to a robot "
    "until it does the homework it swore was impossible.",
    # Content moderator: shielding Gran's viewing from the rest.
    "Gran, I'm a content moderator: I watch the internet's worst "
    "home movies all day so your cat videos stay nice.",
    # UX designer: buttons moved until family stops phoning.
    "Gran, I'm a UX designer: I move buttons on phone screens "
    "until even Uncle stops pressing the wrong one and calling me.",
    # Social media manager: company photos and public apologies.
    "Gran, I'm a social media manager: I post photos for a "
    "company and apologise to strangers who are angry about soup.",
    # Nurse practitioner: the doctor's queue, shortened.
    "Gran, I'm a nurse practitioner: I do most of the doctor's "
    "checks and prescriptions so you are not still waiting at teatime.",
    # DevOps engineer: keeping the shop open while rebuilding it.
    "Gran, I'm a DevOps engineer: I keep the shop open while "
    "rebuilding its shelves, till and front door underneath the customers.",
)

# Words Gran should never need explained.  Naming the job is fine; hiding
# behind its vocabulary is not.
JARGON: frozenset[str] = frozenset(
    {
        "spreadsheet", "spreadsheets", "quarter", "synergy", "leverage",
        "optimise", "optimize", "utilise", "utilize", "pipeline",
        "infrastructure", "deployment", "stakeholder", "stakeholders",
        "algorithm", "algorithms", "database", "server", "servers",
        "interface", "metrics", "analytics", "platform", "solution",
        "solutions", "ecosystem", "bandwidth", "deliverable",
    }
)

# Everyday images: the comparison should already live in her house.
EVERYDAY: frozenset[str] = frozenset(
    {
        "shopping", "biscuits", "biscuit", "tin", "kitchen", "soup",
        "teatime", "cat", "homework", "filing", "cabinets", "doors",
        "windows", "shelves", "till", "shop", "phone", "buttons",
        "photos", "lists", "folder", "folders",
    }
)

# Specifics land the joke; generalities merely describe.
SPECIFIC: frozenset[str] = frozenset(
    {
        "friday", "again", "ten", "thousand", "uncle", "soup",
        "impossible", "worst", "wrong", "never", "still",
        "everyone's", "knows",
    }
)

JOB_TITLES: tuple[str, ...] = (
    "data analyst", "cloud engineer", "cybersecurity analyst",
    "prompt engineer", "content moderator", "ux designer",
    "social media manager", "nurse practitioner", "devops engineer",
)


@dataclass(frozen=True)
class Scored:
    line: str
    score: float
    words: int
    reasons: tuple[str, ...]


def word_tokens(line: str) -> list[str]:
    return re.findall(r"[A-Za-z']+", line.lower())


def is_one_sentence(line: str) -> bool:
    """One sentence: a single terminal full stop, no abbreviations."""
    stripped = line.strip()
    return (
        stripped.endswith(".")
        and stripped.count(".") == 1
        and "!" not in stripped
        and "?" not in stripped
        and "\n" not in stripped
    )


# ---------------------------------------------------------------------------
# Stage 2: scoring.  Hard rules first (the brief's limits), then the
# qualities in the brief's own order: clarity for Gran, a laugh that
# lands on one read, relatability, freshness, economy.
# ---------------------------------------------------------------------------

def score(line: str) -> Scored | None:
    words = word_tokens(line)
    if not is_one_sentence(line):
        return None
    if not (1 <= len(words) <= MAX_WORDS):
        return None
    if not (1 <= len(line) <= MAX_CHARS):
        return None

    lowered = line.lower()
    reasons: list[str] = []
    points = 0.0

    # The job must be recognisable, and early enough to frame the joke.
    for title in JOB_TITLES:
        if title in lowered:
            points += 4.0
            reasons.append(f"job named: {title}")
            if lowered.index(title) < 24:
                points += 1.0
                reasons.append("job named early")
            break
    else:
        return None  # a clever phrase hiding the job earns nothing

    # Speaking to Gran herself keeps it a family explanation, not a CV.
    if lowered.startswith("gran,"):
        points += 1.5
        reasons.append("addressed to Gran")

    everyday_hits = sorted(set(words) & EVERYDAY)
    points += 1.2 * len(everyday_hits)
    if everyday_hits:
        reasons.append(f"everyday images: {', '.join(everyday_hits)}")

    specific_hits = sorted(set(words) & SPECIFIC)
    points += 0.9 * len(specific_hits)
    if specific_hits:
        reasons.append(f"specific detail: {', '.join(specific_hits)}")

    jargon_hits = sorted(set(words) & JARGON)
    points -= 2.5 * len(jargon_hits)
    if jargon_hits:
        reasons.append(f"jargon penalty: {', '.join(jargon_hits)}")

    # A first-person verb after the colon tells her what the person
    # actually does all day, rather than what the job is called.
    if ": i " in lowered:
        points += 2.0
        reasons.append("says what I actually do")

    # Economy: reward a line that ends before it starts explaining
    # itself.  The sweet spot is roughly 16-22 words.
    if 16 <= len(words) <= 22:
        points += 1.5
        reasons.append("tight length")
    elif len(words) > 22:
        points -= 0.4 * (len(words) - 22)
        reasons.append("running long")

    # A punchline at the very end beats one buried mid-sentence:
    # check whether a specific or everyday word sits in the last
    # four words, where the laugh should land.
    tail = set(words[-4:])
    if tail & (SPECIFIC | EVERYDAY):
        points += 1.5
        reasons.append("punchline lands at the end")

    return Scored(line=line, score=round(points, 3),
                  words=len(words), reasons=tuple(reasons))


def rank(candidates: tuple[str, ...] = CANDIDATES) -> list[Scored]:
    scored = [s for s in (score(c) for c in candidates) if s is not None]
    if not scored:
        raise ValueError("no candidate passed the one-sentence rules")
    # Highest score first; ties go to the shorter line, then to the
    # earlier candidate, so the choice is stable across runs.
    return sorted(scored, key=lambda s: (-s.score, len(s.line), s.line))


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally if the
    directory cannot be created (e.g. running on a laptop)."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        if os.access(primary.parent, os.W_OK):
            return primary
    except OSError:
        pass
    fallback = Path("output/entry.txt")
    fallback.parent.mkdir(parents=True, exist_ok=True)
    return fallback


def main() -> None:
    ranked = rank()
    winner = ranked[0]
    path = output_path()
    path.write_text(winner.line + "\n", encoding="utf-8")
    print(f"wrote {path}: {winner.line}")
    print(f"words={winner.words} chars={len(winner.line)} "
          f"score={winner.score}")
    for entry in ranked:
        print(f"  {entry.score:6.2f}  {entry.words:2d}w  {entry.line}")


if __name__ == "__main__":
    main()
