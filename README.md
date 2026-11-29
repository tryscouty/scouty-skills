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

## License

MIT
