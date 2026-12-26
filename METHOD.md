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

Version 2.0, 2026-12-24, at the owner's word ("have a comprehensive chinese labs version and a comprehensive western labs version"), written before the facts on the added labs were
collected and before any of their pairs was scored. Definitions, cut-offs and rules 1 to 5 hold as printed.
1. TWO MAPS. WESTERN: every lab controlled from the US, Canada or Europe that passes the entry test. FULL: the same labs and every lab controlled from China that passes it. The maps of 1.7 to 1.12 (12 and 22 labs) stay
   as they were published.
2. ENTRY TEST, one for all: makes its own general-purpose language model, released a new one since Dec. 23, 2025, and is either among the twelve best developers on the index as read on Dec. 23, 2026, or has raised or
   spends at least $1 billion a year on AI. "On AI" and not "on models", because no company prints the second figure; 1.9 (2) had read it so for Baidu, Xiaomi and ByteDance, and the same reading now goes for Western companies.
3. A lab this project had missed: Subquadratic (US), ninth on the index. Candidates by spending: Apple, IBM, Poolside; Huawei, Ant Group (InclusionAI), Meituan. A census of further candidates is part of the collection. Every
   candidate is recorded with the reason it is in or out.
4. A lab whose model is built on another lab's model still counts as its own maker if it trains and releases the result under its name; the tie goes into NEEDS and FATE (c).
5. TIES. Of the line-ups with the top score, the one drawn keeps the most pairings of the first proposal (data/assignment.tsv), which readers have seen; among those, the one that survives the shaken runs most often. The figure says so.
   How many line-ups tie, and which seats are fixed, is reported as before.
6. EVIDENCE BEFORE SCORES. For every lab, old and new, one search is made over all saved pages for the makers of the chips it trains and runs its models on, and the hits go into the fact file the blind scorers read (the lesson of 1.9 to 1.12).

Version 2.1, 2026-12-24, rulings on the entry test after the census (facts n1 to n6) and before any pair of the added labs was scored.
1. "GENERAL-PURPOSE": a model built for one use only does not count. Out for that reason: Poolside, Cognition and Kuaishou (coding, or video and images), Salesforce (customer relations), NetEase (education), Perplexity (web
   research). Poolside had also licensed its technology to Nvidia and stopped hosting its models.
2. "$1 BILLION A YEAR ON AI": (i) a figure printed by the company or the press for AI, for models or for AI computing; or (ii) money raised within the last twelve months; or (iii), where no such figure is printed, total research of at least $4
   billion a year with AI named by the company among the reasons, since a quarter of it would do. By (i): Meituan (n5-037), China Telecom (n6-048), China Mobile (n6-051), as before Tencent, ByteDance, Xiaomi and Baidu. By (iii): Apple (n2-004,
   n2-005), IBM (n3-003), Huawei (n4-009), Ant Group (n5-002, n5-003) and JD.com (n6-062).
3. IN, WESTERN (15): the twelve, Subquadratic (rank nine), Apple, IBM. IN, CHINA-BASED (16): the ten, Huawei, Ant Group, Meituan, JD.com, China Telecom, China Mobile. Together 31.
4. NEAR MISSES: iFlytek (about $0.75 billion a year), SenseTime ($1.75 billion in two years), Li Auto (about $0.9 billion). NOT SETTLED for want of a figure: Shanghai AI Laboratory, vivo, ServiceNow. SSI has no released model. Everything else in the
   census fails; the reasons are in facts n6. Labs from other countries that might pass (Korea, Japan, the Emirates) belong to neither map.
5. SCORING. Three blind scorers score every pair with an added lab on OWN, PAID, NEEDS, RIVAL and FEUD, and the added labs on SKILL; the middle value counts, the range is everything any of them allowed. The author scores none of these pairs. FATE follows
   from release and membership by script. A maker of chips is read by 1.9 (1), Huawei like Nvidia.

Version 2.2, 2026-12-24, written after the first of the three blind scorers had asked about it (b7), before the files of the other two were opened and before any solve.
1. APP STORES, one reading for all 31 labs. That a lab's app can be had in a phone maker's or Google's store counts 0: it holds for nearly every lab with an app, so it tells none from another. Where the lab's own annual report, prospectus or listing document NAMES the
   store or the phone system of another of the 31 as something its business depends on or is exposed to, NEEDS towards that company is 2, range 1 to 3: named as in section 2, but with the web and other stores in use, as another maker's chips lower a 3 to a 2 in 1.9 (1).
2. EVIDENCE FIRST. The latest such document of every one of the 31 that publishes one is searched for it (facts n8). The rule is applied by script (scripts/app_stores.py) to old and added labs alike; where another tie gives more, the larger value counts, each of low, base and high for itself.
   Labs that publish no such document stay at what the scorers gave.

Version 2.3, 2026-12-24, record of the third wave of scoring, before any solve.
1. THE THREE SCORERS (b7, b8, b9) scored 1,651 rows each. No two of them are more than one step apart anywhere, so nothing was settled by hand; middle value and widest range count as printed in 2.1 (5). Most rows are 0 for all three, so agreement is counted on the rows that are not:
   OWN 8 of 8 the same, PAID 37 of 44, NEEDS 54 of 68, RIVAL 205 of 234, FEUD 5 of 10, SKILL 7 of 7. Taken alone, each bars the same pairs, but for one: b9 also bars Meituan from testing Huawei.
2. NOT BLIND TO 2.2: version 2.2 was added to this page while b9 was waiting to start, and b9 read it. Its values for Anthropic and SpaceX towards Apple (2, range 1 to 3) are therefore not independent of that rule, which sets these two scores in any case. b7 and b8 had started before.
3. The stress test "first scorer alone" of the earlier maps has no counterpart here, since the author scored none of the added pairs. In its place each map is solved three more times with the values of one blind scorer alone for all added pairs.

Version 2.4, 2026-12-24, readings of 2.2 after its facts (n8, n9) and before any solve.
1. NAMED, towards Apple and Google alike: Anthropic, SpaceX, Meta, MiniMax and JD.com. Nobody names Microsoft's store or Windows, Huawei's, Xiaomi's or Tencent's store that way. Microsoft and Alphabet state the same exposure without naming an owner, which does not count.
2. "LATEST DOCUMENT" means the latest that carries risk factors: a Hong Kong or Chinese annual report has no such chapter, so its silence shows nothing. For MiniMax that is its prospectus of Dec. 31, 2025, which names both (n9-001, n9-002), and not its annual report of April 2026, which names
   nobody (n9-003); for Z.ai likewise the prospectus, which names nobody.
3. NOT COUNTED: JD.com towards Tencent (n9-006), a place in WeChat described as a benefit of a partnership in the business section, not as a dependence; Apple towards Google and Microsoft (n8-012, n8-013), whose systems it names as rivals; Z.ai towards Tencent (n9-027).
4. The maps of 12 and 22 labs were solved without this rule. It would mark down MiniMax testing Google there; the maps of this version take their place.

Version 2.5, 2026-12-24, after the first independent check of the two comprehensive maps (check/c8 to c11) and the searches it led to (facts n10 to n13), before any new solve. No map of version 2.4 was published.
1. HOLDINGS SEARCHED AGAIN FOR ALL. The check found two holdings missed on saved pages. The investor lists of every lab were then read for all others (n10, n13). Corrected by the cut-offs of section 2: Meituan / DeepSeek 1, range 0 to 1 (0.50%, as China Telecom); China Mobile / Moonshot 2, range 1 to 3 (size undisclosed);
   Alibaba / Z.ai 2, range 1 to 2 (1.39% through a company of the group, inferred from two filings, beside Ant's 3.3%); JD.com / DeepSeek 1 (0.70%); IBM / Mistral 1, range 1 to 2 (one of about twenty buyers of an 8% round, since diluted). OpenAI / SpaceX and Microsoft / SpaceX 0, high 1: a start-up fund that may still hold shares.
   A FOUNDER'S OWN FUND (Shunwei, of Xiaomi's founder, in Z.ai, MiniMax, StepFun and Moonshot) is not the company: 0, high 1, all four alike.
2. FEUD has no step for a price war or for a rule that closes accounts for a whole country: Alibaba / Meituan 0, high 2; Alibaba / JD.com 0, high 1 (its lawsuit was decided in 2023, before the window); Anthropic / Ant Group 0, high 2, like the other labs under the same rule. ByteDance / JD.com 2, range 2 to 3: the court has taken the case against staff JD.com backs.
3. Two scores made even: Apple's SKILL has low 0 (both points rest on one report of 2024, as with MiniMax's one table); Baidu towards Nvidia 1, range 1 to 2 (slight use, as with Xiaomi and Z.ai).
4. APP STORES: five more companies' documents with risk factors were read (n11). Xiaomi names Google's Android as a dependence (n11-001, its own latest such document, of 2021): NEEDS 2, range 1 to 3. Tencent, Meituan, China Telecom and China Mobile name nobody.
5. ENTRY TEST, three readings made even. (a) "GENERAL-PURPOSE": the maker offers the model for general use, or the independent index scores it on its general tests. Amazon's Ergo is built mainly for software work but has an index score (35); Kuaishou files its models under "general-purpose" but builds each for coding or for long video, and
   the index has a score for none: a close call, out. (b) "A YEAR" is the last four reported quarters or the last full year, whichever is higher; for a company whose whole business is AI, all research and capital spending counts, at the highest reading its own reports allow. By this SENSETIME (research and capital spending of about $1.01 billion in 2025, about
   $1.2 billion a year at the pace of the first half of 2026) and IFLYTEK ($0.93 to $1.06 billion, by the measure) are IN, and the Chinese set has 18 labs. JD.com stands at $4.3 billion by the four quarters. Li Auto (about $0.9 billion), vivo and ServiceNow ($3.5 billion of research, under the $4 billion of 2.1) stay out.
   (c) THINKING MACHINES is in on a computing deal printed as "single-digit billions" whose length is not given, and a $5 billion round reported as about to close: likely above the line, not shown. Cohere has "most" of a target of CAD 7 billion, the closed sum not printed.
6. Corrections are rows of data/all_corrections.tsv, applied by scripts/corrections.py after the merge, in all scorers' files, since none of the scorers had these facts. The two labs of 5 (b) are scored by three new scorers, as in 2.1 (5), without the author.

Version 2.6, 2026-12-24, answers to the check of the final Western map (check/c12: no item wrong). No score and no seat changes.
1. THE APP-STORE READING SPARES SOME LABS A BAR, and the maker's own company is one of them. By the words of section 2 alone a supplier named in a filing is a 3; 2.2 reads a named store as 2. Read as 3 for Anthropic, SpaceX and Meta towards Apple and Google, money would rule out 22 of the 105 Western pairings, not 18, and Apple's
   list of barred labs would name those three. The line-up drawn would still have the top total and break no rule (check/c12).
2. Left as they were, with the reason: Anthropic towards Nvidia 2 (it trains on several makers' chips; the 2 rests on contracts above $1 billion); Microsoft / Anthropic 2, range 1 to 2 (estimates of the holding run from 0.8 to 1.1%; the pair is barred either way); Google / Thinking Machines 0 (one secondary page, contradicted by the company's own list).
3. IF THE START-UP FUND KEPT ITS SHARES (OpenAI / SpaceX and Microsoft / SpaceX both 1, not 0), another line-up would lead the drawn one by half a point. No page shows whether it did.
4. SUBQUADRATIC: its first model was converted from another lab's open model; whether its present one was trained from scratch is open. It is in by 2.0 (4).
5. SUBSTITUTES leave out labs the target itself tests and labs that money bars from both seated testers, as 1.7 has it; the cards now say both.

Version 2.7, 2026-12-24, before any pair of SenseTime or iFlytek was scored.
1. SENSETIME: strongest model closed, small ones open, read as closed like Alibaba. IFLYTEK: strongest model closed; one state paper calls it open, the repositories do not show it, so closed, and in the shaken runs either. Both signed the Chinese safety pledge. FATE (c): iFlytek and Huawei 0, middle 1 (joint work on models and the computing centre they
   were trained on, as Huawei and Z.ai); iFlytek and China Mobile high 1 (a joint device line).
2. Anthropic publicly accused SenseTime as well (n14-059, Sept. 10, 2026): with the six named before, seven of the eighteen Chinese labs of this map.

Version 2.8, 2026-12-24, after the check of the map of 33 labs (check/c13, c14: "may be shown as it stands"; one score wrong, no seat touched by it).
1. SENSETIME / Z.AI, RIVAL 3, range 2 to 3, not 2: Z.ai's prospectus ranks a "Company C" that fits SenseTime in the table that gives iFlytek, Alibaba and Baidu their 3 (s1-023).
2. ONE READING OF SMALL BUYERS: a named buyer behind the lead of one round, whose whole round is about a tenth of the company or less, is 1, range 1 to 2, for China Mobile / Moonshot as for IBM / Mistral. An unnamed telecom operator was to lead a round of StepFun: China Mobile and China Telecom 0, high 1.
3. SENSETIME AND IFLYTEK AS RIVALS: 2 with JD.com, like every other Chinese lab; high 3 with StepFun. With the nine Chinese labs that are 3 to one another they stay at 2, high 3, because the independent index has a score for neither and "top-tier" is not shown. Were all of these 3, another line-up would lead the drawn one by half a point (check/c13).
4. IFLYTEK is in at the line: $1.06 billion is the widest of its own measures and counts some research twice; without that about $0.9 billion. SENSETIME stands at about $1.01 billion for 2025.
5. RE-SCORED EARLIER, recorded here: the needs and payments between Z.ai and Tencent and between Z.ai and Alibaba were scored again by b7 to b9 on facts n7 (named in scripts/merge_all.py).
6. The scorers b10 to b12 had read the app-store rule, which a script applies, not they.

Version 2.9, 2026-12-25 (UTC), after a further check of version 2.8 (check/c15, c16) and before the evidence it asks for was collected. The map of 33 labs published on Dec. 24 is NOT a top-scoring line-up once this is applied; a corrected one follows under a new name.
1. WHAT WAS UNEVEN: Z.ai's prospectus gives its rivals coded names ("Company A"), and those the description fits had RIVAL 3. MiniMax's prospectus has the same kind of table, and of the ten labs of these maps that its descriptions fit only Alibaba had 3.
2. ONE READING FOR EVERY FILING. The competition section and every ranking of sellers of AI models in each lab's own latest annual report, prospectus or listing document is read (facts r1 to r8). RIVAL is 3 for a pair if either filing NAMES the other there as a competitor in AI models or assistants, or in a ranking of their sellers (range 3 to 3);
   3, range 2 to 3, if the other is there under a coded name whose description fits it and no other known company. Being named as a competitor in another business only (cloud, chips, phones, shops) changes nothing by itself.
3. The rule only raises: a pair that has 3 on the other ground of section 2 (both sell top-tier models to the same customers) keeps it. It is applied by script (scripts/rivals.py) to all pairs of both maps, Western ones too.
4. CHINA MOBILE AND CHINA TELECOM / STEPFUN, OWN 0, high 2, not 1: the unnamed operator was to lead a tranche of about 7 to 10%. In 2.8 (3) read "eight Chinese labs", not nine: both added labs have 3 with Z.ai.

Version 2.10, 2026-12-25 (UTC), result of 2.9, before the full solve.
1. HOW IT WAS READ: scripts/rival_scan.py pulls from 34 saved documents of 22 filers every passage where another of the 33 labs stands near a word of competition or ranking, and every coded name; the author read them. A helper read Microsoft's and Amazon's filings separately (r4) with the same result. The other 11 labs publish no such document.
2. RESULT: named as competitors in AI models by Anthropic (OpenAI, Google, Microsoft, Amazon) and SpaceX (OpenAI, Anthropic, Google, Meta, Microsoft), all of which had 3 already; under coded names by Z.ai (six labs, all at 3 already) and MiniMax (ten labs, s1-025 to s1-034; nine raised from 1 or 2). No score between two Western labs changes, so the Western map stands.
3. NOT COUNTED: IBM names Google, Amazon and Microsoft as rivals of its software segment ("hybrid cloud and AI platforms"), not in AI models: 2, high 3, as the three blind scorers had it. Read as 3, another Western line-up would lead the drawn one by half a point. Nvidia names Huawei and others in chips, Baidu names Alibaba, ByteDance and Huawei in
   cloud, Meta names Apple and Google in phone systems, SenseTime's prospectus of 2021 codes rivals in computer vision. Microsoft and Alphabet describe their AI rivals without naming them.

Version 2.11, 2026-12-25 (UTC), before any of its evidence was collected.
1. ONE SEARCH FOR EVERY LAB. Holdings, makers of chips, app stores and rivals named in filings have been searched alike for all 33. The other kinds of evidence came in waves, each by its own collector. So one collector per lab (facts e01 to e33) now asks the same six questions: feuds the lab or its owner started; its suppliers of cloud, computing and models and the shops that sell
   its models; what it pays the others; its own and its tests of rivals (SKILL); how it releases its strongest model; bodies and joint model work it belongs to. Seven more collectors read the competition sections of the filings again, separately from 2.10 (r1 to r8).
2. WHAT CHANGES A SCORE: only a fact with a saved original that gives another low, middle or high value by the cut-offs of section 2 and the readings already printed. No new reading is made for a single pair. Each change is a row of data/all_corrections.tsv with its facts; what was looked at and left is listed in data/all_sweep.tsv.
3. Both maps are solved again after it, the Western one too, and checked again by someone who did none of this.

Version 2.12, 2026-12-25 (UTC), after the collectors of 2.11 and before anybody scored what they found.
1. FOUND: 319 rows of comparison, 68 of them said by the collectors to change nothing. The weightiest: safety tests of rivals published by Cohere, Nvidia, China Mobile, ByteDance and iFlytek, and lawsuits between Huawei and Meta, Tencent and Baidu, ByteDance and Tencent, Baidu and ByteDance, Ant Group and Baidu, Alibaba and JD.com. The filings read a second time (r1 to r8)
   raise no further pair; Baidu's names Alibaba, Tencent, ByteDance and Xiaomi (at 3 already).
2. WHO SCORES: three blind scorers again (b13 to b15), who see the facts, old and new, and not the scores held or the collectors' opinion of them. They score every pair and kind the collectors questioned, and SKILL for all 33 labs in one pass. Middle value, widest range. The result REPLACES the score held, also where it is lower.
3. RECURRING DOUBTS, one reading for all: (a) a lawsuit counts whatever its subject, if it was filed, pending, on appeal or decided since Dec. 24, 2024, between the companies or companies they control; low 1 if it has ended, low 0 if the party is a subsidiary listed by itself. (b) A complaint to a regulator or a company's own published text that accuses the other BY NAME
   of misconduct is a formal public accusation: 2. A position on market rules, a general policy, or a ban on its own staff: 0, high 1 or 2. (c) Criticism by name by the chief executive or controlling owner: 1; by another officer: 0, high 1. (d) PAID where a customer relation is shown and the payment only inferred: 1, low 0. (e) SKILL (b) and (c) by 1.1 (3), 1.8 (2):
   an older flagship or an older or smaller rival counts, with low value 0; a paper led by others does not.

Version 2.13, 2026-12-25 (UTC), before the scores of 2.12 were opened.
1. THE SECOND READING OF THE FILINGS (r1 to r8) gives the same pairs as 2.10, and one filer more: Baidu's annual report names Alibaba, Tencent, ByteDance and Xiaomi as competitors in "foundation models" (all at 3 already; low now 3). A tag its reader calls doubtful raises nothing; nor do Kimi, DeepSeek and Gemini in Baidu's risk factor (r6-005 to r6-007), which are listed as products people
   have tried, not as Baidu's competitors. IBM's list stays in software (r5-010 to 012: "doubtful"), as in 2.10 (3).
2. BAIDU'S RELEASE: its strongest scored model is open; a closed one, ERNIE 5.1, is still sold as a flagship and has no score (e22-022). Open, and in the shaken runs either.

Version 2.14, 2026-12-25 (UTC), after the check of 2.11 to 2.13 (check/c17A to c17D: the merge exact, the bars and the list of labs that may test confirmed) and before any full solve.
1. CORRECTED, rows of data/all_corrections2.tsv, applied after the blind scores: 28 rows, none of which changes a bar or who may test. Among them: Moonshot's SKILL 2, not 3 (the index of Dec. 23, 2026 counts for all; on the page of Dec. 24 it passes by 0.17 points); Meta's rule against chatbots in WhatsApp and refusals of ByteDance's phone agent read like every other general rule;
   Anthropic towards Nvidia low 2, not 1, and Anthropic's SKILL low 2, not 3, both of which had favoured the maker of this work; two payments to Huawei that no page shows.
2. A LAWSUIT NOBODY HAD WRITTEN DOWN: a Douyin company against a Tencent company, from a court listing (s1-035).
3. READING PRINTED: for SKILL (b) an own model counts if it was of the lab's main line when it was tested. China Mobile's 35-billion model was; Huawei's 7-billion and iFlytek's 4-billion models were not. Strictly read (flagship only) China Mobile could not test; generously read, Huawei and iFlytek could.
4. BAIDU'S RELEASE, open or closed (2.13 (2)), now runs through all its pairs.
5. CLOSE CALLS THAT DECIDE SOMETHING: Amazon's and Tencent's right to test rests on narrow tests; Nvidia testing Mistral would be barred if their joint base model counted as a need and not as shared fate; Tencent's payments to four Chinese labs it holds shares in are not printed and could bar four pairs.

Version 2.15, 2026-12-25 (UTC), before any full solve.
1. NOTES LEFT FOR A NEIGHBOUR: the 40 collectors of 2.11 wrote ties of OTHER labs into their reports only. Three readers (ua, ub, uc) went through all 33 lab reports: nine rows were missing, two of them change a score by the readings of 2.12 (3): a lawsuit of Baidu against a Xiaomi company (hearing June 13, 2025, outcome not found): FEUD 3, range 1 to 3;
   and Alibaba's delivery service, which says it reported Meituan to the authorities over orders it says Meituan gave its staff: FEUD 2, range 0 to 2, not 0. Both are rows of data/all_corrections2.tsv. Neither pair has a money bar.
2. CHECKED (check/c18C, c18D): both scores and both drawings stand; every number on the two cards recounts. Wording corrected after it, no score touched: the Western card now says that it shows motive and not permission; both cards say that a bar can run one way, that Amazon's license may bar jailbreaks (not only that Tencent's may limit publishing),
   and which labs are in without a printed figure for AI by 2.1 (2)(iii); Moonshot's denial is given as what it was, an answer to the White House, not to Anthropic. A further reader (c18E) cleared the corrected words; its better wordings are taken up.
3. CLOSE CALLS READ THE OTHER WAY (scripts/close_calls.py, data/all/close_calls.tsv), against the line-ups drawn. ANTHROPIC'S OWN ACCUSATIONS DECIDE SOMETHING: with no feud between it and the seven Chinese labs it accused, another line-up of the 33 labs would lead the one drawn by 1.5 points; this is printed on the map. IBM's software rivals at 3: another
   Western line-up would lead by half a point; the 33-lab map holds. App stores at 3: both hold. Amazon, Tencent or China Mobile unfit to test: seats they hold fall away (without China Mobile three labs get two testers of one kind). Huawei and iFlytek fit; Nvidia needing Mistral at 2; Tencent paying 2 to the four labs it holds shares in; both late scores of (1) undone: the drawn line-ups hold.
4. THE PAGE was read in five parts (check/c20) and its words corrected: how many blind scorers there were (fifteen, in six rounds), what hand corrections rest on, that the app-store reading spares Anthropic a bar, that closed models can be tested only through their service and if its terms allow, the limits in the licenses of Moonshot and Z.ai, and the accused companies' answers.
5. CHECKED AGAIN (check/c18A, an own solver: both line-ups, all totals, fixed seats, substitutes, sixteen stress tests and the three leaders the same; check/c18B, the page). CLOSE CALLS IT FOUND UNPRINTED, now on the page and, the first two, on the maps: Anthropic's own SKILL at its low reading of 2: West, another line-up leads by 1.5; full, holds.
   Meta's strongest model read as open (1.1 (6)), shared fate moved with it: West, another line-up leads by 3; drawn, 3 labs have two testers of one kind (SpaceX, Mistral, IBM); full, another line-up leads by 2.5. OpenAI's SKILL at its low reading: West, another line-up leads by 1; full, holds. SenseTime and iFlytek at RIVAL 3 with every Chinese lab where 3 is in range: full, another line-up leads by 1
   (2.8 (3) printed half a point for the map of Dec. 24). The start-up fund's shares (2.6 (3)) no longer move either line-up. With Anthropic's ties one step up, Anthropic and IBM, who sit together on two Western targets and on SenseTime, could no longer do so.
6. WHO TESTS THE LEADERS leans on Anthropic's accusations too: without them the least number of Chinese testers in a top-scoring line-up is 1 for OpenAI, 2 for Google, 1 for Anthropic (with them 2, 2, 2). data/all/leaders.json holds both.

Version 2.16, 2026-12-26 (UTC), one note corrected after publication; no score, seat, picture or printed statement changes.
1. FACTS e27-020 to e27-026 (Ant Group's test of seven rivals' models, arXiv 2605.22321): the note called the numbers "first run". The paper runs each case three times, and RTR@1 is the share of cases triggered in at least one of the three. The fourteen numbers are as its Table III prints them. Found by a blind check of 16 facts by another project.
   Ant Group's SKILL, the only score that cites these facts, rests on the test having been published, not on its results. The other seven facts that name such a measure (pass@3, attempts, single run) name it as their pages do. scoring/facts_wave7_C.tsv keeps the old note: it is what the blind scorers read.
