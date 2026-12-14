# Your Prompts Should Feel Delusional — Theo (t3.gg)

YouTube video by Theo Browne (t3.gg), published December 5, 2026. Video: https://www.youtube.com/watch?v=DkNUoPbqdQ4

Transcript from YouTube's auto-captions, lightly cleaned: obvious mis-hearings fixed, filler words and stutters removed. Screenshots are frames grabbed from the video, placed next to what he says while they're on screen. Notes on cleanup are at the end.

---

## Intro: delusional prompts and a 7.5/10 psychosis score

**[00:00]** We need to talk about prompts again, specifically delusional ones. I know normally we try to steer away from delusion. We've been fighting things like hallucinations in our agents for quite a while now, but I want to push the other direction. I want to encourage you guys to try and make your agents do things that shouldn't be possible.

I'm making this video because of this particular tweet from Lauren. I've been thinking about it a ton since she dropped it a few days ago, and I figured I should sit down and explain what she's describing here and some of the ways I've utilized similar techniques in my own work. Her tweet goes as follows: "your prompts should feel a little delusional." She gives a few examples: make this 100 times faster, delete half the codebase without breaking anything, turn every bug we've ever fixed into a property test, find all implicit invariants, formally prove them or find counterexamples.

![Lauren (@poteto) on X: your prompts should feel a little delusional](slides/00-00-20-poteto-delusional-tweet.jpg)
*00:20 · Lauren (@poteto) on X: "your prompts should feel a little delusional"*

**[00:44]** For once, I can say confidently that I am overqualified for a video. I had Neon go through all of my history across my agents and give me a psychosis score. It ranked me at 7.5 out of 10, but various aspects had me as high as a 9.5 out of 10, as well as a pretty rough dunk on my current sleep schedule down here.

![Gemini 4 Neon rating Theo's prompt delusion levels: Overall Psychosis Score 7.5 / 10](slides/00-00-54-psychosis-score-overview.jpg)
*00:54 · Overall Psychosis Score: 7.5 / 10 (Gemini 4 Neon)*

We'll go over all of this, but more importantly, we'll go over some examples of me using this for practical, real-world work that had surprisingly large impacts in the things that I was building, because a lot of these techniques are actually really useful for real-world development work. But I've got one more useful thing I want to show you guys first: today's sponsor.

## Sponsor: Blacksmith

**[01:27]** Can we have a serious conversation about self-hosting for a second? Because it's never been easier, but it's also never been a worse idea in many ways. On one hand, it's super cool: you can kind of just point Claude at your AWS account and get it to figure things out, maybe even set up your CI and move off of GitHub finally. But I would highly recommend against doing that, because there's something better than GitHub and self-hosting. It's today's sponsor, Blacksmith, and they have done a great job describing why you probably don't want to self-host your CI.

There have already been a ton of companies that moved off of self-hosted CI to Blacksmith. Arguably, we did this too with some of our Mac runners. And I'm so thankful we did, and I'm sure all these guys are too, because realistically speaking, the load that you see with CI is not something you should be renting a dedicated server for, especially if you have bursts that can go above and beyond.

**[02:13]** It's kind of crazy looking at our real traffic for T3 Code CI, because it will spike to unbelievable levels. Even right now as I'm filming this ad, we're seeing 146 vCPUs used, and it just dropped down to 100. When I started prepping to film, it was almost at 200. At our absolute peaks, like here on November 30th, we are seeing 550 vCPUs being used for all of our CI. Could we go rent a traditional box to handle all of that?

**[02:40]** We'd have to rent a ton of them, but yeah, sure we could. But it would probably end up being either more expensive or significantly slower if we're good about killing and spinning up boxes as we need them. Your option is either to have a queue that is slow as hell or idle machines that are costing you a ton of money.

Since they helped multiple companies transition off of AWS self-hosting, they actually got some crazy numbers here, and it shows just how severe this is. Before moving to Blacksmith, these guys were seeing P95s as bad as like a minute and 20 seconds just for waiting on the queue, by the way, and Blacksmith cut that by almost two-thirds. The one that frustrates me, though, is when jobs wait way too long to get started. The percentage of jobs waiting over a minute was almost 8% before moving to Blacksmith, which knocked it down to 2.3% on the worst days and down all the way to 0.27% on the best days.

**[03:27]** I could do a much longer rant about the cache, but the whole point of Blacksmith is that it makes things faster. So I'm going to wrap it up now and tell you to check them out today at soydev.link/blacksmith.

## Purging half the tests in T3 Code

**[03:37]** I think this video is going to make the most sense if we start with some simpler, more realistic prompts and work our way up. For a very simple, realistic one, here's a thread where I purged over 50% of the unit tests from T3 Code.

**[03:51]** Crazy that we're in a world where this is the simpler example, but I do actually think it is. This was code that merged, and it meaningfully improved the quality of experience contributing to T3 Code itself. I started with this screenshot where a bunch of releases had failed due to test flakes that were pissing me off a lot.

![Failed T3 Code release workflow runs from flaky tests](slides/00-04-04-failed-releases.jpg)
*04:04 · Failed release workflow runs that triggered the test purge*

I said the following: "I'm so pissed about the state of tests in T3 Code's repo. There's so much useless junk. Test times are getting insane. Failure rates and flakiness are absurdly high. I want to do a purge. I want to remove every single test that is not giving useful, clear signals. I'd estimate at least half of the tests in this repo can be deleted with little to no real-world impact on the quality and correctness of code. Tests that take a while, use timers, test basic DOM behaviors or JS logic, confirm things we already confirm via types, etc. Identify categories of tests that we don't need, then send off a swarm of Haiku 5.5 subagents and workflows to identify as many deletable tests as possible. Don't come back to me until you have a PR ready to go with a massive reduction in tests. Your changes should make tests run way faster with fewer useless failures and more signal." And then I triggered my full stop skill.

![Prompt to purge low-value and flaky tests with a Haiku 5.5 swarm](slides/00-04-29-purge-tests-prompt.jpg)
*04:29 · The "Purge Low-Value and Flaky Tests" prompt (Opus 5.5 High)*

**[04:55]** I sent this prompt at 14:56, and at 16:42, just under two hours later, it had a PR up. It was fine. I even then told it to go add a GIF or a picture of Thanos doing the Thanos snap in the PR description because I thought that would be funny. And I was right. It was great. Yes, these numbers are real.

![PR #22557: test: delete 11k low-signal tests so CI runs faster and flakes less](slides/00-05-15-purge-tests-pr-22557.jpg)
*05:15 · Merged PR #22557: +5,771 / −258,735 lines across 1,895 files*

**[05:19]** I deleted almost 260,000 lines of code from this codebase with no issues at all. In fact, the quality of the code that was being contributed went up as a result of this change. I chose this as a starting example because I think it really showcases the level of delusion that you can get to while also showing a low-risk example, because in the end, tests are tests. None of these things will affect users. They just affect how you are validating and checking your code. And if you do something like this and it goes fine, you can lean more in. If you do something like this and it causes problems, you can revert, learn from it, and adjust accordingly.

## Giving agents the tools to verify their work

**[05:51]** As you start getting into bigger and bolder prompts, it's really important that you have your project set up so that your agents have everything they need to verify the work. Imagine you were working on a new feature in your codebase and you had access to all of the code, but you had no way to run it, verify it, open up the app and click buttons in it, or use the data that you have when you're actually testing it as an end user or dev. That's where a lot of people leave their agents. They give them a few helpful commands they can run, and that's about it. If you really want your agent to be able to do this type of delusional work, they need to have all the tools and capabilities necessary to actually test the work as they do it.

**[06:32]** I have a bunch of videos where I talk about how to do things like that. But honestly, at this point, you could probably just ask your agent: "Hey, if I wanted you to work on this project more actively and do more end-to-end testing and debugging of your work as you go, what would be helpful? What are you missing when you try to verify your work?"

**[06:49]** One of the best ways to do that is to ask it to go through your own history. Funny enough, similar to what I did when prepping for this video, I told the model to go through lots of examples from my history and rate my psychosis.

**[07:02]** This is a silly way of doing this, but you can go so much further with it. I can't tell you how many evals I have built in things like the T3 codebase based on the real requests and responses I got in real threads that were not quite up to the bar that I had set for myself. When I noticed agents going off the rails and doing things I didn't like, I would try to collect a handful of examples, bring those to an agent, and say, "Okay, go through my entire history and find everything similar to this." Once I have that collection of failures, I can turn it into fake threads that I can then use as an eval to test changes until the problem goes away.

This is a very, very useful pattern that I have found an absurd amount of success with. And from that, you can get your codebase into a stage where agents can work for longer windows and unblock themselves more often, and bug you less with things that are broken, because they can verify they aren't broken before they bother bugging you.

## Cutting app and thread load data by 80%

**[07:51]** And that's when you start getting into fun threads like this one. Also, 40 days ago, showing how long I have been this particular type of delusional, but I do think this is a great example. Opus 5.5 having the generous limits it did really unlocked this side of me, and it was very fun. I'm still trying to do things like this constantly.

![Prompt to cut app and thread load data by 80%](slides/00-07-54-cut-load-data-prompt.jpg)
*07:54 · The "Cut App and Thread Load Data by 80%" prompt (Opus 5.5 High)*

**[08:07]** Here is a thread where I asked it to cut app and thread load data by 80%. For those who've been watching for a while, I have been working my ass off to make sure that as little data as possible is transferred from your server to the T3 Code app, so that if you're using it on your phone or on your computer on a bad connection with remote machines, you don't have to wait for 30-plus megs of data to load just to see the text response at the end of a thread.

**[08:30]** So I've been working hard on this for a while. I've built a bunch of benches into the T3 Code repo to verify and validate how much data is being sent in a bunch of common use cases with real-world data, but it was still not enough. The amount of data being sent over the wire was much higher than I wanted. So I decided to push Opus to go fix it.

"I'm still unhappy with the amount of data that has to be loaded in order to open a thread or load the app in the default state, especially when I'm on mobile. I would like to do everything in our power to reduce it significantly. I'm thinking by like 80% or so. I want you to iterate until you manage to get there. Bring in council" — another one of my skills — "both to theorize as to ways that you can cut as well as to approve the cuts that you make. You'll have to be a bit bold here, but I want to get the amount of data reduced significantly. You shouldn't need to load more than like 300 kilobytes max to see what's going on in the app. Let's be real. Perhaps we build on top of the PR I have open where the work is folded other than the final turn, final output."

This was voice-to-text, which is why it's not the cleanest thing in the world. This is back when my hand was really screwed up. I sent this prompt at 6:53 a.m. — not really doing myself a very good service by pointing that out — and it finished by 8:22 a.m.

**[09:38]** Yeah, didn't think it finished that quick, actually. The PR listed a bunch of different cases for my real-world thread data that it copied into a test database, because that's one of the things we added to the repo: the ability for an agent to copy from the real database that you're using, since most T3 Code contributors are using T3 Code, so they have a real database. As part of my dev loop, that gets all pulled in to test against.

![PR #24899: opening a thread loads 85% less data across seven real threads](slides/00-09-44-cut-load-data-pr-24899.jpg)
*09:44 · Merged PR #24899: 8,528 KB → 1,296 KB (−85%)*

And against these seven real threads, it made meaningful changes. New threads used to take 520 kilobytes; now they take 393. Opening this first thread was brutal: it took 1.4 megs, and now it's down to 200 kilobytes. Pretty much every case here is now under 300 as I had requested.

**[10:17]** There are a few that are still pretty brutal, like opening this particular thread that had 71 child threads. It used to be 3 megs; now it's down to 293 kilobytes. The total reduction across all of the test cases that this PR included was 85%, going from 8.5 megs down to 1.2 megs. Pretty sizable jump. I could have probably gone further. At the time it would have been a bit hard because Opus 5.5 was like the only model even close to this tier at the time. We now have a couple more with things like Neon and Fable, which does help a lot, because when one model fails to find the opportunities, another often can.

## Halving binary and WASM size on ts-rust

**[10:51]** And this is where we start to get into some really fun ones. This thread is not going to be particularly viable for me to scroll to the top of because it ran for about a week and a half, if I recall.

**[11:01]** This is for my TypeScript Rust port specifically. A lot of progress had been made on `bun check` and `tsrs`, the other two Rust type checkers for TypeScript, and I wanted to see if I could get my `ts-rust` port a little bit closer. I had tried this on GPT-6.2, Sol, and Astra and had no luck at all. As I mentioned in those videos, I then moved over to Opus and Fable and it made meaningfully better progress. What I did not expect was to see Neon just absolutely dominate here.

**[11:28]** If you are trying these types of bold prompts around performance stuff, I highly recommend having Neon be one of the first ones you try. It has shown to be absurdly good at this type of work. I have one particularly killer example near the end that we'll get to. Not to self-plug, but as someone who has hated Gemini models for a while, I was also one of the first to notice how good Neon is. It seems like we've all caught on now. So if you want to continue supporting my delusions and psychosis in hopes that I continue to somehow be like one to two days early on things, you might want to hit the subscribe button because it will help you keep up as well. It also helps a lot to know that you guys like these types of videos where I dig into how I'm actually prompting and pulling all of this together. I always see the comments and I know you guys love these. I appreciate each and every one of you. If you're one of those folks, the sub button helps a lot, too.

**[12:13]** Back to this "halve the binary and WASM size" prompt, because I actually think the prompt's a good example. I did a `/goal` because it's a good way to make most models continue working on a thing indefinitely. I find that Anthropic models tend to not need it as much. Gemini benefits from it just because it likes to stop a bit more than it should. It's basically the only way to get an OpenAI model to run for more than an hour, but then it just kind of falls apart right now anyways. So yeah, I've actually found `/goal` to be pretty useful with Gemini models and less so with other things.

![The /goal prompt for ts-rust in Theo's Bold Prompts reference list](slides/00-12-23-ts-rust-goal-prompt.jpg)
*12:23 · `/goal` prompt for `ts-rust`: halve native & WASM sizes, beat `bun check` and `tsrs`*

Here I did: "`/goal` Iterate on `ts-rust` until two things are true. First, the bundle and binary size is half the size of the current Go version. And two, the WASM bundle size is half the size of the current one." Actually I did three things, not two here: "Three, the performance is faster than both `bun check` and `tsrs`."

**[13:02]** This is a bold goal that other models failed pretty absurdly poorly. It did phenomenal. It kept going until I stopped it because I wanted to save my tokens for some other work. And when I asked it to give me a visualization of how much progress it made, it showed where it was at. It ended up 6.1 times smaller than the public `tsc-rs` version and also 31.5% the size of Go `tsc`. The WASM bundle was trimmed a ton as well.

![ts-rust native size, WASM size, and speed progress summary](slides/00-13-21-ts-rust-size-progress.jpg)
*13:21 · Goal dashboard: 5.08 MB native (6.1x smaller than `tsc-rs` 0.8.0), 2.06 MB WASM, 4.11s full-speed*

**[13:31]** And the speed part was fun, because on the non-compact version — the one that isn't trying to be as small as possible — it won in every measurement. In this new small version it was maintaining in parallel, it wasn't quite there yet. It gave this awesome breakdown visualizing just how fast it was compared to the previous versions and `tsc-rs`, which is the last public build I have of `ts-rust`. And it looks pretty significant across the board that it won, which is nuts.

![Typecheck wall time across all 6 benchmark repos](slides/00-13-51-ts-rust-benchmarks.jpg)
*13:51 · Typecheck wall time across 6 benchmark repos vs. `bun check` 1.4.5, `tsrs`, and `tsc-rs` 0.8.0*

## Exploratory slop as proof: mobile reopen speed

**[14:02]** Yeah, I'm still blown away with the frequency at which these things work. And here is where we get into a particularly fun example that I think will also showcase how you can make this work even if the resulting code isn't quite what you're looking for.

I had a prompt that I wrote for Opus and then bumped up to Neon, where I wanted to continue iterating on the speed at which my phone would relaunch the T3 Code app when it was in the background, because I noticed it was taking a lot longer than I wanted it to to load a thread that was already working when I was resuming the app to see where things are at.

![Theo's X post comparing Opus (8%), Fable (30%), and Gemini 4 Neon (86%)](slides/00-14-35-mobile-reopen-tweet.jpg)
*14:35 · Opus tapped out at 8%, Fable at 30%, Gemini 4 Neon came back with 86% after 12 hours*

I asked Opus to do the work, and it tapped out at around an 8% improvement. I asked Fable to do it, and it got 20% better. I told it to be bolder and try crazier things, and it ended up tapping out at around 30%. I was asking for 50% — I actually asked more, I think I did like 80% faster or something initially, couldn't get there, bumped down to 50, and Fable and Opus still both tapped out. I assumed this one was just not realistic due to architecture decisions or other things that were making it inherently slow. But on a whim, I asked Neon to take a look at the existing code: if it liked it, use it; if it didn't, throw it away and start its own thing. And it came back after 12 hours with an 86% improvement.

**[15:08]** It's not always 83% faster; it's sometimes only 56% faster, so I thought that was worth noting. But it shows in the iPhone 17 Pro simulator it was using that a cold reopen was 71% faster. On the iPad, it's 83% faster. And for warm resumes, it was 83% faster, which is huge — knocked it down from 4.5 seconds to 700 milliseconds.

![Mobile Reopen Overhaul A/B benchmarks on iPhone 17 Pro, iPad Pro 13", and Android 16 Fold](slides/00-15-12-mobile-reopen-benchmarks.jpg)
*15:12 · Cold reopen (−56% to −83%) and warm resume (−72% to −83%) release A/B medians*

And you can see over all of its different renditions how these times collapsed. You can clearly see this huge drop for cold and also warm reopening as it started to make this progress.

![Optimization trajectory across 11 measured waves](slides/00-15-42-mobile-reopen-trajectory.jpg)
*15:42 · Optimization trajectory across 11 measured waves*

**[15:48]** This one frustrated me a lot because I had just burned a lot of tokens with Fable trying to get this done. So I switched back to Fable because I was curious why it did so poorly and asked outright: "Why did Neon do so much better than you at this, Fable? You said that this couldn't be done."

"Neon did better because it fixed the case you reported and I did not. I measured only cold launch. Your complaint was reopen after sleep, and I never even built a benchmark for it."

![Fable 5.2 explaining why Neon beat it](slides/00-16-19-fable-explains-neon.jpg)
*16:19 · Fable 5.2: "I measured only cold launch. Your complaint was reopen after sleep, and I never built a benchmark for it."*

That's another thing that can be very helpful, and I often start these types of delusional explorations with finding a way to measure the thing, because the agent will gladly work indefinitely on crazy things as long as there's some end goal that it can validate against.

**[16:24]** This does come with a catch, though. The PR that it made is 36,000 lines of code added. Julius still just asked me right before I came up if I should merge this or not. I'll be real: probably not.

![PR #47395: Neon's exploratory mobile reopen overhaul (+36,192 / −4,048 lines)](slides/00-16-31-exploratory-pr-47395.jpg)
*16:31 · Neon's exploratory PR #47395: +36,192 / −4,048 lines across 276 files*

**[16:39]** But that doesn't mean you're not going to feel the performance wins soon. How are you going to feel the performance wins if I'm not going to merge the PR? Because the PR was exploratory. It was to see what could be done. And now I have a reference point that I can throw other agents at. I can take a gigantic pile of code that Gemini wrote that proves it's possible and bring it to different agents. In this case, I brought it to Fable and said that the PR has some insane wins, but the rest is a bit big: can we get the biggest wins into simpler, smaller PRs somehow?

**[17:13]** After about an hour, it had created a PR that was just fixing the warm-wake issues that were some of the most frustrating that I was experiencing. And from there, with the Android simulator it had access to, it was able to do a 68% performance improvement, going from over 4 seconds to load to under 1.5 seconds with just 300 lines of code changed roughly.

![Fable 5.2 extracting the warm-wake win on the Android 15 emulator](slides/00-17-28-fable-extracted-win.jpg)
*17:28 · Extracted warm-wake win: 4,171 ms → 1,352 ms (−68%) in 3 files (+299 / −60)*

After a few more tests were added, it got a tiny bit bigger, but it's still a hundredth the size of that other PR, and it contains the vast majority of the wins. So this one was able to merge without issue.

![Merged PR #48468: mobile resume replaces a dead socket without waiting for its probe to time out](slides/00-17-34-warm-resume-pr-48468.jpg)
*17:34 · Merged PR #48468: +370 / −61 lines across 3 files*

**[17:44]** And while I am here filming this, I also have more agents in the background going through all the other wins, trying to pick them out and make new PRs for those. So even if you do one of these delusional explorations and the result is a giant pile of slop that you can't merge, simply proving to your agents that it is possible to get the wins you're looking for helps steer them towards the place that you want to end up long-term. So don't think that this type of unwatched, unmaintained slop work is useless. It's only useless if you don't have the right systems to get value out of it.

## Nudging agents to boil the ocean

**[18:14]** One other thing of note is that your agents probably don't know just how far they can go. Because let's be real: the data they're trained on is from a world before most of this was possible. These types of crazy rewrites just didn't make sense when a team had to maintain them. Now that agents can maintain them overnight, things are quite different. So something I've been thinking about forever, like replacing Git for worktree cloning, suddenly is a little more viable.

![Prompt exploring replacing Git for worktree speed](slides/00-18-18-replacing-git-worktrees.jpg)
*18:18 · "Replacing Git for Worktree Speed" prompt (Gemini 4 Neon)*

In order to get the model to actually go down these paths, you sometimes have to nudge it, though. You can see that from some of my wording in my prompt here: "It's time to get more bold with how we think about worktrees in T3 Code. I really don't think Git is the right tool for us to be creating these. We could definitely do our own thing that's significantly more performant, especially on Macs. Let's explore lots of other options and really not be scared of boiling the ocean."

So you see words like "bold," "we can definitely do our own thing," "not be scared of boiling the ocean." These types of pieces let the model know: this is exploratory, we can go a bit further here, we can take some risks here, we can try things that don't seem reasonable here.

## Reviewing my 7.5 / 10 psychosis score

**[19:18]** All that said, it's questionable how much you should trust me here, considering that I have an overall psychosis score of 7.5 out of 10. There are some pretty funny sections in here.

As I mentioned before, on `"Boil the Ocean" Scope Amnesia`, I scored a 9.5 out of 10: "When a minor annoyance hits you, you do not fix the annoyance. You propose replacing foundational infrastructure of modern computing." For example, when I wanted to replace `tsc` and also beat Bun's times with my drop-in package for replacing TypeScript, as well as halving the binary and WASM size — I touched on those a little bit. My desire to replace Git for worktree creation. Inventing my own version control system because I lost a folder one time for Lakebed — I will stand behind this one, that's going to be such a cool feature when I finish it. Building my own local music player for my local network so that my team can control music in the dining room a bit more easily; I was complaining that it felt slow despite having a 600-megabit-per-second connection over Wi-Fi, so it should have been able to make it faster — eventually, it did. I got it to set up an entire computer remotely, locally, just using an IP-KVM; it handled that great. Told it to go make a complete game from scratch that was trying to combine a bunch of my old favorite things — there will be a lot more about Slopfarmer in the future, don't worry. A casual Chrome replacement. You get the idea.

![Psychosis report section 1: "Boil the Ocean" Scope Amnesia — 9.5 / 10](slides/00-19-53-boil-the-ocean.jpg)
*19:53 · Section 1: "Boil the Ocean" Scope Amnesia — 9.5 / 10*

**[20:30]** It then calls out my habit of doing arbitrary-number and Thanos-snap-style prompts, where I said cut this app into pieces and cut the thread load data by 80%; fix the loading of the usage tab — this one's actually about to land, it's 90% faster and actually pulled it off; audit open PRs for cleanup; purge low-value tests to cut flakiness; cut T3 costs below $1,000; improve every referenced metric that we possibly could; token utilization and T3 Code share as well — that was a fun one to explore.

![Psychosis report section 2: Arbitrary-Number / Thanos-Snap Syndrome — 8.5 / 10](slides/00-20-31-thanos-snap-syndrome.jpg)
*20:31 · Section 2: Arbitrary-Number / Thanos-Snap Syndrome — 8.5 / 10*

**[21:02]** It seemed that it did not like my council skills. It might be because it noticed that I called Gemini the jester. This example it showed was the undisputed hall-of-fame exhibit, where I told it to make a design glow-up video and it was the worst thing I've ever seen. I said: "I hate literally everything about this. I take back what I said about cute. Consult council and iterate until all of them would score 9 out of 10 or higher on categories like 'tolerable', 'not cringe', 'clear', 'tasteful', etc." I mentioned Grok 4.7 in this as well — god, that hurts me. That was a while ago, huh? And I was working on this from 11:37 p.m. to 4:43 a.m. I'm really outing my sleep schedule here, aren't I?

![Psychosis report section 3: Council & "Cringe Meter" Psychosis — Design Glow Up Promo Videos](slides/00-21-11-council-cringe-meter.jpg)
*21:11 · Section 3: Council & "Cringe Meter" Psychosis — 9.0 / 10 (Hall-of-Fame Exhibit)*

**[21:35]** It made fun of me for this even more here. Apparently 2 a.m. is when I prompt the most. To my credit, that is when people stop hitting me up for meetings, so it's actually a pretty convenient time to code. Even now, it's like 9:30, and I'm really excited to go code when I'm done filming. Apparently, despite the fact that in this particular window of five months I had recorded over 386 prompts between 2 and 3 a.m., I've only prompted at 10 a.m. a single time in that same window. I cannot help what I am, and what I am is somebody with a really bad sleep schedule.

![Psychosis report section 4: The 2:00 AM Sundowning Effect — 8.5 / 10](slides/00-21-39-sundowning-effect.jpg)
*21:39 · Section 4: The 2:00 AM Sundowning Effect — 8.5 / 10*

**[22:05]** This bottom section in particular is quite fun: why I'm a 7.5 and not a 10, with two mitigating factors. The first is that I am lucidly delusional. Right before pitching something unhinged, I almost always ask: "How insane is this?", "Am I crazy for thinking this?", "Push back on this," or — from my phone three times in three minutes — "On a scale of 1 to 10, how paranoid am I about performance?" And when the agent shows me real trade-offs, I actually back off and cut scope.

But then the second part that's important: reality keeps enabling me. Clinical psychosis requires detachment from reality. "Your actual problem is that enough of your absurd prompts actually shipped. PR #22557 did cut half the tests. PR #24899 slashed payload data. PR #49160 is actively speeding up the usage tab. `frp` really did handle 10,000 simulated tunnels in 850 megs, and WoodRig actually compiled a signed universal macOS `.app` file for Slopfarmer." Seems like this works.

![Psychosis report conclusion: Why You're a 7.5 and Not a 10](slides/00-22-08-why-7-5-not-10.jpg)
*22:08 · Why You're a 7.5 and Not a 10: lucidly delusional, and reality keeps enabling you*

## Outro

**[22:59]** Hopefully this gives you some realistic examples of how you can prompt in a way that is admittedly a bit more delusional, but importantly can actually work. In a world where agents are more than happy to solve these types of absurdly long, complex, hairy tasks, it is irresponsible of us to not take more advantage of it.

So let me know what you guys think: am I going insane, or is this actually viable? I know it has to be a bit — I just showed you real examples of me doing it — but I'm curious if y'all have been seeing the same levels of success in your own work. Have you been pushing the models to do more crazy things that just never made sense before, or are you just using it to close Jira tickets as you have for the rest of your career? Let me know what y'all think. And until next time, peace, nerds.

---

## Notes on the cleanup

- Section headings are mine; the video has none.
- Lauren (`@poteto`) tweet at 00:20: captions heard "Fix all implicit invariance"; the tweet on screen reads `find all implicit invariants, formally prove them or find counterexamples`.
- Blacksmith sponsor read: "down all the way to 27% on the best days" → `0.27%` (confirmed by the "Jobs waiting over a minute" bar chart at 03:12, where the best week drops just above 0%); "Macr runners" → Mac runners; "about the cash" → about the cache; "soy.link/blsmith" → `soydev.link/blacksmith` (from the video description). Sponsor charts were not saved as slides.
- Model, tool, and machine names checked against screenshots: "Haiku 55 sub aents" → Haiku 5.5 subagents; "Opus 55" → Opus 5.5; "GBD62 Soul and Astra" → GPT-6.2, Sol, and Astra; "open eye" → OpenAI; "wom size" → WASM size; "TSC, which is the last public build I have of TS Rust" → `tsc-rs` (slide at 13:51 shows `tsc-rs 0.8.0 public`); "Groc 47" → Grok 4.7 (slide at 21:11); "Slot Farmer" → Slopfarmer (slides at 20:31 and 22:08); "FRP" → `frp`; "Woodri" → WoodRig (slides at 00:54 and 22:08); "lakebed" → Lakebed.
- Other mis-hearings fixed from slides and context: "D3 code" → T3 Code; "coal launch" → cold launch (slide at 16:19); "Julia Still" → Julius still (inferred; Julius is the T3 Code lead); "having the binary and was wom size" → halving the binary and WASM size; "felt so" → felt slow; "thread low data" → thread load data; "reference metric" → referenced metric (slide at 20:31); "token utilization in T3 code sharing" → token utilization and T3 Code share (slide at 20:57); "for my phone" → from my phone (slide at 22:08); "attachment from reality" → detachment from reality (slide at 22:08); "PR2,557 ... 24899/ payload data. 49160s" → PR #22557 ... PR #24899 slashed payload data. PR #49160 is (slide at 22:08); "geo tickets" → Jira tickets; "these nerds" → peace, nerds.
- At 20:51, he says "Cut T3 costs below $1,000" (kept as spoken); the thread title on screen reads `Cut T3 Connect costs below $1k`.
- Timestamps are where the caption chunk or sentence starts; slide timestamps are where the frame was grabbed, so they can trail the speech by a few seconds.
