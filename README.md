# Kamden Higgs

[![ORCID 0009-0008-4644-6274](orcid-link.svg)](https://orcid.org/0009-0008-4644-6274) · [Higgs AI](https://www.higgsaillc.com/) · [Engineering decisions](https://www.higgsaillc.com/engineering) · [Research](https://www.higgsaillc.com/research)

**The crew made the visit. The photo showed the wrong pump. What should the next shift still trust?**

In [Higgs State](https://github.com/KamHiggs/higgs-state), a separate log confirms the visit. The estimator puts the part on hold. The next technician needs a clear photo of the right nameplate. Our first reader could hide the warning. [See the regression test](https://github.com/KamHiggs/higgs-state/blob/v0.1.0/tests/test_reader.py#L65).

I founded Higgs AI. I build and test software that helps people and AI agents decide what to keep, what to recheck and who can act when the facts change.

## What could slip past your checks?

**On call · Would your handoff mention the escalation?** Look at the first and last entries on this real IT ticket. Now look at the middle two.

[![7 March 2016. Moderate at 14:14, Critical at 16:18 and 16:23, Moderate at 16:46. Recorded observations, spaced equally.](field-notes/priority.svg)](field-notes/missing-middle.md)

Of 24,918 tickets, 5,633 had enough usable history for our replay. On **70 of those tickets**, the answer to “Is it open and high priority?” changed and came back. A snapshot comparison would miss that change. [Check the data and rerun the count](field-notes/missing-middle.md).

**Automation · Approval was withdrawn, then reissued. Can a bot use its old copy?** In [420 simulated event sequences](https://github.com/KamHiggs/right-to-act), a saved “yes” led to **108 writes without valid permission**. Checking one version per job tied with checking four separate versions. Both prevented all 108 and released at the first eligible moment in all 268 cases that needed it. I’d choose the simpler check.

**Manufacturing · Would you install the replacement?** In our [InvenTree simulation](https://github.com/KamHiggs/higgs-camera-change-review/blob/inventree-v0.1.3-correction.1/docs/DEMONSTRATION.md), the report verified. The replacement camera still fell short at **24 frames per second**, below both the 30 and 45 fps requirements.

**What’s the one detail your team can’t afford to lose?** [Bring a fictional case](https://www.higgsaillc.com/contact?interest=research#draft).

## Research you can challenge

[The Price of a Peak](https://doi.org/10.5281/zenodo.25612864) asks when a follow-up is worth 49 reports. For the same 100 window prices in two orders, the peak alone takes 50 reports. Ask when it first happened and the exact adaptive costs are **51 versus 100**. These are worst-case counts in an integer model. The separate historical replay tied first fit in all 925 settings. [Preprint and Lean proofs](https://github.com/KamHiggs/price-of-a-peak/tree/paper-v1) · [Try the six-window challenge](https://www.higgsaillc.com/peak-lab/) · [Software DOI](https://doi.org/10.5281/zenodo.25609398)

[The Price of Forgetting](https://github.com/KamHiggs/price-of-forgetting) asks how many old answers an upgrade has to break. Two networks each gain 140 connections. One needs two changes. The other needs one. [Three-page note](https://github.com/KamHiggs/price-of-forgetting/blob/v0.2.0/docs/graph-note.pdf) · [Lean proofs](https://github.com/KamHiggs/price-of-forgetting/tree/v0.2.0/proof) · [Reproduce](https://github.com/KamHiggs/price-of-forgetting/blob/v0.2.0/docs/REPRODUCE.md) · [Software DOI](https://doi.org/10.5281/zenodo.25538947)

<details>
<summary>Where the proof applies, plus experiments in code review and logistics</summary>

- **Migration.** The two networks have the same job count and matching local triangle counts. The proof fixes the IDs, expands four codes to eight and gives the reader no version signal. A reliable version tag changes the problem. This research prerelease awaits independent peer review.
- **Code review.** [Two searches found zero callers](https://www.higgsaillc.com/research/zero-callers). One function had a caller in a folder the index skipped. Before deleting anything, check what the search covered.
- **Logistics.** [A courier risks losing the backup booking](https://github.com/KamHiggs/cost-of-knowing). When is another question too expensive?

</details>

I created [CogniMaps](https://www.higgsaillc.com/cogni-maps) to connect decisions to evidence and [the Crucible](https://www.higgsaillc.com/crucible) to challenge assumptions before release. I set the criteria and decide what ships. AI systems contribute substantially to code, proofs, testing and writing.
