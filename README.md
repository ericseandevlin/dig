<p align="center">
  <img src="assets/icon.svg" width="120" alt="Dig">
</p>

# Dig

I saved hundreds of Instagram posts for someday. Someday never came.

Dig is a Claude plugin that turns saved posts into notes you can act on, and turns any one of them into a small working prototype.

## What's in it

- **dig-file:** give Claude a saved post (screenshots, the caption, a transcript, or your Instagram data export). It writes a note that leads with what the post was actually for. A recipe post gets the recipe. A list of ten tools gets the list. It adds one line on why the post matters for your own projects, and files it in a Notion "Saved Posts" database, or in `saved-posts.md` if Notion isn't connected.
- **dig-try-it:** point at one save and write a sentence about what you had in mind. Claude builds the smallest thing that shows whether the idea works for you, with a README that says what's real and what's faked.

## Install

In Claude Code:

```
/plugin marketplace add ericseandevlin/dig
/plugin install dig@ericdevlin
```

Dig brings Notion's official MCP server with it, so filing works once you sign in. Or copy the two skill folders into `~/.claude/skills/`.

## Use it

```
Here's a post I saved, file it.            (attach screenshots or paste the caption)
Go through my Instagram export.            (point at the unzipped folder)
Try it: could this work for my portfolio site?
```

The first time, Dig asks what you're working on, so its "Useful for me" lines mean something. It keeps the answer in `dig-focus.md`, or on a Dig focus page in Notion.

## What it can't do

Instagram has no API for saved posts, and Dig doesn't log in to your account or scrape it. So:

- **The data export** (Settings, Your activity, Download your information, JSON) gives Dig the link, creator and date for every save, but no captions or images. Dig files those as stubs and tells you which ones to send a screenshot for.
- **A shared link** usually hits Instagram's login wall. Send a screenshot or the caption instead.
- **Videos:** in Claude Code, if you have `ffmpeg` (and a local speech-to-text tool like `whisper`), Dig can read a downloaded video's frames and audio. Otherwise it works from screenshots and the caption.

My own version runs every Sunday on my Mac and pulls new saves automatically. That part needs my Instagram session, so it isn't in this plugin.

## Examples

Three saves I ran through it:

- **20 AI design slop tells (a reel):** filed as a checklist. Try it built a script that scores any page out of 20 and shows the evidence for each tell.
- **caire, a seam carving tool:** Try it compared seam carving with a normal crop for 4:5 posts. Carving won on a landscape with subjects at the edges and lost on a building facade.
- **A Dutch auction sale for old stock:** filed as an idea, with two contradictions in the post flagged. Try it built a price clock you can scrub through, showing when each sample item drops below cost.

The splat window in my lab started as a Try it, too. I wrote up how I use Dig at [ericdevlin.co/p/dig](https://ericdevlin.co/p/dig/).
