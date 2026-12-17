"""Explain your job to grandma in one line.

Twelve candidates were drafted; predictable punchlines (thinking sand,
fast parrot, information plumber) were culled. The winner keeps the
third-thought twist: debugging as marriage counseling, with the
surprise word saved for the very end.
"""

CANDIDATES = [
    "Grandma, I teach computers to think, then fix them when they think wrong.",
    "Grandma, I write instructions for a machine that follows every mistake exactly, which is why you never let Grandpa cook from memory.",
    "Grandma, I argue with a computer until it does what I meant instead of what I said \u2014 basically marriage counseling, except the stubborn husband is made of electricity and never brings flowers.",
    "Grandma, my job is teaching sand to think, then apologizing to strangers when the sand answers wrong in public.",
    "Grandma, I fix invisible machines for people who only notice them when they stop working, like Grandpa's hearing aid with error codes.",
    "Grandma, I get paid to find why the invisible shop closed, then knock on doors inside the walls until the lights behave.",
    "Grandma, I spend all day telling a very fast parrot what to say, then spend all night teaching it what not to say.",
    "Grandma, I translate human wishes into computer language, and the computer replies like a toddler with a law degree.",
    "Grandma, I build tiny roads inside a glowing box so strangers can visit shops that do not exist and buy things that do.",
    "Grandma, I am a plumber for information: when the pipes burst, everyone calls me, and nobody asks how water works.",
    "Grandma, I teach a machine to read a million letters a minute, then beg it not to believe the rude ones.",
    "Grandma, my job is losing arguments to a box I built, in a language I invented, about rules I wrote myself.",
]


def pick() -> str:
    # Prefer the candidate with a concrete domestic analogy and a
    # surprise final word, while using most of the 200-char allowance.
    scored = []
    for line in CANDIDATES:
        if not 1 <= len(line) <= 200:
            continue  # the gate rejects anything outside 1-200 chars
        score = 0
        if "marriage counseling" in line:
            score += 3
        if line.rstrip(".").endswith("flowers"):
            score += 2
        if 150 <= len(line) <= 200:
            score += 1
        # Tie-break toward the fuller line: more substance, same joke.
        scored.append((score, len(line), line))
    return max(scored)[2]


def main() -> None:
    import os

    line = pick().strip()
    assert line and 1 <= len(line) <= 200, len(line)
    assert "\n" not in line, "one line means one line"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
