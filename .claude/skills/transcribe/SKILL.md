---
name: transcribe
description: Turn a YouTube talk or podcast into a talk folder in this repo, with a cleaned transcript.md (timestamped paragraphs, section headings, slide frames, cleanup notes), slides/, transcript.pdf and pages/, and optionally a critical blog.md. Use when given a video URL to transcribe, or asked to redo or fix one of the talk folders.
---

# transcribe

Input: a video URL. Output: `<repo>/<speaker-slug>-<title-slug>/` with
`transcript.md`, `slides/`, `transcript.pdf`, `pages/` (and `blog.md` if asked).
Scratch goes in `<folder>/.work/` (gitignored). `transcript.pdf` and `pages/` are
gitignored too, since `pdf` rebuilds them.

The scripts take care of the parts that break. Cleanup and picking slides are your job.
Scripts are in `.claude/skills/transcribe/scripts/` (call it `S`). Each takes the talk folder.

## 1. Fetch
    S/fetch <url> <folder>
This writes `.work/video.info.json`, `video.description`, `video.mp4` (720p, video only),
`captions.json` and `captions.txt` (chunks of 25s or more that end at a sentence end
when the captions are punctuated, `[mm:ss] text`). It prints title,
channel and duration. Name the folder from the speaker and talk title (see existing folders).
The JS-challenge warnings from yt-dlp are noise unless the download fails.

## 2. Slides
    heavy --need 1G S/frames <folder>
This scores scene changes (cached in `.work/scenes.tsv`, about 1 min per 20 min of video),
grabs a frame 3s into each stretch plus one every 10s, drops near-duplicates, and writes
`.work/sheet-NN.jpg` contact sheets with each tile labelled by time.

Look at every sheet. Keep the real slides: drop speaker-cam, transitions, and repeats of
the event's logo/bumper. Read the captions alongside to spot slides that are mentioned
but missing (slides shown under 10s, or a frame caught mid-fade), then re-grab them:

    S/frames <folder> --at 6:38 18:10 1:02:03     # -> .work/fix-01.jpg, then fix-02.jpg, ...
Expect one or two rounds of fixes. Slides that fade in and stay up under 10s are the usual
misses, so check that every numbered section slide was caught. Sheets are too small to read
slide text: open the full-size frame in `.work/frames/HH-MM-SS.jpg` for names and quotes.
Re-running scene mode clears `.work/frames/`, so copy keepers out first. Copy the keepers to
`slides/HH-MM-SS-short-name.jpg` (the time from the frame's filename, plus a name).
Talks with no slides (podcasts, live streams): skip this step.

## 3. Transcript
Write `transcript.md` from `.work/captions.txt`. Use
`katie-dill-raise-the-ceiling/transcript.md` as the template:

- `# Title — Speaker, Org`, then one line of context (event, date, who the speaker is)
  and `Video: <url>`. Get these from the description/info.json and the title slide.
- One paragraph: "Transcript from YouTube's auto-captions, lightly cleaned: obvious
  mis-hearings fixed, filler words and stutters removed. Slide images are frames grabbed
  from the video. Notes on cleanup are at the end." Then `---`.
- `##` headings where the talk changes topic (use the talk's own section slides when it has them).
- Paragraphs start with `**[mm:ss]**`, in order: the chunk's time, or a snippet time from
  `captions.json` when you start a paragraph mid-chunk. Fix punctuation where needed and add
  paragraph breaks. Keep the speaker's words; don't summarise.
- Slides go where they are discussed:
  `![caption](slides/HH-MM-SS-name.jpg)` and on the next line `*mm:ss · caption*`.
- Check names, products and quotes against the slide images. Slides beat captions.
- End with `## Notes on the cleanup`: every mis-hearing you fixed (`"heard" → fixed`),
  anything you kept but aren't sure of, slides you couldn't capture, and the note that
  timestamps are caption-chunk starts and slide times can trail the speech.

## 4. PDF and check
    S/pdf <folder>      # transcript.pdf + pages/page-NN.png
    S/check <folder>    # links resolve, timestamps go forward, lists unused slides
Look at a couple of `pages/` PNGs. Fix anything `check` reports.

## 5. Blog (only if asked)
Delegate to Gemini 4 Neon (antigravity provider) with `delegate_task`, using the brief in
`blog-brief.md` with the folder path filled in. When it returns, run `S/check <folder>`
(it checks blog.md links too) and spot-check that 3–4 of its quotes appear in transcript.md.
