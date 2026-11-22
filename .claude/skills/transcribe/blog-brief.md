Write `<folder>/blog.md`: an essay on the talk transcribed in `<folder>/transcript.md`
(slide frames are in `<folder>/slides/`).

Reader: a software engineer who codes with AI agents every day and wants to think this
talk through, not get a recap.

- Open with the thesis in a paragraph, then lay out the argument as the speaker builds it.
- Where it is strong: the ideas that hold up, and why.
- Where it is weak: hand-waving, missing counter-arguments, claims that don't fit
  engineering reality.
- What it means for daily agent-assisted coding: concrete practices, not slogans.
- Quote the speaker exactly, with `(mm:ss)` timestamps from the transcript. Never invent
  or paraphrase inside quotes.
- Embed 3–6 slides that carry the argument, with relative paths:
  `![alt](slides/<file>)` and on the next line `*mm:ss · caption*`. Use only files that exist.
- Subtitle line under the title: link the video and `[transcript](transcript.md)`.
- About 1,500–2,500 words. Plain, direct prose. Write only blog.md; touch nothing else.
