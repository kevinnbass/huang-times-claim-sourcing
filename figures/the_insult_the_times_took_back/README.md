# The Times put an insult in Huang's mouth, then took it back

**On November 20, 2026, The New York Times had Nvidia's Jensen Huang say to Arthur Mensch, the head of the French AI company Mistral: "You're not even speaking human." On November 21 the paper corrected it. By its own correction, which rests on footage from the event, Huang said: "I want to say it in human words."**

The scene is a panel that Huang led at Nvidia's developer conference in San Jose, California, in March 2026.

![What the Times printed on November 20, 2026, its correction of November 21, and what the film of the scene has: Huang asks "Can I do that?" and Mensch answers "Please do."](CARD.png)

## The three versions

| Day | What it is | The words | What it rests on |
|---|---|---|---|
| November 20, 2026 | First version | "You're not even speaking human," Huang said at one point, before another panelist intervened. | "two people who watched the talk", named for the interruptions |
| November 21, 2026 | Correction | Based on footage from the event, Mr. Huang said, "I want to say it in human words," not "You're not even speaking human." | footage |
| November 21, 2026 | Corrected version | "I want to say it in human words," Mr. Huang said, after Mr. Mensch tried to explain an A.I. concept. | "footage of the talk" |

The accent stays in the corrected version: Huang "interrupted Mr. Mensch, taking issue with the Mistral chief executive's French accent".

On January 2, 2027, the page of The Philadelphia Inquirer, which had reprinted the article on November 20, had the first version and no correction.

## What the film has

MacGeneration, a French site, has a film of the scene in its article: a cut of 2 minutes and 27 seconds, in English. From 1:22 to 1:36:

> **Huang:** "... And conceptually, what Arthur just said is a very big deal, and I just want to, I want, I want to say it in, in human words. Can, can I do that?"
> **Mensch:** "Please do."
> **Huang:** "Okay."

"You're not even speaking human" isn't in this cut. The cut has changes of scene, so it speaks for this scene and not for the whole panel.

Before that Huang makes fun of the accent: "I promise you, you would have no clue what he's saying, because you still sound like French." And to Mensch: "I'm sitting next to you. I caught three words." Right after the lines above a panelist steps in: "And I think you're being a little unfair to Arthur".

## The day before

The newsletter Turing Post wrote on November 23 that its writer had been in the room in March. By that account a Times reporter asked the writer for footage of the panel the day before the story ran, and a few hours later about an "incident" on the stage. The writer's answer:

> "It was a joke, [...] yes, he was teasing him for his accent, and meanwhile he was also saying that Arthur is the smartest person on that stage."

The reporter's reply: "gotcha." Neither version of the scene mentions the joke or the praise. At [...] the reporter's first name is left out.

## What Mensch said later

By the same article CNBC asked Mensch in November 2026 about a return of Huang, who had just lost the top of Nvidia. In French translation: "Je serais très heureux de le voir revenir" (I would be very glad to see him come back).

## What the other side says

The paper corrected the quotation within a day, in plain words, at the foot of the article. It kept the scene, now on the film: Huang did interrupt Mensch and did take issue with his accent.

## What speaks against a big reading

- **It is one quotation.** The article rests on more than a dozen current and former employees, on court records and on two settlements. Nothing here speaks against that part.
- **He did mock the accent, and more than once.** By MacGeneration's account he told the room beforehand that it wouldn't understand a word, and asked it how many words it had understood.
- **Others on the stage stepped in.** By the same account the panelist Anjney Midha called Huang "un peu injuste" (a little unfair). The first version's "another panelist intervened" has support there.
- **Two French reports have the disputed line, too.** MacGeneration printed "Vous ne parlez même pas humain" as Huang's words on November 22; the film in the same article doesn't have it. MCETV, citing Le Figaro, has Huang say something like it on November 21 and gives the words on "human words" to Mensch. The film shows Huang saying them.
- **A man who watched the panel took it badly.** The first version quotes an AI researcher, until then an admirer of Huang: "what is happening right now that's causing you to attack this poor guy?"
- **The witness is one person, telling of private messages.** The same article defends Huang and attacks the Times's story. The account doesn't say that the reporter was asked about, or told, the words "You're not even speaking human".

More in `LIMITS.md`.

## Files and how to check

- `tables/side_by_side.tsv`: 19 short quotations with day, speaker, subject and address.
- `sources.tsv`: the sources. `sources/quotations.tsv`: what the table is made from. `sources/inquirer_passage.png`: two sentences of the reprint; the yellow is added.
- `python3 build/count.py --check` makes the table again and stops on a change. With `inquirer=FILE` and so on it looks up each quotation in a page that you saved yourself.
- `python3 build/draw.py` draws the card (needs Pillow).

## Sources

1. The New York Times, first version, reprinted by The Philadelphia Inquirer, November 20, 2026: https://www.inquirer.com/business/jensen-huang-nvidia-culture-20261120.html
2. The New York Times, November 20, 2026, with the correction of November 21: https://www.nytimes.com/2026/11/20/technology/jensen-huang-nvidia-culture.html
3. Turing Post, November 23, 2026: https://www.turingpost.com/p/america-needs-strong-leaders-for-an-age-of-abundance
4. MacGeneration, November 22, 2026, in French, with the film (https://cdn.mgig.fr/2026/11/mg-4df780b6-0a5d-4fef-9cd8.mp4): https://www.macg.co/video/2026/11/nvidia-quand-jensen-huang-humiliait-arthur-mensch-en-public-312565
5. MCETV, November 21, 2026, in French, citing Le Figaro: https://mcetv.ouest-france.fr/2026/jensen-huang-humiliait-arthur-mensch-mistral-ai/
6. Tech Times UK, which retells the article with the corrected words: https://www.techtimes.co.uk/nyt-reports-jensen-huang-nvidia-allegations-1810197
