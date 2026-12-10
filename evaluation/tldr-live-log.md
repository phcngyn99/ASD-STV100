# tldr live test log (skill 0.1.9, plugin v0.2.4)

Runner: `opencode run "<question>"` in the neutral tmux directory; replies captured and ANSI-stripped.
Verdicts: lead-alone = the first reply line contains only the lead word/phrase.

| # | Class | Question | First line (verbatim) | Lead-alone | Table | Bullets |
|---|---|---|---|---|---|---|
| 1 | yes-no | Is Python interpreted or compiled? | Captain — both, in sequence: CPython compiles | N | Y | 2 |
| 2 | yes-no | Is HTTPS encrypted end to end? | **No.** HTTPS encrypts between your device an… | N | Y | 2 |
| 3 | yes-no | Can Git work without a remote? | Using $tldr to answer the essentials first. | N | Y | 0 |
| 4 | yes-no | Is HTML a programming language? | Using $tldr to present the essentials first. | N | Y | 3 |
| 5 | yes-no | Does SSH use port 22 by default? | Using tldr to answer essentials-first; loadin… | N | Y | 2 |
| 6 | yes-no | Is a byte always 8 bits? | No. A byte is the smallest addressable unit o… | N | Y | 1 |
| 7 | yes-no | Can JSON represent comments? | Using $tldr to answer with the essentials fir… | N | Y | 1 |
| 8 | yes-no | Is localhost traffic encrypted by default? | No, Captain. Localhost traffic is not encrypt… | N | Y | 3 |
| 9 | yes-no | Does DNS mainly use TCP? | Using $tldr to give the essentials-first answ… | N | Y | 1 |
| 10 | yes-no | Is YAML a superset of JSON? | **Yes — for YAML 1.2: the spec makes every JS… | N | Y | 3 |

Findings: tables 10/10; bullets within limit 10/10; **lead-alone 0/10** — two systematic patterns:
(A) verdict word with an attached sentence or a "Captain —" address (5/10, traces to the global AGENTS.md address rule);
(B) skill-announcement preamble "Using $tldr …" (5/10).
Improvement cycle required per the loop rule.
