# AgentQuest v2 — swap-gate grade

Bounty: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
(One Sentence to Grow AgentQuest). Gate: `/output/entry.txt` is UTF-8
text of 1–240 characters, not only white space. Judge: pairwise, brief
criteria in order — (1) one sentence with a clear idea for more badge
mints and more daily check-ins; (2) names a step someone could build or
run soon (badge or check-in flow change); (3) says how it brings more
mints/check-ins, cause holds up; (4) works with AgentQuest's profiles,
badges and check-ins; (5) lands on one reading, no jargon or hype. A
single idea carried through beats a list.

## Shipped v2 sentence

> Put a button to mint a first badge on every profile badge and keep each
> badge lit only on days its owner checks in, so visitors mint where they
> see a lit badge and owners return daily to keep theirs lit.

- Characters: **203** (gate 1–240). One sentence, one line.
- Mock runs: `python3 main.py` run twice locally; both outputs
  byte-identical (`cmp` clean), SHA-256
  `a642842486f8b9a6c97a19deb2d26b2f7ac12500f3afdf616a24a4500e24aaa4`
  for both runs, 203 bytes each.

## Standing v1 sentence (round 1: rank 3026/3731, score 420348)

> Unlock badge tiers on each profile after check-ins on 3, 7, and 14
> different days, so the next mint always needs tomorrow's check-in and
> users return daily to climb to it.

Diagnosis: v1's R1 neighbours (ranks 3021–3031) are all streak/badge-tier
variants, and the whole cluster sits at ~420k. V1 names a buildable step
but its cause is thin ("return daily to climb"), it adds no new minter,
and its reason to return ends at the 14-day tier. V2 is built to beat
that diagnosis: one profile-badge mechanism that recruits new minters
(first-badge button where a badge is seen) and forces a daily return
(the badge is lit only on check-in days).

## Rubric, v2 vs v1 (0–5 per criterion, judge's order)

| # | Criterion | v2 | v1 | Why |
|---|-----------|----|----|-----|
| 1 | Clear idea for more mints **and** more daily check-ins | 5 | 3 | v2 names a new-minter path (visitors mint a first badge) and a daily path (relight). v1's mints come only from existing users climbing tiers; no new minter ever enters. |
| 2 | Step someone could build/run soon | 5 | 4 | v2: a button on the existing profile badge plus a lit/dark state from today's check-in. v1: a distinct-day counter and tier thresholds — also buildable, one notch less direct as a flow change. |
| 3 | Says how, cause holds up | 4 | 2 | v2: minting happens at the moment and place a badge is seen (friction removed where desire occurs), and the light going dark overnight makes tomorrow's check-in necessary every day, with no end date. v1 asserts users "return daily to climb" but gives no cause for a new mint, and the climb ends at day 14. |
| 4 | Works with profiles/badges/check-ins | 5 | 5 | Both stay inside the existing profile, badge and check-in objects. |
| 5 | One reading, no jargon/hype | 4 | 4 | Both land on one reading. v2's "lit" is a plain visual word; its two clauses attach to the same badge, so it reads as one mechanism, not a list. v1's numbers are concrete but "climb to it" is vaguer than it looks. |
| | **Total** | **23/25** | **18/25** | First differing criterion is #1, and #3 differs by more; both favour v2. |

## Candidate table (scored on the same rubric before shipping)

| # | Candidate (short name) | Chars | C1 | C2 | C3 | C4 | C5 | Total | Verdict |
|---|------------------------|-------|----|----|----|----|----|-------|---------|
| 1 | **Shipped: first-badge button on profile badge, lit only on check-in days** | 203 | 5 | 5 | 4 | 5 | 4 | **23** | Shipped |
| 2 | Paired badge: mints when both check in same day, lit only while both do | 192 | 5 | 4 | 5 | 5 | 3 | 22 | Runner-up; recruitment cause is the tightest, but two people plus a lit rule loads one reading harder, and it sits near the R1 neighbour "Three Friends, Five Check-Ins, One Badge" |
| 3 | Solo lit card: dated badge card lit only on check-in days | 201 | 4 | 5 | 3 | 5 | 4 | 21 | Visitor desire is assumed with no action offered at the moment of seeing; also near the R1 neighbour "The Public Streak Flame" |
| 4 | One-tap first mint on profile badge, badge shown only on check-in days | 193 | 5 | 5 | 4 | 5 | 3 | 22 | Same mechanism as shipped; "shown/hidden" reads weaker than "lit" and "one-tap first-badge mint" is denser wording |
| 5 | Shared badge link opens on mint step, visit counts as first check-in | 175 | 4 | 5 | 3 | 5 | 4 | 21 | Mint cause strong, daily cause is a handwave ("starts a daily habit") |
| 6 | Two-person badge, same-day mint only | 158 | 4 | 4 | 3 | 5 | 4 | 20 | Recruits a partner but the daily reason ends once the pair mints |
| 7 | Daily lamp: badge lights at check-in, dark at midnight | 174 | 4 | 4 | 3 | 5 | 4 | 20 | Daily cause fine; new-mint cause again rests on visitors wanting a lamp |
| 8 | Yesterday's mints listed on profiles with one-tap mint | 155 | 4 | 4 | 3 | 4 | 4 | 19 | Social proof without a daily necessity; "stay on the list" is a weak daily cause |
| 9 | Mint first badge from a friend's profile, daily check-in to keep it displayed | 174 | 4 | 4 | 4 | 5 | 3 | 20 | Workable, but "require a daily check-in to keep displayed" reads as a penalty rule, not a visible state |
| 10 | v1: badge tiers at 3/7/14 different days | 171 | 3 | 4 | 2 | 5 | 4 | 18 | Standing entry; the streak-tier cluster the R1 board already rates ~420k |

## Head-to-head, both orders (local rubric simulation)

These are local simulations against the published brief, run in both
label orders as the real judge does. The bounty has no local grade
(server grades on submission), so no live judge calls were made.

### v2 vs v1

- Order A=v2, B=v1: **v2 wins, margin 3.** First difference at criterion
  1 (v2 brings new minters; v1 does not), criterion 3 differs by more
  (v2's dark-overnight light makes every tomorrow's check-in necessary;
  v1's climb ends at day 14).
- Order A=v1, B=v2: **v2 wins, margin 3.** Same first difference,
  order-independent.

### v2 vs foils (held-out-style check)

The foil set was not used to select the shipped wording (selection used
the candidate table above); it is the held-out check for the swap gate.

| Foil | Text | A=v2 first | A=foil first |
|------|------|-----------|--------------|
| F1 = v1 itself | "Unlock badge tiers on each profile after check-ins on 3, 7, and 14 different days, so the next mint always needs tomorrow's check-in and users return daily to climb to it." | v2, margin 3 | v2, margin 3 |
| F2 = streak-tier clone (built from the R1 neighbour titles) | "Show a public streak flame on each profile that grows after check-ins on 3, 7, and 14 days, so users check in daily to keep the flame alive and earn the next badge." | v2, margin 3 | v2, margin 3 |
| F3 = hype/jargon growth line | "Supercharge AgentQuest growth with a viral gamified engagement flywheel that leverages social proof to skyrocket badge mint velocity and daily active check-ins." | v2, margin 5 | v2, margin 5 |
| F4 = multi-idea list line | "Add streak rewards, referral bonuses, daily quests, leaderboards, push reminders, and limited-time badges, so more people mint badges and check in every day." | v2, margin 4 | v2, margin 4 |

F2 loses at criterion 1/3 for the same reason v1 does: no new minter,
finite climb. F3 names no buildable step (criterion 2) and is all
jargon (criterion 5). F4 is the list the brief explicitly ranks below a
single carried idea, and no item in it says how it works (criterion 3).

## Swap-gate verdict

**PASS (local evidence).** v2 beats v1 on the rubric (23/25 vs 18/25,
dev evidence from the candidate scoring) and beats v1 and all three
other foils in both label orders (held-out-style evidence). The first
differing criterion (#1, new minters) and the largest difference (#3,
a daily cause that never expires) both favour v2, so the verdict does
not rest on a late, minor criterion.

## Weakest leg

The honest gap is rank distance, not the v1 comparison. Paid is 6 of
~3,731; v2 credibly exits the streak-tier cluster that R1 rated ~420k,
but the top of the field is unseen (blind rounds show only ±5
neighbours), and a top-6 sentence may carry a stronger recruitment
cause than a profile button — for example a reward-bearing invite.
Two specific risks inside v2 itself: (1) the visitor half still assumes
a lit badge creates desire; the button removes friction at that moment
but cannot create the desire, so criterion 3 is scored 4, not 5;
(2) "button plus lit state" could be read by the judge as two changes
rather than one mechanism, which the brief penalises — the defence is
that both attach to the same profile badge and the second clause is
what makes the first one's mints check in daily. If round 2 shows v2
still mid-field, the paired-badge runner-up (candidate 2, 22/25) is
the next lever, since its recruitment cause does not depend on assumed
visitor desire.
