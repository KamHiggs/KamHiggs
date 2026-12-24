# The missing middle

**If a ticket returns to normal before you take over, should the escalation still be in your handoff?**

Kamden Higgs · Higgs AI · Descriptive replay of a public IT incident log

On 7 March 2016, one ticket recorded the following priorities.

![Moderate at 14:14. Critical at 16:18 and 16:23. Moderate at 16:46. Equal spacing represents consecutive observations.](priority.svg)

The assignment group, incident state and two change counters stayed the same across those four entries. A comparison at 14:14 and 16:46 would see all five fields agree. A colleague asking “Was it ever marked critical in between?” needs the history. The log shows **28 minutes between the first critical entry here and the next moderate one**. It cannot establish how long the underlying condition lasted, why someone changed the priority or who saw it.

We picked these four entries after the analysis. The study followed the same ticket from 14:14, its third recorded minute, all the way to closure. “Is it open and high priority?” went from **no** to **yes** to **no**. This is one of the 70 priority returns below. The full record changed because the ticket closed. What came back was the answer to a particular question.

## How often did an answer come back?

We used an anonymized ServiceNow log from one IT company. We asked four questions per selected ticket, starting at the third recorded minute. We checked those answers against every later recorded minute on the same ticket.

| What a handoff would show | Answers |
| --- | ---: |
| Different by the final entry | 12,200 |
| Same at both ends, changed in between | **195** |
| No change observed | 10,137 |
| Total | 22,532 |

Those 195 answers represent **0.87% of the questions**. They occurred on **192 of 5,633 selected tickets (3.41%)**. One ticket can contribute several answers. And if you only look at the 10,332 answers that *matched* at the two ends, 195 of those (1.89%) changed along the way.

| Question we designed | Changed and returned |
| --- | ---: |
| Which group owns this, or is the ticket closed? | 45 |
| Is it both open and high priority? | 70 |
| What are the reassignment and reopening counts? | 0 |
| What do two preselected fields say together? | 80 |

We treated Closed, Canceled and Resolved as closed, and priorities 1 and 2 as high. For the fourth question, a deterministic function of the ticket identifier selects one of ten pairs from the five fields. This artificial question tests a composite answer. Some pairs overlap the other questions. These measurements share data and cannot be counted as independent trials.

## What would change in your system?

- **Service desk.** A current status can answer “Who owns this now?” Keep the first intervening escalation and its time if the next shift must also know what happened overnight.
- **Release engineering.** A replacement approval can have identical wording. [Test whether a worker holding the old approval can still act](https://github.com/KamHiggs/right-to-act).
- **Equipment review.** An inspection report may remain intact after a setting changes. [Check which test still applies to the replacement](https://github.com/KamHiggs/higgs-camera-change-review/blob/inventree-v0.1.3-correction.1/docs/DEMONSTRATION.md).

The last two are separate simulations. The ticket log gives us a concrete failure mode to test. It tells us nothing about losses, real missed notifications, how common this is at another company or whether a specific product would have helped.

## Reproduce the count

1. Download the original ZIP from [UCI dataset 498](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log). Keep it zipped.
2. Save [recount.py](recount.py). Run it locally with Python 3.10 or newer. It reads the file and prints aggregate counts. No network or third-party packages are needed once you have both files.

~~~sh
python3 -IBS recount.py /path/to/uci-download.zip
~~~

The output should include `illustrated_priority_returns` equal to 1. That check finds the illustrated sequence, confirms the other four fields stayed fixed during it and checks the final closed state. It has no effect on which tickets qualify.

The ZIP SHA-256 is `6294e29a311647306bfdfc85783f7df66517c197b9cd49aa5ee36ba9c525d1d6`. The script stops on a different file. It groups 141,712 events by ticket and recorded minute, keeping the highest modification count within each minute. Of 24,918 tickets, 16,921 had fewer than six distinct minutes. Another 2,364 lacked complete usable fields. That selection favors longer histories. The third observation can be days after the first. We infer neither a time zone nor events between observations.

**Source and credit.** C. Amaral, M. Fantinato and S. Peres (2018), [Incident management process enriched event log](https://doi.org/10.24432/C57S4H), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Higgs AI selected the illustrated observations, grouped and filtered the records and designed the questions, counts and graphic.

[Back to Kamden’s work](../README.md)
