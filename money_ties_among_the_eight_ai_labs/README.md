# 10 of the 28 pairs among the eight AI labs have money in the way. Anthropic is in five of them

![A map of eight AI labs. Lines join the pairs in which an honest report could cost the tester a stake, a customer or a supplier. Anthropic sits in the middle with orange lines to Google, SpaceX, Microsoft, Amazon and Nvidia. OpenAI is joined to Microsoft, Amazon and Nvidia, SpaceX to Google and Nvidia. Meta stands alone. Below, the tie behind each of the ten pairs.](CARD.png)

If AI labs had to test each other, who could look at whom without paying for it? Eight labs have signed the White House Accord on Super Intelligence: Amazon, Anthropic, Google, Meta, Microsoft, Nvidia, OpenAI and SpaceX. That makes 28 pairs. This page puts one rule on all of them and names the source of every tie, as of December 23, 2026.

- **Anthropic is in five of them**: with Amazon, Google, Microsoft, Nvidia and SpaceX. Four labs may not test Anthropic: Amazon, Google, Microsoft and SpaceX. With Nvidia it goes one way only, Anthropic may not test Nvidia.
- **OpenAI is in three**: with Amazon, Microsoft and Nvidia.
- **SpaceX in three**: with Anthropic, Google and Nvidia.
- **Meta in none.** Its largest ties, such as buying chips and renting cloud, stay below the line.

**The tables:** [the ten ties, each with the words of its source and the address](tables/ten_ties.tsv), [the 28 pairs](tables/pairs.tsv), [every score behind them](tables/scores.tsv), [the facts](tables/facts.tsv), [the eight labs](tables/labs.tsv). **The sources:** [sources.tsv](sources.tsv). **What it does not show:** [LIMITS.md](LIMITS.md).

## The ten ties

| Pair | The tie | Who may not test whom |
| --- | --- | --- |
| Anthropic and Google | Google owns 13.4% of Anthropic, which has committed at least $121 billion to its cloud. | neither may test the other |
| Anthropic and SpaceX | Anthropic agreed to pay SpaceX up to $120.5 billion. It was reportedly 34.5% of SpaceX's revenue last quarter. | neither may test the other |
| Anthropic and Microsoft | Microsoft is a shareholder of Anthropic, which has committed at least $47 billion to its cloud. | neither may test the other |
| Amazon and Anthropic | Amazon owns 14.6% of Anthropic, which has committed at least $110 billion to its cloud. | neither may test the other |
| Anthropic and Nvidia | Nvidia bought $10 billion of Anthropic stock at its IPO; its chips run part of Anthropic's computing. | Anthropic may not test Nvidia |
| Microsoft and OpenAI | Microsoft owns about 24% of OpenAI, which brought in about 11% of its latest revenue. | neither may test the other |
| Amazon and OpenAI | Amazon invested $50 billion in OpenAI, which has committed $138 billion to Amazon's cloud. | neither may test the other |
| Nvidia and OpenAI | Nvidia is a shareholder of OpenAI and its main chip supplier. | neither may test the other |
| Google and SpaceX | Google owns about 4% of SpaceX and pays it $920 million a month for computing. | neither may test the other |
| Nvidia and SpaceX | SpaceX chose to build only on Nvidia chips, by Musk's account; Nvidia owns about 1% of it. | SpaceX may not test Nvidia |

## The rule

Each direction is looked at by itself: a tester, and the lab that it tests. Three things can make the tester go easy, and each gets a number from 0 to 3.

| | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- |
| **A stake**, whichever of the two owns part of the other | 10 percent or more | 1 to under 10 percent, or a stake whose size nobody prints | under 1 percent | none found |
| **A customer**, what the tested lab pays the tester, as a share of the tester's revenue | 10 percent or more | 1 to under 10 percent | under 1 percent, or a sum that nobody prints | none found |
| **A supplier**, what the tester needs from the tested lab: chips, computing, cloud, models, a shop | the tester's own paper names it as a supplier that it relies on, or it brings a third or more of the tester's contracted computing | a contract of a billion dollars or more, with others in use | smaller | none found |

**A tester is barred when one of the three is a 3, or when two of them are 2 or more.** A pair has money in the way when at least one of its two directions is barred.

The line of 10 percent is the one at which an American company has to disclose a customer. The rule was written down before the ties were scored. One point was settled afterwards: models that a tester buys from the tested lab count as supply, too. It changes none of the ten.

How firm is the ten? Where the evidence leaves room, a score has a low and a high value beside it, and `build/count.py --shake` draws all of them 10,000 times. Eight of the ten pairs are barred in every single run, Anthropic and Nvidia in about 94 percent of them, SpaceX and Nvidia in about 82 percent. More pairs can come on top, Amazon and Nvidia most often, in about 44 percent. So the total is ten by the best value of each score, and between ten and thirteen in most of the runs.

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/count.py --shake
python3 -IB build/count.py --faults
```

The first puts the rule on all 168 scores, counts the pairs again, and holds this page and the words of the card against the tables. Its last line is `count: PASS`. The second is the count with every uncertain score drawn by chance. The third puts mistakes into the tables, one after the other, and has to see each of them. They need nothing but Python. The words of the sources have to be read at their addresses.

## Who read it

The filings, the companies' pages and the press were read and scored by Claude, an AI model made by Anthropic, and Anthropic is one of the eight labs. Two more runs of Claude scored the pairs without seeing the first scores, and the middle value counts. A further run held the finished statements against the saved pages. So please open [Anthropic's prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) yourself and search it for "14.6% and 13.4%".

## Draw the card again

```sh
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, holds the words and colors of the card against the tables, and lets Chrome or Chromium make the picture out of [build/card.html](build/card.html). The last line is `card: PASS`. The card was made with Google Chrome 159. Another version can move single pixels. A black box is a lab whose strongest model is closed, a white one a lab whose strongest model anybody can download. The fonts are Inter and Newsreader, their licences are in `build/fonts`.
