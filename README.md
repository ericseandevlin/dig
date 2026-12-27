![Dig, for the Instagram posts you saved and never opened again](docs/dig.png)

# Dig

Dig is a free Claude plugin for the Instagram posts you saved.

1. **Give Dig your saves.** With Notion: connect it and point Dig at your list of saved posts. Without Notion: send screenshots of the posts or your [downloaded Instagram saves](https://dig.ericdevlin.co/docs.html#export), and your notes stay in the Claude chat.
2. **Dig takes notes on each one.** It writes down the useful part, like the recipe or the steps, and why it could help with what you're working on.
3. **Then it takes action.** Pick one you like, and Dig builds a small version for you to try. The rest stay in your notes.

You can play with three things it built at [dig.ericdevlin.co](https://dig.ericdevlin.co).

## Install

Questions before you install? What it installs, what it can see and how to remove it are all on the [questions page](https://dig.ericdevlin.co/docs.html).

**In Claude on the web or in the desktop app:** open Plugins in the sidebar. Some accounts still call it Customize. Press Add, then Add marketplace, then Add from a repository, and paste `ericseandevlin/dig`. Dig shows up under Discover. Open it and press Add. After that it works in Claude's phone app too.

- You need a Claude account. The free one works. What Dig does counts toward your plan's usual limits.
- In Claude's settings, under Capabilities, check that "Code execution and file creation" is on.
- On a work account, your company may have to allow it.

**In Claude Code:**

```
/plugin marketplace add ericseandevlin/dig
/plugin install dig@ericdevlin
```

To remove Dig later, open it in Claude and choose Remove from its menu. In Claude Code, run `/plugin uninstall dig@ericdevlin`.

Notion is optional. To connect it, open Dig on Claude's Plugins page and click the Connectors tab. In Claude Code, run `/mcp` and sign in there. Connecting it lets Claude read and change anything you can in Notion.

## Take notes on your saves

```
Here's my list of saved posts in Notion. Take notes on them.
```

- Dig opens each row and does ten at a time. It lists the ones with only a link, so you can send a screenshot.
- The note starts with whatever the post was for. A recipe gets you the recipe, and a list of ten tools gets you the ten tools.
- It also writes down what the creator is holding back ("comment and I'll DM it") and anything it couldn't read.
- Dig asks what you're working on, so it can say why a save might be useful to you. In Claude Code or Notion it can save your answer, so it only asks once. If a save doesn't fit anything, the note says "Nothing specific."

Have one post? Paste its link or attach a screenshot.

## Try it

Paste a post's link or attach a screenshot, and say what you were thinking:

```
Try this. Make me a shopping list for six.
```

You get the smallest thing that answers the question, in its own folder, with a README that says how to open it and what's faked in it.

Three I've run:

- **A tool that narrows photos without squashing them.** Try It compared it with a normal crop. It won on a landscape with things at both edges, and it bent the lines on a building.
- **A list of 20 signs a page was made by AI.** Try It turned it into a script that scores a page out of 20 and shows what it found.
- **A sale that gets 5% cheaper every hour.** Try It built a clock you can drag through the day to see when each item drops below what it cost.

The [splat window](https://ericdevlin.co/lab/splat-window/) on my site started this way too.

## What to give it

- **A list in Notion.** Each row needs a caption, a transcript or a picture. This part is new and has only been tested on made-up saves.
- **A link to the post.** Dig opens it in Claude's browser when your app has one, and reads the caption and every slide. If Instagram wants a login first, you can log in yourself in that browser, or send screenshots.
- **Screenshots** of whichever slides you want it to read.
- **The caption or a transcript**, pasted in.
- **A video or a screen recording of a reel**, in Claude Code with `ffmpeg` installed. Add a speech-to-text tool like `whisper` if you want it to hear the audio. Claude's help page doesn't list video among the files its app takes, so if yours won't take one, send screenshots.
- **Your downloaded Instagram saves**, as JSON. [How to download them](https://dig.ericdevlin.co/docs.html#export). Dig takes notes from the captions, ten saves at a time. Older files have no captions, and pictures are never in there, so it asks for a screenshot of any save it can't read. This part is new and has only been tested on made-up saves, so tell me if it trips on yours.

## What it reads and writes

- **Reads:** the screenshots, captions or files you give it, your answer about what you're working on, and your list in Notion if you connect it. If you send a post's link, it reads that post.
- **In Claude:** what it builds and your notes show up in the chat.
- **In Claude Code:** builds go in a folder called `try-it`, notes go in `saved-posts.md`, and your answer goes in `dig-focus.md`.
- **In Notion:** notes go in a database called Saved Posts, or in your own if you tell Dig to use it. It's told to ask before it makes one. After that it adds notes as it goes.
- It's told to ask before it posts, spends money, signs up for anything or installs anything outside its own folder.

## Privacy

Dig has no server and collects nothing. It never asks for your Instagram password. If a post needs a login, you do that part yourself in the browser, and Dig is told to read only the post you sent. What you share goes to Claude, and to your own Notion if you connect it. Their terms cover what they do with it.

There's more on the [questions page](https://dig.ericdevlin.co/docs.html).

My own copy goes through my new saves every Sunday. That runs on my account and my computer, so it isn't in this plugin.

## License

MIT. See [LICENSE](LICENSE).
