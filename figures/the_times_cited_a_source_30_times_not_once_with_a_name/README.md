# The Times cited a source 30 times. Not once with a name.

![The Times cited a source 30 times, not once with a name: 13 squares for people it doesn't name, 7 for the Times quoting the Times, 6 for U.S. intelligence with no agency named, 4 for intelligence or a memo it describes, 0 for a named person or an agency on the record](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

We counted eleven of The New York Times's reports, from October 29 to November 12, 2026, on Jensen Huang and a woman who, the reports say, worked for Chinese intelligence. In 22 sentences the eleven state that claim. In those sentences there are 30 places where the Times says who it has it from.

| Who the Times has it from | Places |
|---|---:|
| People it doesn't name | 13 |
| The Times, quoting its own earlier report | 7 |
| A conclusion of U.S. intelligence, no agency named | 6 |
| Intelligence or a memo that it describes | 4 |
| A named person, or an agency on the record | 0 |

[All 30 places, with the day, the report and its words](tables/the_30_places.tsv)

## What speaks against a big reading

1. **Unnamed sources can be right.** Reporting on classified intelligence often rests on them. The count says who is named, not who is right.
2. **Two named people react to the claim** in the eleven reports. A former CIA analyst says why somebody would want to influence Huang. Representative Michael McCaul takes it as true: "This is a classic move from the CCP's playbook". The Times doesn't give either of them as its source for it, so they stand in none of the 30.
3. **No other paper and no other story was counted.** The page doesn't say that this is unusual.
4. **The case is open.** On December 5, 2026 CIA Director John Ratcliffe spoke of "national security concerns" and didn't want to give "a classified answer in an unclassified setting" ([Fox Business](https://www.foxbusiness.com/politics/cia-director-pressed-nvidia-ceo-jensen-huangs-security-clearance-china-concerns)). On December 6 Attorney General Todd Blanche said: "I don't even know that she is a spy" ([CBS News, transcript](https://www.cbsnews.com/news/todd-blanche-attorney-general-face-the-nation-transcript-12-06-2026/)). The FBI is investigating, and on December 6 she had not been charged ([TechRepublic](https://www.techrepublic.com/article/news-alice-huang-doj-foreign-agent-probe/)).

## How it was counted

The 30 are the lines of [claims_lines.tsv](../../research/claims_lines.tsv) that both readers filed in the same way: the claim is that the woman worked for Chinese intelligence, the line states it, and the kind of source is the same. How the 345 lines of the eleven reports were read is on the [front page](../../README.md).

Corrected on December 30, 2026: the 30 places stand in 22 sentences. This page said 24 for some hours, because the program behind the table had cut two sentences in half, one in the report of November 7 and one in that of November 10.

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py
python3 -IB build/draw_card.py --check
```

The first counts the 30 again out of the repository's own table and holds them against this page, the last line is `count: PASS`. The second draws the card again and compares every pixel, the last line is `SAME`.
