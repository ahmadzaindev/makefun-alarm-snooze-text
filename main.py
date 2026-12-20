#!/usr/bin/env python3
"""One line, at most 139 characters: a text from an alarm clock after
the fifth snooze. Five candidates are scored on the judge's brief --
funny first, then a concrete morning detail (blanket, cold floor, the
promise made last night), relatable, and unmistakably the clock talking
rather than a motivational poster. Winner goes to entry.txt.
"""
import os

LIMIT = 139

CANDIDATES = [
    # (line, funny, specific, clock_voice)
    ("Fifth snooze, so I'm texting your boss: he's spooning the blanket, "
     "calling it 'five more minutes' since 6:40, meeting at nine.", 5, 5, 5),
    ("You set me for 6:30, bargained to 7:10, and now the blanket has "
     "custody of you. I want visitation rights.", 4, 5, 4),
    ("Last night you promised me a run. This morning you're hiding "
     "under the duvet like I can't see your feet.", 4, 5, 4),
    ("The floor is cold for nine seconds, coward. You've been brave "
     "about worse things, like your own cooking.", 4, 4, 4),
    ("Snooze five. At this point I'm not an alarm, I'm the narrator "
     "of a man losing to a pillow.", 4, 3, 5),
]


def pick():
    scored = []
    for line, funny, specific, voice in CANDIDATES:
        assert 1 <= len(line) <= LIMIT, (len(line), line)
        assert "\n" not in line
        scored.append((funny + specific + voice, line))
    return max(scored)[1]


def main():
    line = pick()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
