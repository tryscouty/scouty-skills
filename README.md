# Scouty skills

Free Claude skills for people growing consumer apps with short video. Made by [Scouty](https://tryscouty.com), a creator and UGC marketing team for consumer apps.

## hook-generation

Most hooks are guesses. This skill writes them from what is already working in your niche.

1. **Researches your niche:** who is winning and what the audience says in its own words.
2. **Pulls the top videos:** the outliers, with view counts, captions and first lines.
3. **Works out why they stopped the scroll:** names the hook shape behind each one.
4. **Writes 15 hooks and ranks them:** each with a spoken line, on-screen text and first-second visual, tied to the videos it is based on.

You give it a niche. Links to videos or accounts you like are optional.

### Install

**Claude Code:** copy the `hook-generation` folder into `~/.claude/skills/`.

```bash
git clone https://github.com/tryscouty/scouty-skills.git
cp -r scouty-skills/hook-generation ~/.claude/skills/
```

**Claude app:** download `hook-generation.zip` from this repo, then go to Customize > Skills, click "+", choose "Create skill", then "Upload a skill", and pick the zip.

### Connect a data source (2 minutes, free tier)

The skill reads real TikTok and Instagram data through a social-data tool, so you never paste captions or screenshots. Connect one of these to Claude as an MCP server:

- **ScrapeCreators:** free credits to start, no card. Setup: https://docs.scrapecreators.com/integrations/mcp
- **Apify:** a free plan with monthly usage included. Setup: https://docs.apify.com/platform/integrations/mcp

Free allowances are set by those companies and can change; check their pricing pages. A full run of the skill is designed to stay around 30 to 40 requests.

Without a data source the skill still runs on web search and the links you give it, but the sample is thinner and it will tell you so.

### Use it

> Use hook-generation for a budgeting app for college students. Here are two accounts I think are winning: ...

### What it will not do

- It does not predict views. The ranking tells you what to test first.
- It does not copy other creators. It takes the shape of a hook and the reason it works, never the words, footage or sound.
- It does not invent results or promise outcomes for your product.

These providers read public data. You are responsible for using them within each platform's terms.

## competitor-teardown

Point it at any TikTok or Instagram account. It pulls the account's real numbers and tells you what is working now, what only worked years ago, and what to borrow.

1. **Pulls the account:** its most popular and latest videos, with views, saves, shares and length.
2. **Splits now from then:** works out the account's usual views and checks whether its hits are current or history.
3. **Finds the outliers:** videos that beat the account's own usual numbers, not just big numbers.
4. **Names the patterns:** format, length, hook shape and ask, each backed by at least three videos.

> Use competitor-teardown on @someaccount. My product is a habit tracker for students.

Install it the same way as hook-generation, using the `competitor-teardown` folder or `competitor-teardown.zip`. About 10 to 15 data requests per account.

## script-from-hook

Give it one hook and it writes the rest of the video: a 20-second script paced from how your niche's top videos are actually built.

1. **Finds 4 to 6 reference videos** that use the same kind of hook.
2. **Maps how they are built:** when the hook ends, when the first proof lands, how long each beat runs, where the ask goes.
3. **Writes the script** as a beat-by-beat table with spoken line, on-screen text and what to film.
4. **Gives a second version** that changes one thing, so you can test it.

> Use script-from-hook. Hook: "Budget my $412 paycheck with me." Product: a budgeting app for college students. Ask: comment "BUDGET".

Install it the same way, using the `script-from-hook` folder or `script-from-hook.zip`. About 10 data requests per run.

## scroll-test

A focus group for your video. Ten simulated viewers from your niche each watch it second by second and say where they would scroll and why. A moderator counts who left and hands you the fixes.

1. **Lays the video out by the second** from your script or a posted video's link.
2. **Casts ten viewers:** three ideal, three nearby, two casual, one skeptic, one fan.
3. **Each watches alone** and reports the second they would scroll, the moment, and why.
4. **The moderator counts** the drop-off, groups the reasons, and rewrites your first five seconds.

> Use scroll-test on this script: [paste]. It is for people growing a consumer app.

It is a rehearsal, not a forecast: it finds weak moments, it does not predict views. Install it the same way, using the `scroll-test` folder or `scroll-test.zip`. Needs no data connection for a script; one or two data requests for a link.

## comment-miner

Reads a few hundred comments on a niche's top videos and hands you video ideas in the audience's own words.

1. **Picks the videos** with the busiest comment sections.
2. **Pulls 300 to 500 comments.**
3. **Counts what keeps coming up:** price, "what's the name?", rivals, doubt, "does it work for me?".
4. **Writes 20 video ideas,** each tied to a real comment.

> Use comment-miner for workout apps.

Install it the same way, using the `comment-miner` folder or `comment-miner.zip`. Needs a data connection; about 15 to 20 requests.

## creator-brief

Turns a niche's best videos into a one-page brief a UGC creator can film from.

1. **A scout** finds the winners.
2. **A format analyst** names how they are built.
3. **A hook writer** writes five hook options.
4. **A shot-list writer** turns it into shots.
5. **An editor** writes the do's and don'ts.

> Use creator-brief. Product: a budgeting app for college students. Goal: comment "BUDGET".

Install it the same way, using the `creator-brief` folder or `creator-brief.zip`. About 15 data requests.

## hook-battle

Can't pick between your hooks? Put them in a bracket. A hundred simulated viewers from your niche vote round by round until one is left.

1. **Hears your audience:** reads comments on your niche's top videos so the viewers talk like real ones.
2. **Draws a random bracket** of up to 8 hooks.
3. **Casts 100 viewers:** 30 ideal, 30 nearby, 20 casual scrollers, 10 skeptics, 10 fans.
4. **Runs the rounds:** each viewer picks the hook they'd stop for and why; a script counts the votes.
5. **Hands back the winner,** every score, the upset, and a fix for each loser.

> Use hook-battle on these 8 hooks: [paste]. It is for people growing a consumer app. My bet is hook 3.

It is a rehearsal, not a forecast: it tells you what to film first, it does not predict views. Install it the same way, using the `hook-battle` folder or `hook-battle.zip`. Works without a data connection; about 3 to 5 requests with one.

## comment-sim

A crowd for your video before you post it. Fifty simulated people from your niche meet it the way a feed tests a new post: most scroll on, some like, save, share, comment and argue in the replies. That engagement decides how big the next wave is.

1. **Casts the crowd:** the people it's for, people nearby, casual scrollers, in three widening waves.
2. **Lets them act like real people:** most do nothing; comments are short; they only share what they'd really send someone.
3. **Builds the comment section as they arrive,** so a good argument pulls the next wave in.
4. **Counts it with code:** momentum per wave, whether it keeps spreading, reach next to one of your usual posts.
5. **Rewrites your script** for more engagement and runs the new version past the crowd.

> Use comment-sim on this script: [paste]. My usual post for comparison: [link]. It is for people growing a consumer app.

It is a rehearsal, not a forecast, and it cannot promise views. In its first blind test it picked which of two videos got 105x the views, but it badly understated the gap. Install it the same way, using the `comment-sim` folder or `comment-sim.zip`. Works without a data connection; about 3 to 6 requests with one.

## License

MIT
