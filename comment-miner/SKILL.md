---
name: "comment-miner"
description: "Read a few hundred comments on a niche's top videos and turn them into video ideas in the audience's own words. Use for content ideas, objections to answer, or what a competitor's audience keeps asking."
---

# Comment miner

The comments under a niche's biggest videos are free audience research. This skill reads a few hundred of them, counts what keeps coming up, and writes video ideas in the words people actually used.

## What you need from the person

Ask only for what is missing, in one message:

1. **The niche or the product,** in one line.
2. **Links, if they have them:** videos or accounts whose comments matter (a competitor, their own best video). Optional.

Never ask for screenshots or pasted comments.

## Data source

This skill needs a connected social-data tool that returns video comments (for example ScrapeCreators or Apify).

- If none is connected, say so once and stop: without comments there is nothing to mine. Point to the README for the two-minute setup.
- Budget about 15 to 20 requests: one or two searches to find videos, then comment pages. A page is about 50 comments.
- Results are large. Save every response to a file and read it with code.

## Step 1: Pick the videos

Use the person's links first. Otherwise search the niche and take the 5 to 8 videos with the most comments, not the most views: a video can be huge and have a dead comment section.

## Step 2: Pull 300 to 500 comments

Page through each video's comments until you have about 300 to 500 in all. Keep the text, the like count and which video it came from. Remove duplicates. Say how many you read and from how many videos.

## Step 3: Count before you read

Likes on a comment are votes. Sort by likes and read the top 60 in full, then every comment with a question mark. Then count themes across all of them with simple keyword matches, so each theme has a number behind it. Themes that show up in most niches:

- **price and "is it free?"**
- **"what's the name / where do I get it?"**
- **rivals people recommend instead**
- **"does it work for me?"** (beginners, a condition, a country, a device)
- **doubt** ("this is an ad", "it's not real")
- **what they found fun or funny**

A theme needs at least 5 comments or one comment with outsized likes. Fewer is a note.

## Step 4: Write the ideas

Write 20 video ideas. For each: the idea in one line, the comment it answers (quoted, 15 words at most), the theme and its count, and a first line for the video.

- Use the audience's wording, not marketing wording.
- Answer the objection honestly. If people say it is not free, the idea is not "it's free".
- Do not name or attack a rival; "people keep recommending a free app" is enough.
- Never quote a commenter's username.

## What to hand back

1. **The headline:** comments read, videos, and the three biggest themes with counts.
2. **The top 5 ideas** in full, then the other 15 in a table.
3. **Three questions nobody has answered** in those comment sections: the cheapest wins.
4. **What you could not read:** videos with comments turned off, pages that came back empty, languages you skipped.

---

Made by Scouty, a creator and UGC marketing team for consumer apps: tryscouty.com
