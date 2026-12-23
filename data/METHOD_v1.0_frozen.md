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
