# The C.I.A. director never said yes. The Times printed "Confirms".

**On December 5, 2026, Bret Baier of Fox News put it to C.I.A. Director John Ratcliffe that Alice Huang "had contact with the biggest Chinese spy agency": "Is that correct?" Ratcliffe: "I don't want to give a classified answer in an unclassified setting." The headline in The New York Times: "C.I.A. Chief Broadly Confirms Alice Huang's Ties to Chinese Intelligence". Further down, the article says: "While he answered more generally, the meaning of his comments was clear."**

Alice Huang is a former executive of Megaspeed, a major customer of Nvidia.

![The question to the C.I.A. director, two of his answers, and the headline and one sentence of The New York Times](CARD.png)

## The exchange, from the forum's own recording

> **Bret Baier:** "Speaking of China, Jensen Huang told the Senate Thursday, he believes Nvidia chips are being smuggled into China. U.S. intelligence calls Alice Huang someone who is a Chinese national who had contact with the biggest Chinese spy agency. Is that correct?"
>
> **John Ratcliffe:** "I want to be careful. I don't want to give a classified answer in an unclassified setting. And I've briefed the Gang of Eight on this issue."

He says that the C.I.A. "did exactly what you'd want, which is identify national security concerns and make sure policymakers are aware of them". Then:

> "any Chinese national is subject to Chinese laws, like military-civil fusion laws and other things, where they're required to share information with Chinese intelligence services and the Chinese government. So we track that, and so in the course of that we became aware of this, and it's a concern, and that's why policymakers were briefed on that".

Ratcliffe never says her name in the whole talk. The contact with the spy agency stands only in Baier's questions. "Um" and doubled words are left out here. The recording is the Reagan Foundation's; the passage begins at 5:52:51.

## What the Times made of it

- The headline, and the same verb in the first sentence: he "broadly confirmed the ties".
- "While he answered more generally, the meaning of his comments was clear."
- It says that he "chose his words carefully so as not to divulge classified material". The sentence in which he declines to give a classified answer isn't quoted.
- It writes that the agency "tracked those contacts". In the recording, "so we track that" follows the sentence on any Chinese national.

## The next morning

Attorney General Todd Blanche on CBS, December 6: "I don't even know that she is a spy, right? So there's assumptions baked into a lot of these inquiries that assume she is a spy." He added that this is an assumption that "should not be made".

Margaret Brennan of CBS then said that the C.I.A. had "identified national security concerns and briefed policymakers on them in regard to this contact". Blanche: "Absolutely. But the national concerns he was talking about are the fact that there are potentially servers that Nvidia is making that are not allowed to go to China that end up in China." Baier's question had held both, the smuggled chips and Alice Huang. That is Blanche's reading; what speaks against it stands below.

## What speaks against it

- **Ratcliffe didn't deny it.** He said "we became aware of this, and it's a concern", in answer to a question about her.
- **He let a premise stand.** Baier asked next what would happen to him over "a secret affair with a Chinese national in contact with a top Chinese spy agency". Ratcliffe: "probably the same thing that's happening to Jensen right now." He added that he would "absolutely" have to disclose such a relationship.
- **Later in the same exchange he spoke of a U.S. person.** Asked about "this particular incident, the security clearance", Ratcliffe said that when intelligence "ends up potentially involving a U.S. person, it's hands off for the agency", and that the C.I.A. "then turned that over". That fits Jensen Huang and the contact better than servers.
- **CBS read him much the same way as the Times.** Brennan at the top of the show: "The CIA director yesterday said that his agency had identified Nvidia CEO's contact with Alice Huang, then running Megaspeed, as a national security concern."
- **Several agencies.** He said that multiple agencies had supplied intelligence, and that policymakers were briefed.
- **The Times printed the general sentence, and the word "broadly".** A reader of the whole article could see that the answer was general.
- **The Attorney General cleared nobody.** On [NBC](https://www.nbcnews.com/meet-the-press/transcripts/meet-press-december-6-2026-rcna613090) the same day: "I'm not ruling in or out anything." On CBS Senator Mark Warner said: "There are ongoing FBI investigations involving Ms. Huang."

More in `LIMITS.md`.

## Files and how to check

- `tables/side_by_side.tsv`: 14 short quotations with day, speaker, subject and address.
- `sources.tsv`: the sources. `sources/quotations.tsv`: what the table is made from.
- `python3 build/count.py --check` makes the table again and stops on a change. With `film=FILE` and so on it looks up each quotation in a page or transcript that you saved yourself.
- `python3 build/draw.py` draws the card (needs Pillow).

## Sources

1. Ronald Reagan Presidential Foundation, its own recording of the forum, December 5, 2026, from 5:52:51: https://www.youtube.com/watch?v=ZyBm7-LrNq4&t=21171s
2. Memeorandum, December 6, 2026, 9 AM, with the headline: https://www.memeorandum.com/261206/h0900
3. The New York Times, December 5, 2026: https://www.nytimes.com/2026/12/05/us/politics/ratcliffe-cia-alice-huang-chinese-intelligence.html
4. CBS News, "Face the Nation", December 6, 2026: https://www.cbsnews.com/news/todd-blanche-attorney-general-face-the-nation-transcript-12-06-2026/
5. RedState, December 6, 2026, printed the answer almost word for word: https://redstate.com/jenvanlaar/2026/12/06/cia-director-ratcliffe-weighs-in-on-alice-huangs-connection-to-the-chinese-government-n2210183
6. Fox Business on the same interview: https://www.foxbusiness.com/politics/cia-director-pressed-nvidia-ceo-jensen-huangs-security-clearance-china-concerns
