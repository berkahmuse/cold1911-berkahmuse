#!/usr/bin/env python3
"""Cold email formula: the expensive problem nobody names.
Pain-first, cost-anchored, one-word CTA. Fill {{...}}, delete the
subject lines you don't use, send. Works for any product/market.
"""
import os

ENTRY = """SUBJECTS (pick 1)
1. {{Company}}: {{pain}} costing ~{{$/mo}}?
2. {{Name}}, cut {{pain}} in {{X}} days?
3. Saw {{trigger}} — one fix for {{pain}}
4. How {{peer company}} cut {{pain}} {{result}}

Hi {{Name}} — saw {{trigger: hire/launch/post}} at {{Company}}. Most {{role}}s say {{pain}} eats {{cost: hrs/$/deals}} every {{week/month}}, yet nobody owns it.

We helped {{similar company}} cut that {{result: %/hrs/$}} in {{timeframe}} with {{product in 6 words}} — no {{hated thing: migration/headcount/long contract}}.

Reply "send" for a 1-page teardown for {{Company}}: where {{pain}} leaks, first fix, likely saving. No call needed.

— {{Your name}}, {{Your company}}
P.S. Not your patch? Name who owns {{pain}}; I'll close the loop.

FOLLOW-UP (day 3)
Subject: Re: {{same subject}}
{{Name}} — floating this up. If {{pain}} isn't costing ~{{$/mo}}, reply "no" and I'll drop it. If it is, reply "send" for the 1-pager. One word either way.
— {{Your name}}
"""


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
