# "A spy, basically." After the break: "We haven't seen the surveillance."

**On November 10, 2026, The Daily, the podcast of The New York Times, told the story of Nvidia's chief executive Jensen Huang and Alice Huang. In the first half a Times reporter summed up what U.S. intelligence had determined about her with "A spy, basically." After the break the same reporter said, on what she could have learned through Huang: "We don't know, we haven't seen the surveillance."**

![Five places of the show on a line from its first minute to its last: a woman that U.S. officials say is a Chinese spy; A spy, basically; the break; We don't know, we haven't seen the surveillance; He's been compromised](CARD.png)

## The places, in the order of the show

| Minute | Who | The words | What stands around them |
|---|---|---|---|
| 0:43 | host, introduction | "a woman that U.S. officials say is a Chinese spy" | the host says that Jensen Huang came to admit an affair |
| 11:23 | reporter | "a Chinese asset" | the reporter: U.S. intelligence services have determined it |
| 11:31 | host | "A spy." | the sentence on the asset |
| 11:32 | reporter | "A spy, basically." | the two words of the host |
| 11:45 | break | the first break |  |
| 12:01 | host | "this woman that they suspect is a Chinese spy" | the host, after the break, on the intelligence community |
| 14:09 | reporter | "We don't know, we haven't seen the surveillance" | the reporter lists what she could have had access to through Jensen Huang |
| 22:18 | reporter | "has not changed" | on the position of Jensen Huang on selling chips to China |
| 28:03 | reporter | "He's been compromised." | the host asks what the damage would be if she had learned little and had not moved his policy |

The show: "Secrets, Chips and Spycraft: The Nvidia C.E.O. Scandal", The Daily, [November 10, 2026](https://www.nytimes.com/2026/11/10/podcasts/the-daily/nvidia-jensen-huang-affair-chinese-spy-trump.html). Only the words in the table are quoted here. They were checked against the sound of the version on the paper's own [YouTube channel](https://www.youtube.com/watch?v=raFEJooD9UA), 31 minutes and 44 seconds long; the podcast has 33:33, so the same words can come a little later there.

In its own notes to the episode the paper calls her "a woman who has been determined by U.S. officials to be a spy".

## What was reported two weeks later

Reuters, [November 25, 2026](https://whbl.com/2026/11/25/exclusive-us-officials-divided-over-chinese-spying-allegations-following-jensen-huangs-return/), from people who aren't named: senior officials at the White House, the FBI and the CIA "have debated that question in recent days". The FBI assessed that the intelligence "does not show that Alice Huang is either an officer or an asset of Chinese intelligence". The CIA "says the reporting does not show clearly that she was in possession of sensitive national security information or was passing it to China, but has left open the possibility that new evidence may emerge".

The other side stands in the same article: some officials believe that her contact with the Chinese spy agency "is indicative of her cooperation with Beijing even if US intelligence doesn't show her passing information", and a classified memo by Secretary of State Marco Rubio indicated that China's spy agency had recruited her, "potentially as an asset", as the Times had reported before.

## What speaks against a big reading

- **The reporter was passing on what officials had concluded.** The sentence right before "A spy, basically." says that U.S. intelligence services had determined that she is a Chinese asset.
- **The sentence on the surveillance stands where the show speaks of her access to Huang.** It isn't a verdict on the whole report.
- **The introduction names the officials,** and the show says that China denies it. After the break the host says "suspect", too (12:01).
- **The doubt came after the show.** Reuters wrote that the different views "were not formally discussed or debated inside the administration prior to Huang's ousting from Nvidia", and that was two days after the show. So nobody can blame the show for leaving it out.
- **The host also speaks of "this spy"** in the first question (1:28). In the sound that sentence can be read with "it feels like" in front of it, so it isn't on the card.
- **The case is open.** On December 5, 2026, C.I.A. Director John Ratcliffe spoke of "national security concerns" and didn't want to give "a classified answer in an unclassified setting" ([Fox Business](https://www.foxbusiness.com/politics/cia-director-pressed-nvidia-ceo-jensen-huangs-security-clearance-china-concerns)). The Times wrote two days later that Ratcliffe "broadly confirmed" that Alice Huang "had ties to Chinese intelligence" ([December 7, 2026](https://www.nytimes.com/2026/12/07/business/dealbook/tesla-spacex-merger-end.html)). On December 6 Attorney General Todd Blanche said: "I don't even know that she is a spy" ([CBS News](https://www.cbsnews.com/news/todd-blanche-attorney-general-face-the-nation-transcript-12-06-2026/)).
- **The Times wrote three days later what it means to be a spy.** That stands on [the page on its headlines](../first_they_called_her_a_spy_then_they_asked_what_a_spy_is/).

More in [LIMITS.md](LIMITS.md).

## How to check

Open the show at the address above and listen at the minutes in the table. `python3 build/count.py --check` holds this page against `tables/the_places.tsv`, `python3 build/draw.py` draws the card again (needs Pillow). Addresses: [sources.tsv](sources.tsv).
