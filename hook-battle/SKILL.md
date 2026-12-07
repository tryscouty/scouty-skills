---
name: "hook-battle"
description: "Put up to 8 hooks in a knockout bracket in front of 100 simulated viewers from your niche, round by round, until one is left, with the vote counts and the reasons. Use to pick which hook to post or film first."
---

# Hook battle

Eight hooks, one bracket, a hundred viewers. Each round, every viewer sees two hooks the way they would meet them in a feed and picks the one they would stop for. Losers go out. The last hook standing wins, and you see exactly who voted for what and why.

This is a rehearsal, not a forecast. The viewers are simulated. It tells you which hook a mixed crowd is most likely to stop for and why the others lose; it does not predict views. Say so in the answer.

## What you need from the person

Ask only for what is missing, in one message:

1. **The hooks.** 2 to 8 opening lines. For each, the on-screen text and the first-second picture if they have them.
2. **The niche and who the video is for,** in one line.
3. **Their bet, optional.** Which hook they think will win. Write it down before the battle and keep it away from the viewers.

With fewer than 8 hooks, give the top seeds a bye (see Step 2). Do not write extra hooks to fill the bracket unless the person asks; if they do, label yours as yours.

## Step 1: Hear the audience

Viewers who talk like the real audience vote like it. With a connected social-data tool (for example ScrapeCreators or Apify), find 2 or 3 of the niche's most-viewed recent videos and read 50 to 100 comments. Note the phrases people use about the topic: what they want, what annoys them, what they are tired of.

Without a data tool, use web search for forums and reviews in the niche and say the run is lighter.

## Step 2: Draw the bracket

Draw the matches at random, and record how (for example, a Python shuffle with a seed you write down). Never seed the person's favourite or your own pick into an easy half.

With fewer than 8 hooks, draw byes at random too.

Lay every hook out the same way: spoken line, on-screen text, first-second picture. A hook that arrives with more detail than its rival has an unfair edge; even them out.

## Step 3: Cast 100 viewers

One line each: who they are, what they want, and what they were watching just before. Write them all to a file (`viewers.txt`, one per line: `id|segment|profile`). Use this spread:

- 30 ideal viewers (the people the video is for);
- 30 nearby viewers (same world, not the target);
- 20 casual scrollers with no stake;
- 10 skeptics who have seen this kind of video too often;
- 10 fans of the topic.

Make them specific and different, and borrow the audience's own phrases from Step 1. A feed shows a video to strangers first, so the crowd must include people who do not care.

## Step 4: Fight, round by round

For each match, every viewer gets their own profile and the two hooks, nothing else: no names of who wrote them, no earlier results, no bet. Odd-numbered viewers see the first hook first, even-numbered ones the second hook first.

Each viewer votes **A**, **B** or **N** (would stop for neither), with a reason code:

- `me`: it is about me;
- `curio`: I need to know the answer;
- `novel`: never seen this before;
- `num`: the number made it real;
- `clear`: I know what I am about to see;
- `fun`: it made me smile;
- `attack`: the other one felt like an attack;
- `bait`: the other one felt like bait.

Every tenth viewer also writes one honest line in their own voice.

Write each round to a file, one line per viewer (`1 A/curio B/me N`), then count it with code, not by eye:

```
python3 tally.py round1.txt '[["H6","H4"],["H8","H5"],["H2","H1"],["H7","H3"]]'
```

The match goes to the hook with more stops. A tie goes to whichever won more skeptics. Run round 2 only after round 1 is counted.

Where you can start subagents (Claude Code, or any setup with an agent or task tool), give each segment its own subagent per round so no viewer sees another's vote. Where you cannot, write the votes viewer by viewer and do not change an earlier vote after writing a later one. Never change a vote after seeing a count.

Viewers are not kind. A casual scroller who would stop for neither says N.

## Step 5: Find the story

From the counts, not from memory:

- **The winner** and the final score.
- **The upset:** a hook that won the ideal viewers and still lost, or the person's bet going out early.
- **The closest match** and what split it.
- **Why the winner won:** its top reason codes, and which segments carried it.
- **Why each loser lost,** in one line each, with the segment that sank it.
- **One pattern** that held across rounds, only if at least three matches show it.

## What to hand back

1. **The winner,** the final score, and one line on why.
2. **The bracket:** every match with its vote count, "neither" count and winner.
3. **The upset and the closest match.**
4. **What each loser should change,** one rewritten line each.
5. **The test:** film the winner and the runner-up, post both, and compare views in the first 24 hours against the account's usual.
6. **The caveat:** simulated viewers, a rehearsal and not a forecast; how the bracket was drawn; whether subagents were used; the person's bet and how it did.

Lead with the winner. Keep it scannable.

## After they post

When real numbers come back, set them beside the battle. If the real winner lost the battle, look at which segment voted against it and change that segment's profiles before the next run.

---

Made by Scouty, a creator and UGC marketing team for consumer apps: tryscouty.com
