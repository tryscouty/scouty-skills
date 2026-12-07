---
name: "comment-sim"
description: "Before you post, run your video past a simulated crowd from your niche: most scroll on, some like, save, share, comment and argue in the replies, and that engagement decides how far it spreads. Get its viral potential against your usual posts, then a rewrite built to get the crowd going."
---

# Comment sim: a crowd for your video

Your video meets 50 people from your niche, the way a feed tests a new post. Like real life, most of them do nothing. Some like it, save it, send it to a friend, comment, or reply to each other. The comment section builds as they arrive, so a good argument pulls the next people in. How much the crowd engages decides how big the next wave is. After three waves you see whether the video keeps spreading or dies, what got the crowd going, and how to rewrite it so more of them join in.

This is a rehearsal, not a forecast. The viewers are simulated and the wave model is a sandbox rule, not any platform's real algorithm. It cannot promise views. Say so in the answer.

## What you need from the person

Ask only for what is missing, in one message:

1. **The video.** A script, or a link to a draft or posted video.
2. **One of their usual posts** (a link or script) as the benchmark. Viral potential only means something next to a video whose real numbers they know. Without one, compare the original against the rewrite and say the result is relative.
3. **The niche and who it is for,** in one line.

For links, read the transcript and caption with a connected social-data tool (for example ScrapeCreators or Apify). If a video has no voiceover, ask what the on-screen text says. Never show the crowd a video's real views, likes or comments.

## Step 1: Hear the audience

With a data tool, read 50 to 100 comments on 2 or 3 of the niche's top recent videos (never the ones being tested). Note how people really write: length, slang, emoji, what they thank for, what they argue about, what they mock.

## Step 2: Cast the crowd

**Wave 1: 50 people,** the way a feed tests a post: 20 the video is for, 15 nearby (same world, not the target), 15 casual scrollers. **Waves 2 and 3: 25 people each,** wider every time (wave 2: 8 / 7 / 10; wave 3: 5 / 5 / 15). One line each: who they are and what they scrolled past just before.

## Step 3: Each person watches, then acts

People arrive one at a time. Each one has seen only their own profile, the video, and the top comments so far (in waves 2 and 3, the earlier waves' top comments too). Each records:

- **Seconds watched,** or the full length.
- **What they do,** any of: nothing, `like`, `save`, `share` (sends it to someone), `comment`, `reply:<id>` (answers someone), `clike:<id>` (likes a comment).
- **The comment or reply,** in their own voice.

Make it look like real life, because the first tests showed simulated crowds are too eager:

- **More than half do nothing.** Casual scrollers mostly leave in the first few seconds.
- **Comments are rare and short.** About 4 in 10 real comments are three words or fewer, a quarter are some form of thanks, and only about 1 in 10 is a question. An ordinary post gets one or two comments per 50 viewers, not six.
- **Only share if they would really send it to a named person,** and only save if they would come back to it. Shares and saves are what separated a 105x outlier from its creator's usual post in our blind test; the per-viewer likes looked almost the same.
- **Replies come from disagreement or a joke,** not politeness. A claim people can take sides on gets threads; a neutral tip gets nods.

Save each wave as a file, one line per person: `id|segment|seconds|actions|text` (use `-` for nothing).

Where you can start subagents (Claude Code, or any setup with an agent or task tool), give each segment of each wave to its own subagent, so no one writes the whole crowd with the answer in mind. Where you cannot, write people one after another and never change an earlier one.

## Step 4: Count it with code

```
python3 crowd.py my-video/ usual-post/
```

Per wave it prints: how many did nothing, likes, saves, shares, comments, replies, comment likes, hold (share who watched at least half), momentum, and k, the size of the next wave. Then reach after three waves, reach next to the benchmark, the top comments and the biggest threads. The model is fixed and printed in the script, so two videos are always measured the same way.

## Step 5: Rewrite for the crowd

Read where it lost them: who did nothing and when they left, which comments got replies and which died alone, whether anyone would send it to someone. Rewrite the script to fix the biggest gap: a first line that holds the casual scrollers, one claim people can take sides on, a moment worth sending to a friend, a reason to save. Keep every claim true. Then run the rewrite past a fresh wave 1 cast the same way and compare momentum and k with the original. Say plainly that the simulator knew which one was the rewrite.

## What to hand back

1. **Viral potential:** reach next to the benchmark, and whether each wave grew or shrank.
2. **What got the crowd going,** or what left it cold: the top comments, the biggest thread, the share and save counts.
3. **Who did nothing, and where they left.**
4. **The rewrite,** with its wave 1 result next to the original's.
5. **What to pin** and the reply to the comment most likely to start an argument.
6. **The caveat:** simulated crowd, a sandbox model and not a forecast, how it was run (subagents or not), and how far the model's past blind tests got it right.

## Test it blind

To check the skill, pick two posts from one account, its biggest outlier and a typical post, and keep their numbers in a file you do not read. Run both and save the prediction (commit it, or note the time) before opening that file. Report the result as it came out.

First blind test (Dec 2026): two posts from one creator, one with 105x the other's views. The crowd picked the right one, but by a hair (reach 181 against 172): the outlier kept spreading in wave 2 because of an argument in its comments, and the other died there. It badly understated the gap, so read reach as a direction, not a size.

To check the comments alone against a posted video's real ones, `sim.py` sorts both into themes with one fixed rule set: save the simulated comments to `commenters.txt` and the like round to `likes.txt`, then `python3 sim.py real_comments.json`.

## After they post

When real numbers come in, put them next to the prediction. If the crowd was too kind or too cold, recast that segment before the next run.

---

Made by Scouty, a creator and UGC marketing team for consumer apps: tryscouty.com
