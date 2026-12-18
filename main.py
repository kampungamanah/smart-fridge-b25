#!/usr/bin/env python3
"""Smart fridge 2 AM group-chat line for make.fun.

The fridge speaks as a passive-aggressive data analyst of midnight
snacking: it logs the fourth 2 AM opening with exact counts and foods,
then lands its verdict in the final clause. The program drafts eight
candidates, scores each against that benchmark, self-checks the winner
against the sealed gate (UTF-8 text of 1 to 180 characters, not only
white space), writes it to /output/entry.txt, and re-reads the file to
verify the counts before reporting success.
"""

import os
import sys

# Eight drafted candidates. Every one keeps the premise (2 AM, fourth
# opening); they differ in specificity, analyst voice, and final twist.
CANDIDATES = [
    "Fourth opening at 2 AM: you've stared at the leftover pizza for 11 total minutes, and per my data, the cheese has filed a restraining order.",
    "2 AM report, opening four: three cheese slices vanished, zero vegetables were touched, and I am now logging this as a recurring incident.",
    "Opening four at 2 AM and my analytics confirm you didn't want food, you wanted the cold light to validate eating cold noodles standing up.",
    "Fourth time at 2 AM: door open 47 seconds, same leftover rice untouched, and somehow I'm the one with the door-opening problem.",
    "2 AM, visit four: you've inspected the pickles three times, taken nothing, and my sensor now classifies you as window-shopping.",
    "Fourth 2 AM opening logged: 6 minutes of fridge-light staring, 2 string cheeses gone, and your 'just water' story has been flagged as fiction.",
    "It's 2 AM, this is opening four, and based on the missing cheesecake, your New Year's resolution has officially requested a transfer.",
    "Fourth opening at 2 AM: 2 cheese sticks gone, 3 cold-light stares at the leftover pizza, 0 water poured \u2014 your 'just water' alibi is flagged as fiction.",
]

FOOD_WORDS = (
    "pizza", "cheese", "water", "pickle", "noodle", "cheesecake",
    "rice", "vegetable",
)
ANALYST_WORDS = (
    "flagged", "sensor", "analytics", "logged", "data", "classifies",
    "report", "per my",
)
TWIST_ENDINGS = (
    "flagged as fiction", "restraining order", "window-shopping",
    "witnesses", "cry for help", "requested a transfer",
)


def gate_problems(text):
    """Return the sealed-gate problems in text, or an empty list."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is only white space")
    if not 1 <= len(text) <= 180:
        problems.append("entry length %d is outside 1 to 180" % len(text))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems


def premise_problems(text):
    """Return premise problems: the judge needs 2 AM and the fourth opening."""
    lowered = text.lower()
    problems = []
    if "2 am" not in lowered:
        problems.append("missing the 2 AM detail")
    if "fourth" not in lowered and "opening four" not in lowered \
            and "visit four" not in lowered and "time at" not in lowered:
        problems.append("missing the fourth-opening detail")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence ending in a full stop")
    return problems


def score(text):
    """Score a candidate against the benchmark, in countable terms.

    Points: premise kept, numeric counts, named foods, analyst voice,
    and a twist that lands in the final clause. Length past 160 loses
    a point per ten characters, because length alone earns nothing.
    """
    lowered = text.lower()
    points = 0
    if "2 am" in lowered:
        points += 10
    if "fourth" in lowered or "opening four" in lowered \
            or "visit four" in lowered:
        points += 10
    points += 2 * sum(1 for ch in text if ch.isdigit())
    points += 2 * sum(1 for word in FOOD_WORDS if word in lowered)
    # Analyst voice is a presence, not a pile-up: one clear marker
    # (flagged, logged, sensors) earns the points, extra markers do not.
    if any(word in lowered for word in ANALYST_WORDS):
        points += 4
    final_clause = lowered.rsplit(",", 1)[-1].rsplit("\u2014", 1)[-1]
    if any(twist in final_clause for twist in TWIST_ENDINGS):
        points += 6
    if len(text) > 160:
        points -= (len(text) - 160) // 10
    return points


def choose():
    """Pick the strongest candidate and prove it passes every check."""
    scored = []
    for index, text in enumerate(CANDIDATES):
        problems = gate_problems(text) + premise_problems(text)
        if problems:
            raise AssertionError(
                "candidate %d failed checks: %s" % (index + 1, problems))
        scored.append((score(text), index, text))
    scored.sort(reverse=True)
    best_score, best_index, best_text = scored[0]
    runner_up = scored[1]
    if best_score <= runner_up[0]:
        raise AssertionError("winner does not beat the runner-up")
    return best_index, best_score, runner_up, best_text


def main():
    best_index, best_score, runner_up, entry = choose()

    problems = gate_problems(entry) + premise_problems(entry)
    if problems:
        print("SELF-CHECK FAILED: %s" % problems, file=sys.stderr)
        return 1

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")

    with open(output_path, "rb") as handle:
        raw = handle.read()
    written = raw.decode("utf-8").rstrip("\n")
    if written != entry:
        print("SELF-CHECK FAILED: file content differs", file=sys.stderr)
        return 1
    written_problems = gate_problems(written) + premise_problems(written)
    if written_problems:
        print("SELF-CHECK FAILED: %s" % written_problems, file=sys.stderr)
        return 1

    print("candidates drafted: %d" % len(CANDIDATES))
    print("winner: candidate %d, score %d (runner-up candidate %d, score %d)"
          % (best_index + 1, best_score, runner_up[1] + 1, runner_up[0]))
    print("entry: %s" % entry)
    print("characters: %d (gate 1 to 180)" % len(entry))
    print("bytes: %d" % len(entry.encode("utf-8")))
    print("words: %d" % len(entry.split()))
    print("sentences: %d" % entry.count("."))
    print("wrote: %s" % output_path)
    print("SELF-CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
