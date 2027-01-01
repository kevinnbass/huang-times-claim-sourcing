# The Times's Nvidia story left out the Attorney General's doubt

**On December 6, 2026, The New York Times quoted what Attorney General Todd Blanche had said that day about Alice Huang: "I don't even know that she is a spy". On December 30, Part 2 of its series on Nvidia and Megaspeed told readers of "the U.S. government's assessment that Ms. Huang had fed information to Beijing". Part 2 has neither his name nor the words "attorney general". On December 6 he had also been asked on NBC if the U.S. government believes that she is a Chinese intelligence asset, and he had said: "No, not that I know of." He said that what he knew about her came from a newspaper. Asked if he ruled it out: "I'm not ruling in or out anything."**

Alice Huang is a former executive of Megaspeed, a major customer of Nvidia.

![Three dated quotations: NBC's question and the Attorney General's two answers of December 6, 2026; his words in the Times of that day; the Times's sentence of December 30, 2026](CARD.png)

## The exchange on NBC's "Meet the Press", December 6, 2026

> **Kristen Welker:** "Does the U.S. government believe Alice Huang is a Chinese intelligence asset?"
>
> **Todd Blanche:** "No, not that I know of." He goes on: "I don't know her." And: "what I know about her is that a New York Times, I think it was New York Times, a newspaper has said they spoke with somebody who heard something and saw something". And: "I cannot operate based upon a news story."
>
> **Kristen Welker:** "But do you rule out that she could be an intelligence asset?"
>
> **Todd Blanche:** "I'm not ruling in or out anything. But my point is that it's unfair to the process."

He adds that it is unfair "to assume something is true because of a single or a series of news articles". The whole exchange is in NBC's transcript.

## The Times, December 6, 2026

> "Blanche Says There Is No Evidence Nvidia C.E.O. Was National Security Risk"

> "I don't even know that she is a spy," the attorney general said on Sunday

The headline is about Jensen Huang, the line under it about Alice Huang. Both stand on Memeorandum's page of that evening.

## The Times, December 30, 2026

> "Despite the U.S. government's assessment that Ms. Huang had fed information to Beijing, Mr. Huang said he didn't 'believe she is a Chinese intelligence asset.'"

Part 2 also prints President Trump's words "I don't know that she is a spy".

## Two things that are not the same

Being an asset is one thing, and passing information is another. NBC asked about an asset. The Times's sentence of December 30 is about information. `tables/who_said_what.tsv` says for each quotation which of the two it is about.

## What speaks against it

- **The Times did report his doubts, on December 6.** The finding here is about Part 2 of December 30 alone.
- **He did not clear her.** "I'm not ruling in or out anything."
- **He said that he doesn't know her**, and he spoke of "ongoing investigations" in the same interview.
- **He would not speak about classified papers.** Welker said that NBC News had reported a memo by Secretary of State Marco Rubio that called her a Chinese intelligence asset. Blanche: "I will not talk about a classified document to the extent it exists or doesn't exist."
- **The Justice Department isn't the C.I.A.** On December 5, C.I.A. Director John Ratcliffe was asked about reports that she had contact with the biggest Chinese spy agency. He said that the intelligence community did what one would want, "identify national security concerns and make sure policymakers are aware of them, and we did that". He added: "it's a concern". The Times's headline on it: "C.I.A. Chief Broadly Confirms Alice Huang's Ties to Chinese Intelligence".
- **He may have known more than a newspaper report.** Reuters, from two people familiar with the conversations: "Trump convened Vance, Blanche and Clayton in conversations about the intelligence". What he was told about Alice Huang, Reuters doesn't say. Before he was Attorney General, Blanche was a lawyer of President Trump's.
- **Part 2 doesn't hide that there is doubt.** It prints the president's and Jensen Huang's, and it speaks of divisions in the administration over a conclusion by U.S. intelligence about her contact with China's main spy agency.
- **On passing information, reports point both ways, and both rest on unnamed people.** Reuters: the C.I.A. says that the reporting "does not show clearly that she was in possession of sensitive national security information or was passing such information to China, but has left open the possibility that new evidence may emerge". The Times, as quoted by Fortune: officials who briefed congressional staff "did not dispute that she passed intelligence back to the agency".

More in `LIMITS.md`.

## Files and how to check

- `tables/who_said_what.tsv`: 15 short quotations with day, speaker, subject and address.
- `sources.tsv`: the six sources. `sources/quotations.tsv`: what the table is made from.
- `python3 build/count.py --check` makes the table again, counts the days and stops on a change. With `nbc=FILE` it also looks up each quotation in a transcript that you saved yourself.
- `python3 build/draw.py` draws the card (needs Pillow).
- For Part 2, open the article and search it for "Blanche" and "attorney general".

## Sources

1. NBC News, "Meet the Press", transcript of December 6, 2026: https://www.nbcnews.com/meet-the-press/transcripts/meet-press-december-6-2026-rcna613090
2. The New York Times, Part 2 of its series on Nvidia and Megaspeed, December 30, 2026: https://www.nytimes.com/2026/12/30/technology/nvidia-jensen-huang-megaspeed-spy-trump.html
3. Reuters in The Straits Times, November 26, 2026: https://www.straitstimes.com/world/united-states/us-officials-divided-over-chinese-spying-allegations-following-jensen-huangs-return
4. Fortune, November 25, 2026: https://fortune.com/2026/11/25/congress-briefed-links-jensen-huang-nvidia-affair-china-intelligence/
5. Memeorandum, December 6, 2026, 7 PM, with the Times's article of that day: https://www.memeorandum.com/261206/h1900
6. RedState, December 6, 2026, with John Ratcliffe's words at the Reagan National Defense Forum: https://redstate.com/jenvanlaar/2026/12/06/cia-director-ratcliffe-weighs-in-on-alice-huangs-connection-to-the-chinese-government-n2210183
