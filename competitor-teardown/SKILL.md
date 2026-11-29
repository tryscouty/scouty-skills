---
name: "competitor-teardown"
description: "Break down any TikTok or Instagram account's short videos: what its best videos share, what stopped working, and what to copy in shape (never in words). Use for competitor analysis, account audits, or 'why is this account winning'."
---

# Competitor teardown

Give this skill one account. It reads the account's real numbers, separates what is working now from what worked years ago, and hands back the patterns worth borrowing.

## What you need from the person

Ask only for what is missing, in one message:

1. **The account.** A handle or a profile link. Up to three accounts in one run.
2. **Their own product**, in one line, so the takeaways fit it.

A link is enough. Never ask for screenshots, pasted captions or exported analytics.

## Data source

This skill reads real video data through a social-data tool (for example ScrapeCreators or Apify): a profile's details, its videos with view counts, and transcripts.

- If one is connected, use it for every step.
- If none is connected, say so once: the skill needs a social-data connection, it takes about two minutes, there is a free tier, and the steps are in this skill's README. Then stop, or carry on with web search and label the result a lighter run.
- Spend credits carefully. One account should stay around 10 to 15 requests: the profile, two pages of videos (most popular and latest), and transcripts for the 5 or 6 videos you keep.
- Results are large. Save each response to a file and read it with code; do not page it through the conversation.

## Step 1: Pull the account

- The profile: followers, total likes, number of videos, bio, link in bio.
- Its videos twice: sorted by most popular, and sorted by latest. Remove duplicates by video id.
- For each video keep: id, link, date, views, likes, comments, shares, saves, length in seconds, caption, pinned or not.

## Step 2: Split now from then

This is the step most teardowns skip, and it changes the answer.

- Work out the account's **usual views**: the median of its last 10 to 20 posts, pinned posts left out.
- Split the videos into **recent** (last 45 days) and **older**.
- Look at the dates of the top 10 by views. If most are more than a year old, say so plainly: the account's hits are history, and its current playbook is whatever the recent posts are doing.
- Check for a **pivot**: compare the topics, hashtags and bio of the old hits with the recent posts. An account that went viral on one topic and now posts about another is two accounts for your purposes. Tear down each era separately.
- A length of 0 seconds means a photo post or carousel, not a video. Count them separately.

## Step 3: Find the outliers

An outlier is a video with at least 3 times the account's usual views for its era. Rank by that multiple, not by raw views.

- Keep the top 5 or 6 outliers, at least 2 of them recent if any exist.
- If there are no recent outliers, that is a finding. Report it.

## Step 4: Read the outliers

For each one you keep, get the transcript and record:

- **The first line** and when it lands. If the transcript is song lyrics or nothing, the video has no voiceover: the hook is on-screen text or the picture itself. Say you could not read it; do not guess what it says.
- **Length.**
- **The promise:** what the caption and first line set up.
- **Save rate and share rate:** saves and shares as a percentage of views. A high save rate means reference content; a high share rate means it is about the viewer's identity or a friend.
- **Paid or partnered:** note `#ad`, `partner` or a brand tag. A boosted video is weak evidence.

## Step 5: Name the patterns

Across the outliers, state what repeats, each with the videos that show it:

- format (talking, voiceover over footage, text over music, photo carousel);
- length band;
- hook shape (curiosity gap, specific number, call-out, contrarian, proof first, mistake, story drop, list promise, visual pattern break);
- topic and who it is aimed at;
- the ask (follow, save, link in bio, comment a keyword).

A pattern needs at least 3 videos behind it. Fewer than that is an observation; label it so.

## What to hand back

1. **The account in three lines:** size, usual views now, and whether its hits are current or history.
2. **What is working now:** 2 to 4 patterns with their evidence.
3. **What used to work and no longer does**, if the eras differ.
4. **The top outliers** in a short table: link, date, views, multiple of usual, length, first line or "no voiceover", save rate.
5. **What to borrow for the person's product:** 3 concrete video ideas, each built on one pattern. Borrow the shape and the reason it works. Never copy another creator's words, footage or sound.
6. **What you could not check:** on-screen text, videos the feed did not return, anything taken from a third-party page.

Lead with point 1 and keep the whole answer scannable.

## Limits to state

- A profile feed is not a complete list of a creator's posts, and two pulls can differ. Save what you pulled and date it.
- Views are not customers. This shows what earns attention on that account, not what earns installs.
- Follower counts are as of today, not as of when a video was posted.

---

Made by Scouty, a creator and UGC marketing team for consumer apps: tryscouty.com
