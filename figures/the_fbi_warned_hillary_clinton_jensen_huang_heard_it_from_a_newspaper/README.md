# The FBI warned Hillary Clinton. Jensen Huang heard it from a newspaper.

In October 2015 the FBI called Hillary Clinton's lawyers in and told them that a foreign government was trying to influence her. Its investigation was still open. By the FBI's own record, the section chief said that the information was "sufficiently reliable and serious that the FBI had a duty to warn".

About ten years later American intelligence believed that a businesswoman close to Jensen Huang, the head of Nvidia, was passing information to Beijing. People briefed on the surveillance told The New York Times that he got no warning about her. He told people around him that he first heard of it when the paper asked his company for comment.

![Two passages of the FBI's memo with the key words marked: "so Ms. Clinton could take appropriate action to protect herself" and "sufficiently reliable and serious that the FBI had a duty to warn"](CARD.png)

The second card sets the FBI's words beside what the newspaper wrote of Huang on November 14, 2026: "For reasons that remain unknown, government officials didn't tell Mr. Huang about the intelligence."

![The FBI's memo of 2015, marked "sufficiently reliable and serious that the FBI had a duty to warn", above the sentence of The New York Times, marked "didn't tell Mr. Huang"](CARD_2.png)

## The FBI's memo

| What | Where |
|---|---|
| The FBI told the lawyers "so Ms. Clinton could take appropriate action to protect herself" | [page 2](sources/fbi_memo_page_2.png), SENATE-FISA2020-001322 |
| "the FBI has an ongoing investigation"; "a duty to warn" | [page 3](sources/fbi_memo_page_3.png), SENATE-FISA2020-001323 |
| The whole file, a letter of two pages and 16 pages of FBI papers, as the Justice Department sent it to the Senate on Aug. 21, 2020 | [judiciary.senate.gov](https://www.judiciary.senate.gov/download/2020-08-21-submission-sjc-ssci) |

The government blacked out the country and the names of the lawyers.

## Jensen Huang

| What | Who reports it |
|---|---|
| No warning about her; officials didn't believe, at the time of the first briefing, that he knew what she was doing | [The New York Times, Oct. 29, 2026](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html) |
| No warning about her from American intelligence, by an official | [New York Post, Nov. 24, 2026](https://nypost.com/2026/11/24/us-news/rubio-jensen-huangs-nvidia-as-malign-influence-before-ouster/) |
| Nvidia's answer before the story ran: if anybody was a threat to American industry, the government "would let us know" | [The New York Times, Oct. 29, 2026](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html) |
| The first he had heard of the government tracking his relationship with her, he told people around him | [The New York Times, Nov. 14, 2026](https://www.nytimes.com/2026/11/14/technology/jensen-huang-nvidia-board.html) |
| The paper's reporters had been hearing tips and dug for several months | [The New York Times, Nov. 18, 2026](https://www.nytimes.com/2026/11/18/insider/nvidia-jensen-huang-spying-plot.html) |
| In July 2023 the heads of the CIA and of national intelligence briefed him and other chief executives on China and Taiwan | [The New York Times, Feb. 24, 2026](https://www.nytimes.com/2026/02/24/technology/taiwan-china-chips-silicon-valley-tsmc.html) |

## What this doesn't show

- That the FBI told Nvidia nothing at all. Reuters reported on Nov. 25, 2026 that the FBI had given Nvidia's leaders at least two briefings on Chinese spying. The report doesn't say whether they were about her, or whether Huang was there ([copy in The Straits Times](https://www.straitstimes.com/world/united-states/us-justice-department-did-not-open-probe-into-jensen-huang-before-reinstatement-sources-say)).
- That a rule was broken. The FBI wrote to the Senate in October 2017 that it "does not maintain a specific policy governing when such briefings are to be provided" ([Senators Grassley and Johnson, Oct. 16, 2019](https://www.grassley.senate.gov/news/news-releases/2020-election-draws-near-senators-seek-accounting-fbi-s-use-defensive-briefings)). A warning can also give a surveillance away.
- That the woman was a spy. China denies it, and American officials disagree on what the intelligence means.
- Who gave the newspaper the tips. It says "sources". Its story of October 29 rests on "people briefed on the surveillance".

More in [LIMITS.md](LIMITS.md).

## Files and how to check

- `sources/quotations.tsv`: each quotation with its paper, its day, its page and its address. `sources/fbi_memo_page_2.png` and `sources/fbi_memo_page_3.png`: the two pages of the memo. `sources.tsv`: the papers.
- `python3 build/count.py --check` tests that every quotation stands on this page, on the card or in LIMITS, and that the days are right.
- `python3 build/draw.py build/card.json OUT.png` draws the first card, with `build/card_2.json` the second, out of those files and the two crops in `build/crops/` (needs Pillow). The yellow is ours; the words and the black bars are the government's. Checksums: `sha256sum -c MANIFEST.sha256`.
