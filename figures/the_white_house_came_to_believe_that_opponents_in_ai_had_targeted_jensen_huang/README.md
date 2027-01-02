# The White House came to believe that somebody in the AI industry had gone after Jensen Huang

People close to Vice President Vance told the Financial Times that the White House came to believe Huang, the head of Nvidia, "had been targeted by opponents in the AI industry because he championed open-source AI models". The New York Times wrote in December 2026 that "Nvidia's woes have quieted the tech industry's most influential proponent of open-weight models", and that new limits on them "would probably benefit companies like Anthropic".

![Two quotations. Financial Times: Huang had been targeted by opponents in the AI industry because he championed open-source AI models. The New York Times: more restrictions for open-weight models would probably benefit companies like Anthropic](CARD.png)

| What | Who reports it |
|---|---|
| What the White House came to believe, by people close to the vice president | [Financial Times, Nov. 24, 2026](https://www.ft.com/content/a1374617-d3a2-415a-8490-72b164eefc0e) |
| The President and the Vice President saw in Huang a champion of open models offering Americans "more control and lower costs" than closed ones | [Axios, Nov. 23, 2026](https://www.axios.com/2026/11/23/trump-vance-jensen-huang-nvidia-ceo-return) |
| Nvidia's woes quieted the strongest voice for open models. "More restrictions for open-weight models would probably benefit companies like Anthropic." | [The New York Times, Dec. 21, 2026](https://www.nytimes.com/2026/12/21/technology/nvidia-ai-open-weight-models-openai-anthropic.html) |

## What this doesn't show

- That any company or person in the AI industry did anything against Huang. It is a belief, told by people who worked for his return, and they named no opponents.
- That the industry was the only suspect. Axios reports that Huang's allies blamed people inside the government.
- That open models serve only the public. Nvidia earns on them, too: its chips run them.

More in [LIMITS.md](LIMITS.md).

## Files and how to check

- `sources/quotations.tsv`: each quotation with its paper, its day and its address. `sources.tsv`: the papers.
- `python3 build/count.py --check` tests that every quotation stands on this page or in LIMITS, and that the card carries the words of its two papers.
- `python3 build/draw.py build/card.json OUT.png` draws the card (needs Pillow). Checksums: `sha256sum -c MANIFEST.sha256`.
