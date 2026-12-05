# Notion "Saved Posts" database

Create it only after the person says yes. Put it under a page they pick, or a new page called "Dig".

## Columns

| Column | Type | Notes |
| --- | --- | --- |
| Name | title | The note's Title |
| Type | select | recipe, list, tutorial, tool, prompt, idea, inspiration, news, other |
| Tags | multi-select | From the tag list |
| Project | multi-select | One option per project in their focus note, plus Inspo |
| Priority | select | Now, Next, Later, Inspo, Done |
| Useful for me | text | 140 characters at most |
| Creator | text | @handle |
| Post | url | The post link |
| Format | select | Reel, Carousel, Photo |
| Posted | date | If known |
| Added | date | Today |
| Tools | multi-select | Products named in the post |
| Gated | text | What the creator holds back |
| Needs content | checkbox | True for stubs from the data export |
| Try it? | checkbox | The person ticks this to ask for a prototype |
| Prototype | url | Filled by the dig-try-it skill |

If the person already has a database with similar columns, use theirs and map fields by meaning. Don't add or rename columns in an existing database without asking.

## Page body, in this order

1. The TL;DR, using headings, bullets, numbered lists and code blocks.
2. A divider.
3. A callout with the Summary.
4. Bullets: Useful for me, Creator (linked), Original post, Tools, Links, Gated, Unclear.
5. A toggle named "Caption" with the caption, and a toggle named "Transcript" with the transcript, when you have them.

Put the payload first because that's what the person opens the page for.
