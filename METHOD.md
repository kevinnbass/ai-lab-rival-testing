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

Version 1.6, 2026-12-23, an OPTIONAL SET added at the owner's word ("they should be optionally included"), written before its facts were collected and before any of its
pairs was scored. The answer without the set stays the default and does not change. Every definition, cut-off and assignment rule above holds as printed, for all labs alike.
1. Why they were left out: 1.1 (2) asked what a US rule could compel. That settles who can be ORDERED to open an unreleased model. It does not settle who can be tested
   (published weights can be tested by anyone) or who would look hardest. The optional set answers those two.
2. Who is in it: every lab controlled from China that meets the target rule of section 1. By the index read Dec. 23, 2026, six are among the twelve best developers: Moonshot,
   MiniMax, Alibaba, DeepSeek, Z.ai, StepFun. Tencent, ByteDance, Baidu and Xiaomi enter if a fact shows $1 billion a year raised for or spent on models.
3. Two versions, both printed.
   TESTED ONLY: the China-based labs are targets, the qualified testers of the default answer test them, in a programme of its own with its own limit of three targets per tester.
   This one needs no permission where weights are public.
   FULL: the eight signers and the China-based labs are targets in one assignment and every lab with SKILL of 2 or more tests, China-based ones included. For a closed model this
   one would need an agreement between the two governments and a change of the labs' own terms. It is a thought experiment about motive, not a reading of the law.
4. Each seat is marked by ACCESS, not scored: OPEN = the target's strongest model has public weights, so the test can be run today; PERMISSION = it does not.
5. FATE (b) for two China-based labs: both signed or belong to the same Chinese industry safety pledge or body. Between a China-based and another lab: the same body, whichever it is.
   General pledges signed at government summits do not count, for anyone, as before.
6. Stress tests fixed now: the five of the default set that apply (other seed, flat sampling, first scorer alone, Anthropic's ties up and down), plus HOME GOVERNMENT: one point of
   FATE added to every pair with the same home government (US-US and China-China), since a government that wants its labs to win may not want them found wanting.
7. The scorers are Claude, made by Anthropic, which has publicly accused several of these labs. Accusations by a lab count as FEUD (they show motive), never as proof of the act.

Version 1.7, 2026-12-23, after the owner looked at the first picture ("there should be more optionality", "there aren't that many labs"), before any pair of the optional
set was scored.
1. WIDE MAP. The FULL version of 1.6 takes in every lab of the project at once: the eight signers, the four smaller Western labs (Mistral, Cohere, Thinking Machines, Reflection) and
   the China-based labs, all as targets of one assignment. The same is solved without the China-based labs, so that the set can be switched on and off.
2. BENCH. Two testers are seated for each target as before. Behind them stands a bench: every other lab with SKILL of 2 or more that is not barred from the target. It is ranked by
   VALUE, equal VALUEs by the share of shaken runs in which the pairing was seated, and printed as substitutes. A substitute that would break rule 2 (the target already tests it) or
   rule 3 (barred from both seated testers) with the drawn seats is kept in the data and marked.
3. If the limit of three targets per tester leaves too few seats, it rises by one at a time for all alike, and the figure says so.
4. The wide maps are solved by scripts/flow.py (network flow with branching, exact), because the first solver is too slow for this many labs. The two are tested against each other.

Version 1.8, 2026-12-24 (UTC), after the China-based labs were scored by three scorers and BEFORE any of their pairs was solved on the merged scores. (A trial on the first
scorer's values alone had been drawn to settle the layout of the figure.) No rule changed; each line says how a printed rule was read.
1. IN THE SET: the six of 1.6, and Tencent (k1-075), ByteDance (k1-078) and Xiaomi (k1-080) by their spending. Baidu is out: it prints no figure for models (k1-083, k1-084). So nine.
2. SKILL (a): the top score is 64.8, so the line is 43.2. Moonshot, at 43.1, falls just under it: 0, high 1. (b) and (c): a test of an older flagship counts as yes with low value 0,
   as it did for the Western labs. Rivals that a report leaves unnamed (Xiaomi) do not count: 0, high 1.
3. OWN: a share held only through an affiliate (Alibaba in Z.ai, through Ant Group) is 1, range 0 to 2.
4. PAID: a buyer reported to be the largest user of a lab's models, sum undisclosed (ByteDance, then Tencent, for Z.ai, Moonshot and DeepSeek): the printed default 1, high value 3.
5. NEEDS: a shop that merely lists a lab's free model is 0 or 1 by the middle of the three scorers; a product built on it, 1 or more. Public weights cannot be cut off, so none is 3.
6. FEUD: Anthropic's bar on every company owned from China names no lab. The first scorer gave 1 for the three labs it touches without a named accusation, both blind scorers 0: 0, high 2.
   The three agencies' accusation of six labs (h4-058) is a government's, and counts for no pair.
7. The two blind scorers put rivalry one step higher than the first scorer in 48 of 144 pairs (middle value above the first), never more. The middle value is used; the first scorer's own values are one of the stress tests.

Version 1.9, 2026-12-24 (UTC), after the independent check of the wide maps (check/c3, check/c4), before the re-scoring it calls for. The first drawing was wrong in places and is kept in
data/before_check/wide_v1. Corrections:
1. NEEDS, chip makers, one reading for all labs, Western ones included: 3 = all of the tester's known training runs on the target's chips, by its own report or by a third or more of its known computing,
   whoever rents them out; 2 = the same, but with another maker's chips shown in use for its own models; 1 = only an outside reading, or slight use. The first scoring had given DeepSeek a 3 for a report
   that names two makers, and Moonshot and StepFun less for reports that name Nvidia alone. NEEDS towards Nvidia is scored again for every lab by two new blind scorers.
2. BAIDU IS IN. It was left out for printing no figure for models, while ByteDance and Xiaomi were let in on figures for AI as a whole. By the same test Baidu qualifies (s1-015). The set is ten.
3. FEUD: the wave 2 brief told the blind scorers that apps refusing another company's agent count as a cut-off. That steered them. The three pairs it touched (ByteDance with Moonshot and with DeepSeek,
   Alibaba with Tencent) are scored again without that sentence.
4. PAID and NEEDS: Moonshot has a revenue share on Amazon's cloud (s1-010; "no deal found" was wrong): 1, high 2. OpenAI and Google sold access to units of Tencent and Baidu (s1-011 to s1-014): 1, low 0.
5. PICTURE: the column of labs barred by money lists qualified testers only, and says so. Where every tester already has three jobs, a substitute must first give one up; the picture says that too.

Version 1.10, 2026-12-24 (UTC), after the third blind scoring (scoring/b5, b6) and before the corrected maps were solved. No rule changed.
1. NEEDS towards Nvidia, middle of three: 3 for OpenAI, SpaceX, Mistral, Cohere, Thinking Machines, Moonshot, MiniMax and StepFun; 2 for Anthropic, Meta, Microsoft, Amazon, DeepSeek, Alibaba, Tencent,
   ByteDance and Baidu; 1 for Google, Z.ai and Xiaomi. Reflection: both blind scorers gave 0 because their fact file held nothing on its chips and said so. Its own page does (s1-016, "pretrained on our NVIDIA
   GB300 cluster"), and names no other maker: 3, low 2, as for every other lab with such a report.
2. The first map (eight signers) keeps the scores it was solved on. Under the new reading none of its ten barred pairs changes and none is added; Google's need for Nvidia falls from 2 to 1.
3. With ten China-based labs there are 44 seats and 14 testers, so the limit rises to four targets (1.7, point 3) on the map with them. The map without them keeps three.

Version 1.11, 2026-12-24 (UTC), after the second check of the wide maps (check/c5, check/c6). No rule changed. The version checked is kept in data/before_check/wide_v2.
1. NEEDS towards Nvidia, the reading of 1.9 (1) applied alike. Microsoft had a 2 because it also runs its own model on its own chip. Moonshot (s1-017), MiniMax (s1-018) and StepFun (s1-019) run theirs on
   Chinese makers' chips too; those statements were in saved pages but not in the fact file the blind scorers read, who said they saw none. All three: 2, high 3. So no pair of a Western and a Chinese lab is
   barred at the middle values; at the high values 12 of 120 are. The figure prints both, since the middle count moved between 0 and 3 with the reading of this one score. The other labs at 3 stay there: SpaceX says
   it builds only on Nvidia, and for OpenAI, Mistral, Cohere, Thinking Machines and Reflection a 2 would bar the pair all the same, because Nvidia also holds shares in them.
2. Amazon's NEEDS towards Nvidia is 1, high 2, like Google's: the same evidence. Tencent's towards OpenAI and Google is 1, low 0, like Baidu's: the same sentence.
3. Not changed: StepFun's NEEDS towards Tencent stays 2 (range 1 to 3). Check c3 gave 1; four blind scorers gave 2, 2, 2 and 3, since an announcement names Tencent as supplier of its computing without a sum.
   Tencent's license stays outside the scores: its limit falls on sellers of model access above $50 million a year and on passing on outputs. The page says so where it matters.
4. SUBSTITUTES are ranked by VALUE alone. Some fit only one of the two seats, and four of 66 on the full map fit neither without a second change. The figure says that a substitute may not fit both seats.

Version 1.12, 2026-12-24 (UTC), after the third check of the wide maps (check/c7). No rule changed; no seat on any map moves.
1. NEEDS towards Nvidia. StepFun goes back to 3, low 2: s1-019 is the chip makers' word that their chips support its model, not StepFun's that it uses them. So one of the 120 pairs of a Western and a Chinese lab
   is barred at the middle values, StepFun testing Nvidia, and StepFun does not qualify as a tester anyway. Meta stays at 2, now on evidence: AMD says Meta's first racks are online and run (s1-020), and Meta says
   it runs hundreds of thousands of its own chips (s1-022). By the same sentence OpenAI goes from 3 to 2, high 3 (s1-021); the pair stays barred, because Nvidia also holds about 3.5% of it.
2. SpaceX's 3 rests on Musk's account that it builds only on Nvidia. At 2 the pair would not be barred, and the Western count would be 15 of 66.
3. Moonshot's and MiniMax's 2 were set by hand on facts the blind scorers had not seen (1.11). Both had given 3 without them. At 3 the count would be 3 of 120.
