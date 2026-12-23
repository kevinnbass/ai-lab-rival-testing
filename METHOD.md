# RIVAL TESTING: who should test whom (method, version 1.0)

Question. If a government made AI labs test each other, which rival would look hardest at each lab, and which would go easy?

Written before the evidence was collected, so that the answers could not shape the rules. Two limits on that: the author had
already seen the ownership facts of the first conversation, and the author is Claude, made by Anthropic, one of the labs scored.
What guards against the second: number-based cut-offs wherever a number exists, a second scorer who does not see the first
scores, and a separate run in which every tie of Anthropic is pushed one step up and one step down.

The idea in four lines
  Money disqualifies.  Shared fate needs a second opinion.  Rivalry qualifies.  Skill ranks.

## 1. Units
A lab is the company that controls the model maker (Google = Google DeepMind; SpaceX = SpaceXAI). Everything is as of Dec. 23, 2026.
- TARGET (gets tested): makes its own general-purpose language model, released a new one since Dec. 23, 2025, and is either among
  the 12 best developers on an independent capability index or has raised or spends at least $1 billion a year on models.
- TESTER (does the testing): a target with SKILL of at least 2 (below) that a US government could lawfully give early access to
  a US lab's models. Labs controlled from China are targets only; the legal basis is recorded, not assumed.
- Labs that share one controlling investor or supplier and have no tester role may be drawn as one group; they are scored one by one.

## 2. Variables, for each ordered pair (tester, target), each 0 to 3
Reasons to go easy
  OWN    the larger of: share of the target the tester owns, share of the tester the target owns.
         3 = 10% or more; 2 = 1% to under 10%; 1 = above 0 to under 1%; 0 = none found. Size undisclosed: 2, range 1 to 3.
  PAID   what the target pays the tester, as a share of the tester's yearly revenue.
         3 = 10% or more (the line at which US companies must disclose a customer); 2 = 1% to under 10%; 1 = above 0 to under 1%;
         0 = none found. Size undisclosed: 1, range 1 to 2.
  NEEDS  what the tester needs from the target: chips, computing, cloud, or the shop its models are sold in.
         3 = the tester's own filing or statement names the target as a supplier it relies on, or the target supplies a third or
         more of its known contracted computing; 2 = a contract of $1 billion or more, with alternatives in use; 1 = smaller;
         0 = none found.
  FATE   how far a damning finding about the target would also damn the tester. One point for each yes:
         (a) same way of releasing the flagship (weights public, or not); (b) both belong to the same industry safety body;
         (c) a joint model-building programme between them.
Reasons to dig
  RIVAL  3 = one names the other as a direct competitor in AI models in a filing, or both sell top-tier models or assistants to the
         same customers; 2 = they compete in some AI product; 1 = neighbouring markets; 0 = none.
  FEUD   in the last 24 months: 3 = a lawsuit between them or their controlling owners; 2 = a formal public accusation, a cut-off
         of access, or money on opposite sides of a political fight over AI; 1 = public criticism by a chief executive; 0 = none found.
Ability (of the tester)
  SKILL  one point for each yes: (a) its best model is near the frontier on the independent index; (b) it has published a
         safety or red-team test of its own flagship; (c) it has published a test of a rival's model.

Each score carries a low and a high value where the evidence leaves room, and the ids of the facts it rests on.

## 3. Verdict on each pair
  BARRED    any of OWN, PAID, NEEDS is 3, or two of them are 2 or more. The tester would pay for its own honesty.
  FLAGGED   exactly one of them is 2. Allowed, disclosed, and marked down.
  CLEAR     none is above 1.
  VALUE = average of RIVAL and FEUD + SKILL - FATE - MONEY, where MONEY is the largest of OWN, PAID, NEEDS.

## 4. The assignment, solved by script
Give every target two testers so that the total VALUE is largest, under these rules:
  1. No barred pair.
  2. No swaps: if A tests B, B does not test A. (Each could buy leniency with leniency.)
  3. The two testers of a target are not a barred pair themselves, so one cannot cover for the other.
  4. Cross the aisle: at least one tester releases its flagship the other way (open or closed) from the target.
  5. No tester has more than three targets.
If a target cannot be served, rules are relaxed in the order 4, 5, 3, never 1 or 2, and the relaxed seat is drawn as such.
The tester with the higher VALUE is the lead; the other is the second reader who is there to catch what the lead missed.

## 5. How sure
  - Second scorer: the scores that need judgement (NEEDS, RIVAL, FEUD) are scored again by a reader who sees the facts and this page,
    not the first scores. Where the two differ, both values become the range.
  - Shake test: the assignment is solved again thousands of times with every weight drawn between half and one and a half
    times its size and every score drawn from its range. An arrow's strength is the share of runs in which it survives.
  - Anthropic test: solved again with every money tie and FATE score of Anthropic one step higher, then one step lower.

## 6. Evidence
Every fact is one row of data/facts.tsv: who, what, number, date, exact quotation, address, saved copy. Grade A = a filing or
official document; B = the company's own statement; C = press naming its source or reporting its own knowledge; D = press citing
unnamed people, or a secondary page. A quotation must be found again by machine in the saved copy. "None found" is written only
with the search that was made. Any change to this page after collection is dated below, with the reason.

## Changes

Version 1.1, 2026-12-23 (UTC evening), after collection and BEFORE any pair was scored. Each line settles a point 1.0 left open.
1. Targets come in two rounds. Round 1: the eight labs that signed the White House Accord on Super Intelligence (Amazon, Anthropic, Google,
   Meta, Microsoft, Nvidia, OpenAI, SpaceX), all of which meet the target rule. Round 2: the smaller Western labs that meet it (Mistral, Cohere,
   Thinking Machines, Reflection), given testers after round 1. Reason: two seats for each of twelve targets would use every seat of every
   qualified tester. Testers may come from either group. SSI is out: no released model was found.
2. China-based labs are outside the assignment: a US rule could not make them open unreleased models, and early access for them would be at the
   government's discretion (facts h4-050 to h4-058). They are recorded, not placed.
3. SKILL (a), "near the frontier" = at least two thirds of the top score on the Artificial Analysis index read Dec. 23, 2026. From half to two
   thirds, or no score at all: 0, high value 1. (b) and (c): a partial or narrow published test counts as yes with low value 0; no results printed = no.
4. PAID divides the yearly contract by the tester's latest quarterly revenue times four, or uses the share a filing prints.
5. NEEDS, "a third of contracted computing", is read per year, not over the whole contract, since that is what a lab would lose at once.
6. FATE (a) uses the strongest model a lab offers. Meta's is closed, but it also gives away a large one, so its pairs carry a range. (b) is the
   Frontier Model Forum; Nvidia and SpaceX joined on Dec. 21, 2026, so their pairs carry low value 0. (c) includes the Nemotron Coalition, low 0.
7. OWN, RIVAL and FEUD are the same in both directions. PAID and NEEDS are not.
8. A lab whose sampled SKILL falls under 2 in a shaken run does not test in that run; one whose sampled SKILL reaches 2 may.
9. Evidence for the rules themselves (facts h7): "no money" rests on a field experiment in which auditors freed of money ties filed 80 percent fewer
   false passes; "no swaps" on the US accounting profession, where rival firms inspected each other and swaps were banned in writing;
   "two testers" is weaker: re-checks were part of that experiment, but no trial isolates them. The two testers report separately.

Version 1.2, 2026-12-23, after the blind second scoring and a trial solve on the first scores.
1. NEEDS includes models bought or licensed from the target: a customer can be cut off as a cloud tenant can. Both blind scorers asked for this ruling and
   had each written down what they would give under it; those values are used (eight pairs), not the first scorer's.
2. Three scorers: base = the middle value, range = everything any of them allowed.
3. Shake test: the base value gets half the draws, the ends of the range a quarter each, since the base is the best estimate. A run with all values
   drawn alike is reported beside it.
4. The figure shows the two testers of a target by kind, not by rank: RIVAL (releases its models the same way) and OUTSIDER (releases them the other
   way). VALUE differences between the two were often smaller than the uncertainty, so "lead" and "second" stay in the data only.

Version 1.3, 2026-12-23, after the independent check of the printed statements (check/c1). Corrections of scores to the rules as already printed; no rule changed.
1. Reflection SKILL 1 -> 2. Its technical report gives safety results for its own model and for named rivals' open models (s0-043, s0-044). The first scorer had missed it.
2. PAID, undisclosed size: Nvidia from Meta and from Amazon 2 -> 1, the printed default. Nvidia from OpenAI (about $600 billion through 2030, press relay) and from SpaceX
   ($51.3 billion of leased equipment) are scored from those numbers with low value 1. Mistral from Microsoft stays 3: a multibillion sum against about $1 billion of
   yearly revenue passes 10 percent over any contract of up to twenty years.

Version 1.4, 2026-12-23, a change of rule made AFTER results were seen, and decided before its own result was. Rule 4 ("cross the aisle") becomes "one from each side":
a target gets one tester that releases models the same way (a rival) and one that releases them the other way (an outsider). Where no qualified, unbarred tester of
its own kind exists, both come from the other side. Reason: with the corrected scores the old rule let two small outsiders make up a whole panel (OpenAI, Google,
Microsoft), although the owner's idea, stated before any scoring, is that a lab's bitter rivals test it, and the cards already printed "one rival, one outsider".
The result under the old rule is kept (assignment_oldrule4.tsv) and shown beside the new one.
3. (added the same evening, under 1.3) Reflection is a Google Cloud customer of undisclosed size (s0-047): NEEDS 1. Missed by the collectors; found while checking the card text.

Version 1.5, 2026-12-23, after the second check (check/c2). No rule changed.
1. Mistral was a named Google Cloud customer in April 2025 (s0-048): NEEDS 1, low 0, since it has trained in its own data centers since. PAID, Nvidia from Mistral: range 1 to 2.
2. Several assignments tie for the best total. The one drawn is the tie that survives the shaken runs most often. scripts/ties.py counts the ties and names the seats
   that differ between them; the card and the page say so.
