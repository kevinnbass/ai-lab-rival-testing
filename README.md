# Rival testing: which AI labs should test each other

If a government made AI labs test each other's models, which rival would look hardest at each lab, and which would go easy? Facts are as of December 23, 2026.

## A first proposal

![Who should test whom? A first proposal: arrows from tester to tested among eight AI labs and three outsiders](figure/proposal.png)

One of 42 line-ups that tie for the top score. `figure/build_proposal.py` draws it from the same data as the detailed card below. The EU ordered Meta in June 2026 to reopen WhatsApp to rival assistants. Musk's suit against Microsoft was lost at trial.

## The two detailed cards

![Who should test whom](figure/card1.png)
![Pairs that money spoils](figure/card2.png)

## The money map on its own

[Money gets in the way in 10 of the 28 pairs among the eight labs. Anthropic is in five of them](money_ties_among_the_eight_ai_labs/). One card, the ten ties with the words and the address of each source, the 28 pairs, the rule, a script that counts them again, and what it does not show. It does not say who should test whom.

## What is here
- `METHOD.md`: the rules, scores and cut-offs, with every later change dated. Version 1.0, frozen before collection, is in `data/`.
- `data/facts.tsv`: 888 facts, each with its quotation, address, date, grade (A filing or official document, B the company's own statement, C press with a named source or its own reporting, D press citing unnamed people) and the sha256 of the page as saved. Saved pages are not republished. Three facts from two draft papers marked not for quotation are left out; no score or printed statement uses them.
- `data/scores.tsv`: every score with its range and fact ids. `data/pairs.tsv`: the verdict on each ordered pair. `data/assignment.tsv`: the answer drawn, one of 42 that tie for the top score. `data/ties.json`: the 11 seats that are the same in all of them. `data/assignment_*.tsv` and `data/tests/`: the stress tests.
- `scoring/`: two blind second scorings. `check/`: verdicts of the independent checks. The first one found errors that were then corrected (METHOD.md 1.3).
- `figure/`, `page/`: the two cards and a page with every pairing. `figure/claims.tsv` lists each printed statement and its facts.

## Reproduce
Python 3.10 or later, no packages. Chrome is needed only for the PNG files.

    python3 scripts/score.py          # first scorer's scores
    python3 scripts/compare.py        # merge the three scorers
    python3 scripts/test_solve.py     # check the solver against brute force
    bash scripts/run_all.sh           # the answer and the stress tests
    python3 scripts/ties.py           # which seats are the same in every equally good answer
    python3 figure/build.py && python3 figure/build_page.py
    bash figure/render.sh card1 1600 1980 && bash figure/render.sh card2 1600 1900

## Limits
- The author and all scorers and checkers are Claude models, made by Anthropic, one of the labs scored.
- One rule was changed after results were seen (METHOD.md 1.4). `data/assignment_oldrule4.tsv` is the answer without that change.
- Several stakes and contracts are undisclosed; those scores carry a range.
- No study tests AI labs as inspectors. The rules borrow from research on auditors.

## License
[Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0) covers this repository: cards, page, tables, method and scripts. Copy, change and reuse them, also commercially, if you credit Kevin Bass, link to this repository and say what you changed.

Not covered: the quotations in the fact tables, which belong to their publishers, and the fonts Inter and Newsreader, which are under the SIL Open Font License (files beside them).
