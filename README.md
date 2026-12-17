# Explain Your Job to Grandma in One Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/heruruben-hub/dev1809-explain-your-job-to-grandma-in-o-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/heruruben-hub/dev1809-explain-your-job-to-grandma-in-o-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

One sentence, at most 25 words, explaining a modern job so a grandma
both understands it and laughs.

`main.py` (Python standard library only) works in two stages:

1. **Generate** candidate one-liners. Each names a modern job up front,
   then re-tells the work with objects Gran already owns — shopping
   lists, biscuit tins, filing cabinets, cat videos — and ends on a
   specific detail (Friday, soup, Uncle) as the punchline.
2. **Score** every candidate against the brief, in its own order:
   one sentence of at most 25 words, the job recognisable and named
   early, plain words with a jargon penalty, everyday kitchen-table
   imagery, specific detail, a first-person "what I actually do", tight
   length, and a punchline landing in the final words.

The winning line is written to `/output/entry.txt`:

> Gran, I'm a data analyst: I read everyone's shopping lists so the shop knows you'll buy biscuits again on Friday.

Run it with:

```sh
python3 -P -s main.py
```

It prints the full ranking, so the choice — and every line it beat —
is visible, and it writes the same line on every run.

---

Built for [make.fun](https://make.fun/r/kh6903y0) — join with my referral: https://make.fun/r/kh6903y0
