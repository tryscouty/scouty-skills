---
name: "comment-sim"
description: "Before you post, 50 simulated commenters from your niche write your video's comment section and like each other's comments, so you see the likely top comment, the questions, the pushback and what to pin. Use on a script or a draft before posting."
---

# Comment sim

Fifty people from your niche watch your video before anyone else does. Each one leaves the comment they would really leave, then reads everyone else's and likes up to three. You get the comment section your video is likely to get: what rises to the top, what people ask, what they push back on, and what to change or pin before you post.

This is a rehearsal, not a forecast. The commenters are simulated. Say so in the answer.

## What you need from the person

Ask only for what is missing, in one message:

1. **The video.** A script, or a link to a draft or posted video.
2. **The niche and who it is for,** in one line.

For a link, read the transcript and caption with a connected social-data tool (for example ScrapeCreators or Apify). If the video has no voiceover, ask what the on-screen text says.

If the video is already posted, do not read its comments before the simulation is written down (see "Test it blind").

## Step 1: Hear the audience

With a data tool, read 50 to 100 comments on 2 or 3 of the niche's top recent videos (never on the video being tested). Note how people really write: length, slang, emoji, what they thank for, what they ask, what they mock. Without a data tool, use forums and reviews and say the run is lighter.

## Step 2: Cast 50 commenters

One line each: who they are and why they would comment at all. Most viewers never comment, so cast the people who do:

- 15 people the video is for;
- 10 regulars who follow the account;
- 10 skeptics;
- 8 jokers and casual scrollers;
- 7 people with a practical question.

## Step 3: Each one writes their comment

Every commenter writes the one comment they would leave, in their own voice. **Write them the way real comment sections look, not the way a thoughtful person writes.** In our first blind test (a 283k-view hook-tips TikTok, scored against 172 real comments), real comments were:

- 44% three words or fewer ("crazy hooks", "need this", an emoji);
- 24% some form of thank you;
- 10% questions;
- a few that played the video's own lines back at it as a joke.

The first, uncalibrated simulation wrote 8% short comments, 4% thank-yous and 34% questions: too smart. So about 20 of the 50 should be four words or fewer, about 12 should thank, and no more than 6 or 7 should ask a question, unless Step 1 showed this niche writes differently. Then save them to a file, one per line: `id|segment|who|comment`.

## Step 4: The like round

Every commenter reads all 50 comments and likes up to 3 that are not their own, the ones they would really tap. Save the picks (`id: 3 13 39`) and count them with code:

```
python3 sim.py
```

The most-liked comments are the predicted top of the section. `sim.py` also sorts every comment into themes (ask, save, thanks, critique, result, joke, praise, other) with one fixed rule set, so a later comparison with real comments is fair.

## Step 5: The thread

For the top 3 comments, write the 2 or 3 replies each would get. This is where an argument starts, if one does.

## What to hand back

1. **The likely top comment** and why it rises.
2. **The top 5** with their likes, then the theme shares.
3. **The argument,** if one starts, and who starts it.
4. **The question you will be asked most,** and a ready reply.
5. **What to change before posting:** one line to add, cut or reword, tied to a comment.
6. **What to pin,** and a follow-up video that answers the top question.
7. **The caveat:** simulated commenters, a rehearsal and not a forecast.

## Test it blind

To check the skill on a video that is already posted: write the simulation and save it (commit it, or note the time) before reading a single real comment. Then pull the real comments and run:

```
python3 sim.py real_comments.json
```

with the real comments saved as `[[likes, text], ...]`. It prints both theme shares, how much they overlap, and the real top 5 next to the predicted top 5. Report the score as it comes out, then any reading of your own, labelled as yours. Use what it missed to recast the next run.

## After they post

When real comments come in, run the same comparison. Keep the commenter types that matched, change the ones that did not.

---

Made by Scouty, a creator and UGC marketing team for consumer apps: tryscouty.com
