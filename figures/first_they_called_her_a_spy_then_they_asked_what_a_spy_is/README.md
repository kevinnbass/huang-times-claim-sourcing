# First they called her a spy. Then they asked what a spy is.

![First they called her a spy, then they asked what a spy is: headlines of The New York Times on Jensen Huang from October 29 to November 13, 2026](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

On November 8, 2026 The New York Times ran the headline "Rubio Warned Officials About Nvidia Chief's Entanglement With Chinese Spy". Five days later, one day after Jensen Huang had resigned from Nvidia, it ran "Nvidia Scandal Prompts Questions of What It Means to Be a Spy".

| Day | What happened | Paper |
|---|---|---|
| October 29 | "Nvidia Chief, Jensen Huang, Is Seen as Target of Chinese Spy Plot" | [The Times](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html) |
| November 6 | "China's Top Spy Agency Recruited Woman Who Targeted Jensen Huang" | [The Times](https://www.nytimes.com/2026/11/06/us/politics/chinese-spy-agency-nvidia-jensen-huang.html) |
| November 8 | "Rubio Warned Officials About Nvidia Chief's Entanglement With Chinese Spy" | [The Times](https://www.nytimes.com/2026/11/08/us/politics/rubio-nvidia-ceo-chinese-spy.html) |
| November 12 | Huang resigns | [The Times](https://www.nytimes.com/2026/11/12/technology/nvidia-jensen-huang.html) |
| November 13 | "Nvidia Scandal Prompts Questions of What It Means to Be a Spy" | [The Times](https://www.nytimes.com/2026/11/13/us/politics/nvidia-alice-huang-spy-china.html) |
| November 25 | The FBI's reading: the intelligence doesn't make her an officer or an asset of Chinese intelligence, by two people briefed on it | [Reuters](https://whbl.com/2026/11/25/exclusive-us-officials-divided-over-chinese-spying-allegations-following-jensen-huangs-return/) |
| December 6 | Attorney General Todd Blanche: "I don't even know that she is a spy" | [CBS News, transcript](https://www.cbsnews.com/news/todd-blanche-attorney-general-face-the-nation-transcript-12-06-2026/) |

[The headlines of the eleven reports up to November 12 and of two later articles, with the words spy and suspected](tables/the_headlines.tsv) · [The words on the card](tables/the_card.tsv)

## What speaks against a big reading

1. **Other headlines of the paper say "Suspected".** "Nvidia Opens Investigation Into Jensen Huang's Relationship With Suspected Chinese Spy" ran on November 8, too, and "Nvidia CEO Jensen Huang Told Trump He Did Not Know Chinese Woman Was Suspected Spy" on November 9. Neither is on the card. Two videos of the paper say it as well: "[Trump Says Nvidia Chief Was Unaware Chinese Woman Was Suspected Spy](https://www.nytimes.com/video/technology/100000011274337/nvidia-jensen-huang-affair-spy-trump-china.html)" (November 10) and "[How a Suspected Chinese Spy Gained Access to Nvidia Chips](https://www.nytimes.com/video/business/100000011273241/alice-huang-nvidia-china-spy.html)" (November 11).
2. **The Times didn't take the claim back on November 13.** Its article says that U.S. intelligence agencies "have confidence in their information about her interactions with Chinese intelligence services", and that she was apparently no trained officer "but rather an "asset"".
3. **On November 24 the officials did not dispute that she passed intelligence back.** They told Congress that there was no evidence the agency directed her to start the affair, says [the Times](https://www.nytimes.com/2026/11/24/us/politics/intelligence-nvidia-affair-congressional-briefing.html).
4. **Officials disagree.** Reuters reports that some read her contact with the agency as cooperation. By the same report the CIA says that the reporting doesn't clearly show that she had sensitive national security information or passed any to China, and leaves open that new evidence may come. The FBI's and the CIA's reading comes from people who aren't named, either.
5. **Huang resigned over more than this.** The Times had reported a second affair the day before, and its article of November 13 says that the board acted "not just because of the spying allegations". Huang was back on November 23.
6. **The case is open.** The FBI is investigating, and on December 6, 2026 she had not been charged ([CBS News](https://www.cbsnews.com/news/alice-huang-justice-department-investigation-foreign-agent-violations-nvidia/)). On December 17 Commerce Secretary Howard Lutnick told the Senate that he expects her to be indicted "very, very soon". The Attorney General said the same day that he was not aware of an imminent indictment ([TIME](https://time.com/article/2026/12/17/howard-lutnick-senate-testimony-nvidia-chip-diversions-to-china/)).

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py
python3 -IB build/draw_card.py --check
```

The first holds card, page and tables against each other, the last line is `count: PASS`. The second draws the card again and compares every pixel, the last line is `SAME`. The headlines stand at the addresses in the tables. The articles themselves are the paper's and aren't copied here. Who the eleven reports up to November 12 have the claim from is counted on [another page](../the_times_cited_a_source_30_times_not_once_with_a_name/).
