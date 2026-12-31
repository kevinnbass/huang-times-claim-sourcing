# About 2,000 times in print. No outlet wrote: we saw the evidence.

![About 2,000 sentences print the claim that a woman close to Nvidia's CEO spied for China; in none does the outlet say that it saw the evidence. Below, a sentence of Reuters of November 10, 2026.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

From October 29 to November 14, 2026 news sites, papers, newsletters and blogs printed, in 2,005 sentences of the coverage that could be saved, the claim that a woman close to Jensen Huang, the head of Nvidia, spied for China. In none of them does the outlet say that it had seen the evidence itself.

| In the coverage saved | |
| --- | ---: |
| Sentences that print the claim | 2,005 |
| Articles they stand in | 897 |
| Outlets | 286 |
| Sentences that hedge it ("suspected", "alleged", "believed") | 1,564 |
| Sentences that state it flatly | 441 |
| Sentences that name no source, with none that clearly governs them in the paragraph | 969 |
| Of these, sentences that give no basis either | 904 |
| **Sentences in which the outlet says that it saw the evidence** | **0** |

[Every sentence by outlet, day, address and the words that carry the claim](tables/the_sentences.tsv)

[Reuters, November 10, 2026](https://www.reuters.com/business/finance/alice-huang-chinese-businesswoman-tied-nvidia-ceo-went-finance-chips-2026-11-10/), told its readers: "Reuters could not independently verify the intelligence allegation, which China has denied." Others wrote so, too. [Global News, November 9](https://globalnews.ca/news/12142612/nvidia-affair-china-espionage-explainer/): "Global News has not independently verified the New York Times reporting."

The New York Times had the story first, on [October 29](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html). Huang [resigned on November 12](https://www.nytimes.com/2026/11/12/technology/nvidia-jensen-huang.html), after a report of a second affair, too. Nvidia announced [on November 23](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director) that "Jensen Huang has been reinstated as President and Chief Executive Officer and as a member of the Board."

## How it was counted

1. **The start** is the public table [Follow a claim](https://github.com/kevinnbass/huang-claims-who-said-what), in which automated readers coded each sentence twice and a third settled the differences. In the coverage it has 2,917 sentences that hedge or state that she worked for Chinese intelligence, or what a government concluded about that. Posts on X, Wikipedia, think tanks and the statements of companies and officials are left out.
2. **A stricter count.** A row stays only if a sentence of its own in the saved page has the row's words and names spying or intelligence work, China or a foreign power, and the woman or the affair. 2,005 of the 2,917 stay. The rest are looser, or a program couldn't match the sentence. A random 60 of the 2,005 were read one by one, and a few of them speak of a plot or a target rather than of her. That's why it says "about 2,000".
3. **A second search for the zero.** A program went through 1,212 saved pages for phrases such as "seen by", "reviewed by", "obtained by", "we have seen" or "a copy of the memo" near words on the case. It found [97 different places](tables/the_97_places.tsv). None is an outlet that says it saw evidence that she spied.

What outlets did say they had seen: Huang's message to the staff, trade and company papers, a photo and footage of the two together, her travel records and a business card. Of a video of the second affair the Times wrote that it "has not seen the video".

## What speaks against a big reading

1. **An outlet can have seen something and not say so.** The count is of what they wrote.
2. **The claim isn't shown to be false here.** The outlets put it to American officials and intelligence.
3. **Most of the sentences hedge.** 1,564 of 2,005 say "suspected", "alleged", "believed" or the like.
4. **Many repeat the first reports.** A sentence without a source can stand in an article that names one elsewhere.
5. **Officials read the intelligence differently.** [Reuters, November 25](https://whbl.com/2026/11/25/exclusive-us-officials-divided-over-chinese-spying-allegations-following-jensen-huangs-return/), from people who aren't named: in the FBI's reading it doesn't show that she is an officer or an asset of Chinese intelligence. Some officials read her contact with the agency as cooperation.
6. **The case is open.** On December 5, 2026 CIA Director John Ratcliffe spoke of "national security concerns" and didn't want to give "a classified answer in an unclassified setting" ([Fox Business](https://www.foxbusiness.com/politics/cia-director-pressed-nvidia-ceo-jensen-huangs-security-clearance-china-concerns)). On December 17, 2026 Commerce Secretary Howard Lutnick told senators that he believed she "would be indicted by the Department of Justice "very, very soon."" The Attorney General said the same day that "he was not aware of an imminent indictment" ([TIME](https://time.com/article/2026/12/17/howard-lutnick-senate-testimony-nvidia-chip-diversions-to-china/)). More on what officials said stands on [the page on the Times's headlines](../first_they_called_her_a_spy_then_they_asked_what_a_spy_is/).
7. **It ends on November 14, 2026,** and isn't all of the press.

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
```

It counts the tables again, holds them against this page and draws the card again. Success ends with `count: PASS`. With `--papers FOLDER` it also finds each quotation in its paper and each of the 2,005 rows in the public table. [Addresses and file hashes](sources.tsv).
