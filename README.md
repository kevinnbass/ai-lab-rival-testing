# Rival testing: which AI labs should test each other

If a government made AI labs test each other's models, which rival would look hardest at each lab, and which would go easy? Facts are as of December 24, 2026 (the first proposal: December 23).

## A first proposal

![Who should test whom? A first proposal: arrows from tester to tested among eight AI labs and three outsiders](figure/proposal.png)

One of 42 line-ups that tie for the top score. `figure/build_proposal.py` draws it from the same data as the detailed card below. The EU ordered Meta in June 2026 to reopen WhatsApp to rival assistants. Musk's suit against Microsoft was lost at trial.

## Every Western lab that passes one entry test

![Two testers for each of fifteen Western labs, with substitutes and the labs money rules out](figure/all_west_dec25.png)

Fifteen American, Canadian and European labs, all placed at once. In: a general language model of its own, a new one within a year, and a top-twelve place on the Artificial Analysis index or about $1 billion a year for AI. 10 of the 16 pairings of the first proposal are kept, the most any top-scoring line-up can keep. 10 of the 30 seats are the same in every top-scoring line-up; the pale ones could go to another lab. For closed models it shows motive, not permission: the maker may have to agree.

## The same map with the Chinese labs

![Two testers for each of 33 labs, Chinese labs included, with substitutes and the labs money rules out](figure/all_full_dec25.png)

An option, solved again from scratch with the 18 Chinese labs that pass the same test. Money rules out 1 of the 270 pairings between Western and Chinese labs, 18 of the 105 among Western labs and 7 of the 153 among Chinese ones. For closed models it shows who has the motive to look hard, not what terms and law allow today.

The same line-up as two cards that fit a screen: [who tests the 15 Western labs](figure/all_full_1of2_dec25.png), [who tests the 18 Chinese labs](figure/all_full_2of2_dec25.png).

## Earlier versions of these two maps

- Dec. 24: [Western labs](figure/all_west.png), [with the Chinese labs](figure/all_full.png). Replaced because some labs had been searched harder than others and one prospectus read less strictly than another. Every lab was then put to the same six questions, which added testers and lawsuits and changed both maps (METHOD.md 2.9 to 2.15).
- Dec. 23: [twelve labs](figure/wide_west.png), [22 labs](figure/wide_full.png). Solved before all investor lists and all filings were searched (METHOD.md 2.2 to 2.6).

## The two detailed cards

![Who should test whom](figure/card1.png)
![Pairs that money spoils](figure/card2.png)

## The money map on its own

[Money gets in the way in 10 of the 28 pairs among the eight labs. Anthropic is in five of them](money_ties_among_the_eight_ai_labs/). One card, the ten ties with the words and the address of each source, the 28 pairs, the rule, a script that counts them again, and what it does not show. It does not say who should test whom.

## What is here
- `METHOD.md`: the rules, scores and cut-offs, with every later change dated. Version 1.0, frozen before collection, is in `data/`.
- `data/facts.tsv`: 3,825 facts, each with its quotation, address, date, grade (A filing or official document, B the company's own statement, C press with a named source or its own reporting, D press citing unnamed people) and the sha256 of the page as saved. Saved pages are not republished. Three facts from two draft papers marked not for quotation are left out; no score or printed statement uses them.
- `data/scores.tsv`: every score with its range and fact ids. `data/pairs.tsv`: the verdict on each ordered pair. `data/assignment.tsv`: the answer drawn, one of 42 that tie for the top score. `data/ties.json`: the 11 seats that are the same in all of them. `data/assignment_*.tsv` and `data/tests/`: the stress tests.
- `data/all/`: the two comprehensive maps. `scores.tsv`, `labs.tsv`, then for each version (`west`, `full`, and `tested` with the Chinese labs tested but not testing) its pairs, seats and run record, and eight stress tests for the first two. `scores_b7.tsv`, `_b8`, `_b9` hold the added pairs as one blind scorer of each group alone scored them. `data/all_corrections.tsv`, `data/all_corrections2.tsv`: scores corrected by hand, each with its reason (the second file, 30 rows, after the last blind scoring); three more, on needs for Nvidia, are explained in METHOD.md 1.10 and 1.11. `data/all_joint_wave7.json`: which scores the last three blind scorers replaced.
- `data/wide/`: the earlier maps of twelve and 22 labs. `scores.tsv`, `labs.tsv`, then for each version (`full` with the Chinese labs, `west` without, `tested` with the Chinese labs tested but not testing) its pairs, seats, run record and six stress tests. `leaders.json`: who tests OpenAI, Google and Anthropic in every top-scoring line-up.
- `scoring/`: blind second scorings, two for each round (b1 and b2 the first map, b3 and b4 the Chinese labs, b5 and b6 the corrections), then three for each group of added labs (b7 to b9, b10 to b12), then three for everything the search of all 33 labs questioned (b13 to b15, each in four parts). `check/`: verdicts of the independent checks. Each round found errors that were then corrected (METHOD.md 1.3, 1.9, 1.11, 1.12, 2.5, 2.6, 2.8 to 2.15). After the maps of Dec. 24 were published, one more reader found evidence read unevenly (c15); every lab was then searched again and both maps solved again. The last checks are c17 (scores), c18A (solution), c18B (page), c18C and c18D (drawings and words), c18E (corrected words) c19 (the last changes), and c21 and c22 (the 33-lab map as two cards); page_c20_p1 to p5 are readings of the page in five parts.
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

The wide maps need SciPy, for its integer-programming solver.

    python3 scripts/score_wide.py && python3 scripts/compare_wide.py
    python3 scripts/test_flow.py      # the faster solver against the first one
    bash scripts/run_wide.sh          # three maps, six stress tests each
    python3 scripts/leaders.py && python3 scripts/wide_stats.py
    python3 figure/wide_text.py && python3 figure/build_wide.py full && python3 figure/build_wide.py west
    bash figure/render.sh wide_full 1600 2098 && bash figure/render.sh wide_west 1600 1453

The two comprehensive maps:

    bash scripts/build_scores.sh      # merge the blind scorers, app stores, corrections
    bash scripts/run_comprehensive.sh data/all west && bash scripts/run_comprehensive.sh data/all full
    python3 scripts/leaders.py data/all && python3 scripts/wide_stats.py data/all
    python3 figure/all_text.py && python3 figure/build_wide.py west data/all all_west_dec25 && python3 figure/build_wide.py full data/all all_full_dec25
    python3 figure/build_wide.py full data/all all_full_1of2_dec25 west && python3 figure/build_wide.py full data/all all_full_2of2_dec25 china

## Limits
- The author and all scorers and checkers are Claude models, made by Anthropic, one of the labs scored.
- Anthropic has publicly accused seven of the 18 Chinese labs of copying its models. The scores count that as a feud, never as proof. It raises Anthropic's rank as a tester of those seven, and theirs as testers of Anthropic. Without that feud another line-up with the Chinese labs would lead the one drawn by 1.5 points. `data/all/close_calls.tsv` has this and the other main close calls, read the other way.
- Money ties of private companies, Chinese ones above all, are often undisclosed.
- One rule was changed after results were seen (METHOD.md 1.4). `data/assignment_oldrule4.tsv` is the answer without that change.
- Several stakes and contracts are undisclosed; those scores carry a range.
- A lab whose own filing names Apple's or Google's app store or phone system as a dependence gets a 2, not a 3. Read as 3, money would rule out 22 of the 105 Western pairings, not 18, one of them Anthropic's, and 6 of the 270 between Western and Chinese labs, not 1. Both line-ups drawn would still have the top score (METHOD.md 2.6 and 2.15).
- The bar for testers is low, two points of three. Only OpenAI, Anthropic, Google, Meta, Thinking Machines and Reflection clear it beyond doubt. The right of Amazon and Tencent to test rests on narrow tests, that of China Mobile on a model that is not its newest (METHOD.md 2.14).
- Single readings can put another line-up ahead: Meta read as open, by 3 points on the Western map and 2.5 on the map with the Chinese labs; Anthropic's own skill at its low reading, by 1.5 on the Western map (METHOD.md 2.15).
- We came across no study of AI labs as inspectors. The rules borrow from research on auditors.

## License
[Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0) covers this repository: cards, page, tables, method and scripts. Copy, change and reuse them, also commercially, if you credit Kevin Bass, link to this repository and say what you changed.

Not covered: the quotations in the fact tables, which belong to their publishers, and the fonts Inter and Newsreader, which are under the SIL Open Font License (files beside them).
