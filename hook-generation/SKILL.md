---
name: "hook-generation"
description: "Write short-video hooks for a niche from what is already working: research the niche, study its top videos, work out why they stopped the scroll, then write and rank new hooks. Use for hooks, openers or first lines for TikTok, Reels or Shorts."
---

# Hook generation

Most hooks are guesses. This skill replaces the guess with evidence: it finds what is already stopping the scroll in a niche, names why, and writes new hooks built on those reasons.

A hook is the first 1 to 3 seconds of a short video: the first spoken line, the on-screen text, and what is on screen while they land.

## What you need from the person

Ask only for what is missing, in one message:

1. **The niche and the product.** What it is and who it is for (for example: a budgeting app for college students).
2. **The platform.** TikTok, Reels or Shorts. Default to all three.
3. **Links, if they have them.** Videos or accounts they think are winning, and their own best and worst videos. Links are enough: never ask for screenshots or pasted captions.

If they give only a niche, start. Do not hold the work for the rest.

## Data source

This skill reads real video data (view counts, captions, transcripts) through a social-data tool, so the person never copies anything by hand.

- Look through your tools for a connected social-data source: anything that returns TikTok or Instagram video details, a profile's videos, search results or transcripts (for example ScrapeCreators or Apify).
- If one is connected, use it for every step below.
- If none is connected, say so once in one or two lines: the skill works best with a social-data connection, it takes about two minutes, there is a free tier, and the steps are in this skill's README. Then carry on with web search and any links the person gave, and label the result a lighter run.
- Spend the person's credits carefully. A full run should stay around 30 to 40 requests: list videos first, then fetch transcripts only for the outliers you keep.
- Search results can be very large. When a result is saved to a file or is too big to read, pull out only the fields you need with code (account, follower count, views, likes, caption, link, duration). Never read a whole result into the conversation.
- From a transcript you only need the first one or two lines. Do not paste full transcripts into your answer.

## Step 1: Research the niche

Find out who is winning and what the audience cares about.

- When the data tool has keyword or hashtag search, use it to find the niche's videos and accounts directly.

- Search for the accounts and videos that lead the niche. Look for creators and brands, and include accounts outside the product's category that reach the same audience.
- Collect the audience's own words: the complaints, wishes and questions that show up in comments, forums and reviews. Hooks written in these words beat hooks written in marketing language.
- Write a short map: 5 to 10 accounts worth studying, and 5 to 8 audience pains or wants in the audience's phrasing.

## Step 2: Pull the top videos

Gather 10 to 20 videos that clearly outperformed.

- Prefer outliers: a video with far more views than that account usually gets says more than a big account's average video. Views divided by the account's follower count is a quick test: a small account with a huge video is the strongest evidence.
- Sort search results by likes or views, remove duplicates, and drop videos that matched the keyword but are not about the niche.
- Get them from the data tool: a profile's videos for view counts and outliers, video details for the caption, the transcript for the first spoken line. When the person gave links, read those first.
- For each one record: the link, the account, the view count, the first spoken line, the caption, and the on-screen text or cover when the tool returns it.
- If a video cannot be read, skip it and count it under "could not check". Do not ask the person to paste captions or screenshots, and never fill a gap with a guess.
- Very short videos (under about 8 seconds) usually carry the hook as on-screen text with a sound over it, so the transcript is empty or meaningless. Take the hook from the caption and mark it as a text hook.
- Keyword search is strongest on TikTok. Instagram keyword search often returns low-view posts from institutions. For Instagram, use hashtag or popular search, or look up the Instagram accounts of the creators who won on TikTok.
- If you could read fewer than 8 videos, tell the person the sample is thin before going on.

## Step 3: Work out why they stopped the scroll

For each video, name the hook shape and the reason it works. Use these shapes, and add a new one when a video does not fit:

| Shape | What it does | Example pattern |
|---|---|---|
| Curiosity gap | Opens a question the viewer needs closed | "Nobody tells you this about X" |
| Specific number | A concrete figure makes the claim feel real | "I tracked X for 30 days" |
| Call-out | Names the exact viewer | "If you are a student with a part-time job" |
| Contrarian | Says the opposite of the common advice | "Stop doing X" |
| Proof first | Shows the result before the story | The after shot, then how |
| Mistake | Points at something the viewer is doing wrong | "You are using X wrong" |
| Story drop | Starts mid-event | "So my landlord just texted me" |
| List promise | Sets a count the viewer wants to finish | "3 things I wish I knew at 19" |
| Visual pattern break | The picture itself is strange or fast | An odd object, a sudden move |

Then find the patterns: which shapes show up most among the outliers, which audience pains they attach to, and what the first-second visual tends to be. State each pattern with the videos that support it.

## Step 4: Write the hooks

Write 15 hooks for the person's product.

- Build each one on a pattern from step 3 and one audience pain from step 1. Say which.
- Give each hook three parts: the spoken line (12 words or fewer), the on-screen text (7 words or fewer), and the first-second visual.
- Write in the audience's own phrasing from step 1.
- Rewrite, never copy. Take the shape and the reason, not another creator's words, footage or sound.
- Keep every hook true for this product. No invented results, no guarantees, no income or outcome promises. For finance, health or similar products, no promised returns or cures.
- Spread the 15 across at least 4 shapes so the person can test different ideas, not 15 versions of one.

## Step 5: Rank them

Score each hook from 1 to 5 on four things, then rank by total:

1. **Evidence:** how strongly the outliers support this shape for this audience.
2. **Specificity:** a concrete detail in place of a general claim.
3. **Fit:** the product can honestly deliver what the hook sets up.
4. **Filmable:** one person with a phone can shoot the first second today.

The score is a way to pick what to test first. It is not a prediction of views; say so.

## Run it as a team

The steps above are six jobs. Give each one to its own Claude, so no job grades its own work:

1. **The scout** does steps 1 and 2: finds the niche's top videos and pulls their numbers and first lines.
2. **The analyst** does step 3: names why each one stopped the scroll and which patterns repeat.
3. **Three writers** do step 4. Each gets the analyst's patterns and a different pair of hook shapes, and writes 5 hooks without seeing the others' work.
4. **The judge** does step 5: scores all 15 against the analyst's evidence, without knowing which writer wrote which, and ranks them.

Where you can start subagents (Claude Code, or any setup with an agent or task tool), run each role as its own subagent and run the three writers at the same time. Where you cannot, do the six jobs one after another, and finish each before starting the next. Either way the person gets one answer back, in the format below.

## What to hand back

1. **Top 5 hooks**, each with spoken line, on-screen text, first-second visual, the shape, the pain it targets, the videos it is based on, and its score.
2. **The other 10** in a short table.
3. **What is working in this niche:** the 3 or 4 patterns from step 3, each with its evidence.
4. **A test plan:** which 3 hooks to film first and what result would tell them a shape is working (for example, views in the first 24 hours against their usual).
5. **What you could not check:** platforms or videos you could not read, and any view count you took from a third-party page.

Keep the whole answer scannable. Lead with the top 5.

## After they test

When the person comes back with results, compare each hook's views to their own usual numbers, keep the shapes that beat it, drop the ones that did not, and write the next 10 hooks from the winners.

---

Made by Scouty, a creator and UGC marketing team for consumer apps: tryscouty.com