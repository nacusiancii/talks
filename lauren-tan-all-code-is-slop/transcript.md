# All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI

Talk at AI Engineer. Video: https://youtu.be/O_zcc6Xl12g

Transcript from YouTube's auto-captions, lightly cleaned: obvious mis-hearings fixed, filler words ("uh", "um") and stutters removed. Slide images are frames grabbed from the video. Notes on cleanup are at the end.

---

**[00:12]** All right. So again, my name is Poteto. I work on Grok Bot at SpaceXSI.

Can I just get a quick show of hands? How many of you have ever looked at code that somebody else wrote and thought, "that's all slop"? Well, I have too. But today I'm going to convince you that you can turn that slop into gold.

![all code is slop](slides/00-00-25-title.jpg)
*00:25 · all code is slop*

**[00:42]** I did something crazy last month: I shipped 3,000 pull requests to production.

Before agents, we never really cared about volume, except for the outliers. At my previous company we called these people "coding machines". People like Bret Taylor, who famously rewrote all of Google Maps in a weekend. Just an insanely productive engineer. And with agents, anyone can now be a coding machine.

My thesis is that the job of the software engineer, the meta of being a software engineer, is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity.

![i shipped 3,000 PRs to prod last month](slides/00-00-45-3000-prs.jpg)
*00:45 · i shipped 3,000 PRs to prod last month*

**[01:23]** Some people like to call this a software factory. But I like to keep it simple, and I think of it as all about trust. Not blind trust, but investing in your agent's environment so you can trust that your agents are going to do the right thing.

It takes quite a lot of effort to get there. It took me six months to get to a point where I could ship thousands of pull requests, a lot of them in my sleep. But it's certainly possible, and it will take you much less time than it took me.

![help agents write good code: from low trust to high trust](slides/00-01-45-trust-loop.jpg)
*01:45 · help agents write good code: from low trust to high trust*

## From low trust to high trust

**[01:56]** So let's start by talking about how we move from a low-trust environment to a high-trust one.

**[02:03]** This inverse pyramid is how I think about where to spend time on your agent's environment.

The first two layers are deterministic, using your code itself: things like good API design, architecture, refactoring, or using lint rules, type systems, compilers, and different kinds of testing. You can use both of these layers together to constrain what agents can do and force them to do the right thing by default.

![how do i trust my agents more? The Poteto pyramid](slides/00-02-05-potato-pyramid.jpg)
*02:05 · how do i trust my agents more? The Poteto pyramid*

**[02:32]** Verification, both runtime and formal, is a great tool to layer on to find bugs and check the properties and invariants in your system that you want to hold true, and also to help you check whether the agent understood your goals and your intent.

**[02:48]** And finally, you want to layer on a little bit of prose: things like rules, skills, AGENTS.md. Things that require judgment.

## Your codebase is a garden

**[02:59]** But let's start with your codebase. Agents generate their outputs based on their inputs, so the quality of the input really matters, and it just so happens that your codebase is one of the largest inputs.

So whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your AGENTS.md. It's far more reproducible when it's in code, and it lets you trust it more.

**[03:27]** The analogy I like to use is that your codebase is kind of like a garden. Code used to arrive a few pull requests at a time. I remember going into work in 2024 and reviewing the three pull requests that my colleagues wrote. Today that number is more like 300.

Every engineer is now a team of hundreds or even thousands of agents, and code is arriving so rapidly that it almost feels like a continuous stream. It almost feels organic, like a living thing.

**[04:03]** In this analogy, your codebase, the constraints you impose, the guardrails you put up, are the concrete foundations that the new code your agents write grows around, just like the building in this picture. So in many ways, the job of being a software engineer is becoming like gardening.

![Organic Architecture](slides/00-04-05-organic-architecture.jpg)
*04:05 · Organic Architecture*

**[04:24]** Because code is the biggest input for agents, any workarounds, anti-patterns, deprecated code, tech debt are now likely to be copied by the next agent, since they look like the established pattern in your codebase. It's like having weeds or pests in your garden: they spread everywhere before you know it.

![each copy makes the next copy more likely](slides/00-04-25-copies-spread.jpg)
*04:25 · each copy makes the next copy more likely*

**[04:51]** So you want to make your codebase as pristine as possible, so that agents are always copying the good stuff.

## Real examples: Dune

**[04:58]** All right, let's look at some real examples. Dune is a client framework we created for Grok Bot to implement this idea of organic architecture. It's not that interesting technically; you can think of Dune as kind of like Next.js for Electron apps. The interesting part of Dune is that it has a lot of constraints and lint rules that encode many of the lessons we've learned building desktop applications.

![dune: a framework for agents](slides/00-05-05-dune.jpg)
*05:05 · dune: a framework for agents*

**[05:26]** One such lesson is that anything that requires nuance to use well often leads to slop. The classic example is `useEffect` in React. It has its use cases, but it's often misused. Some people joke that you need a PhD to use `useEffect`. In other words, it requires a lot of nuance to use well, and agents are not good at using it.

So our solution has been to just ban it in product code. It's only allowed in a few places inside Dune's APIs. Effectively, this problem has been categorically eliminated, and we never need to catch it in code review again.

**[06:10]** Another interesting pattern we use is context through directory structure. One anti-pattern we saw with Cursor, which is an Electron app, is that agents would often import main-thread code into the renderer thread, which would cause long tasks and jank.

So in Grok Bot and in Dune apps, we've made this very conventional. We have two top-level directories literally called `electron-renderer` and `electron-main`, and imports between them are banned by our dependency graph analyzer and some lint rules. These are simple lint rules to set up, but it means one less thing to review and think about during code review.

![directory structure is a form of context](slides/00-06-40-directory-structure.jpg)
*06:40 · directory structure is a form of context*

## Agents and Markdown

**[06:56]** One more surprising thing I've seen is agents using Markdown (documentation, code comments, rules or skills) as a place to write down their justifications for not doing the right thing. Or, I don't know if you've seen this, they'll over-rotate on some small correction you made and treat it like a hard rule that can never be broken ever again.

![stop agents from writing unsolicited markdown](slides/00-07-00-unsolicited-markdown.jpg)
*07:00 · stop agents from writing unsolicited markdown*

**[07:22]** Here's another example from Cursor. Agents really loved using imperative timers: `setTimeout`, `requestAnimationFrame`, `requestIdleCallback`. They were using these as quick fixes, because they were really patching over an architecture clash between VS Code's imperative style and React's declarative style. So our choice of architecture actually made both the client's performance and the agents' performance much worse.

If you've done any performance work in JavaScript, you'll know that tons of timers being rapidly created and destroyed cause a lot of major garbage collection, which causes lag and jank.

![quick fixes considered harmful: the agent's comment "// release later, in case it comes back" (red) justified a setTimeout, which spread to 183 timers](slides/00-07-35-quick-fixes-timers.jpg)
*07:35 · quick fixes considered harmful: the agent's comment "// release later, in case it comes back" (red) justified a setTimeout, which spread to 183 timers*

**[08:03]** But the worst part is that agents wrote a lot of code comments, like you can see in red here, explaining why this quick fix was justified. Before you knew it, we had timers spreading everywhere, and the performance of the app really suffered.

**[08:20]** In Grok Bot, we learned our lesson, and we decided to just ban 99% of comments. They go stale easily, and humans don't really bother reading comments that much anyway. And again, they give an agent an escape hatch to justify not doing the right thing because it's hard.

![comments are liabilities: 65,824 → 1,229](slides/00-08-25-comments-liabilities.jpg)
*08:25 · comments are liabilities: 65,824 → 1,229*

**[08:41]** The worst part about comments, though, is that they're not enforceable. What seems well-intentioned, like "I'm going to tell the next agent not to do something", never ends up being anything you can trust.

So in Grok Bot and in Dune, we now have lint rules with good, helpful error messages telling the agent to fix the root cause, the real problem, rather than patch around it.

**[09:10]** Our general principle is that every time we correct our agents, it turns into one of these deterministic checks, or we think about how to categorically eliminate that problem in the code through better API design or better architecture. If you do this enough times, you'll find you have fewer things to look out for in code review. At some point you'll realize there's nothing left to review, and you can let agents merge most of their own pull requests.

![whenever you correct your agent: lint against it or categorically eliminate the problem](slides/00-09-15-correct-your-agent.jpg)
*09:15 · whenever you correct your agent: lint against it or categorically eliminate the problem*

## Verification

**[09:40]** Moving on: verification is also a big part of how we make our agents more autonomous and increase our confidence and trust in their work. Our code review process has now largely shrunk into looking at verification artifacts instead: videos, screenshots, diagrams, formal verification.

**[10:02]** The most basic example is runtime verification, which is just a fancy way of saying: give your agent a way to run the code for itself and use the debugging tools human developers use, like the Chrome DevTools Protocol.

**[10:16]** In our runtime verification skills, we have something we call a feature map. It's basically like a site map of all the features available in your application, from the user's point of view. With this, agents don't need to guess when you say "the thingy in the left sidebar". It gives you a shared vocabulary.

We also use custom CLIs inside these skills, so agents can reuse the same CLI and driver every time, which cuts down on token usage and is also testable.

![runtime verification: feature map + CLI](slides/00-10-42-runtime-verification.jpg)
*10:42 · runtime verification: feature map + CLI*

**[10:50]** Recently we've also started looking at formal verification. We now use TLA+ to do model checking of major user flows, such as notifications across multiple devices and platforms. We use Lean as well for proving certain algorithms. For example, we wrote our own custom virtualization library, and we use Lean there to check that we don't have flickering or jittering problems.

![formal verification: TLA+ and Lean](slides/00-10-55-formal-verification.jpg)
*10:55 · formal verification: TLA+ and Lean*

**[11:16]** We're still experimenting with this approach overall. It seems very promising, and we've already found quite a few bugs with formal verification. But it's certainly not a silver bullet; we're treating it as another tool, another layer in our agents' environment.

**[11:35]** This is a very fast video, but another thing we just started looking at is property-based testing for UIs. We use a library called Bombadil, and it has already caught a few UI bugs for us.

![UI property-based testing](slides/00-11-38-ui-property-testing.jpg)
*11:38 · UI property-based testing*

## A golden age of testing

**[11:51]** Zooming out: I saw this tweet from Cindy Sridharan. Six months ago she was talking about not being able to trust her agents because of subtle bugs that were getting merged. What was missing for her was the verification process. Now, six months later, she says 70% of her daily tokens go into verification. That tracks with what I see as well: most of my token usage goes to verification.

![Cindy Sridharan, 6 months later: 70% of daily tokens go to verification](slides/00-12-05-cindy-tweet.jpg)
*12:05 · Cindy Sridharan, 6 months later: 70% of daily tokens go to verification*

**[12:22]** If you look closely at her process, none of these are new or novel techniques. They're just good software engineering tools, but ones that might have been prohibitively expensive to use before, because they were hard to understand, write or maintain. Agents drastically cut that cost. We are entering a golden age of software testing and verification, because agents let us test everything to a much greater degree than used to be economical.

![testing techniques, pre-production to production (Cindy Sridharan's chart, redrawn)](slides/00-12-25-cindy-testing-chart.jpg)
*12:25 · testing techniques, pre-production to production (Cindy Sridharan's chart, redrawn)*

**[12:54]** Formal verification can also help you reason better about how your product should work and whether your agents really understand your intent and goals. I made a new skill called `statechart` in my plugin, pstack ("Poteto stack", in github.com/cursor/plugins), which helps you visualize state machines from the user's point of view. I find this much easier to review alongside the videos and screenshots we provide, so that's been great.

![/statechart in pstack](slides/00-12-55-statechart.jpg)
*12:55 · /statechart in pstack*

## The promised land

**[13:22]** Okay, now let's look at what the promised land looks like. What do you get in return for all this investment?

On the Grok Bot team, our velocity is taking off and rapidly increasing. Last month our team shipped a ridiculous 11,000 pull requests to production, which is a wild number. Our pace of releasing the client has also increased: we cut a new stable version about once a day.

![Grok Bot team merged 11k PRs in October](slides/00-13-35-11k-prs.jpg)
*13:35 · Grok Bot team merged 11k PRs in October*

**[13:54]** The core team is shipping much more, and we also have a lot more casual or drive-by contributors who don't always have a lot of context, but they're contributing too. In October, about 227 people contributed at least one pull request.

**[14:14]** With velocity accelerating, you might be thinking: isn't this going to be chaos? Isn't this going to be a bunch of slop? But actually, the share of PRs that get reverted has gone down and is steady at about half a percent.

![revert rate: % of commits reverted](slides/00-14-15-revert-rate.jpg)
*14:15 · revert rate: % of commits reverted*

**[14:30]** The really interesting thing about this shipping pace and volume is that Grok Bot's performance has not just stayed stable, it has improved on multiple dimensions compared to when we launched: startup, typing, opening new chats, switching chats. All of it has gotten faster.

Keep in mind, Grok Bot is still an Electron app, for now. So there is a ceiling. But it's already much faster than many other agent UIs out there. For an Electron app with this velocity and this many contributors, I'd say that's pretty good.

![velocity without compromise: performance metrics](slides/00-14-45-velocity-without-compromise.jpg)
*14:45 · velocity without compromise: performance metrics*

## Before you build a factory

**[15:11]** So before you jump into building a software factory and automating everything you can: whenever you correct your agent, try to do it by improving your codebase first. Start with a lint rule to prevent new occurrences of an anti-pattern, then clean up the old occurrences as well. Then make sure your verification story is really strong.

**[15:33]** A lot of this work is a prerequisite to automation anyway. If your inner coding loop produces slop, automating that loop just produces more slop, and you need to throw more and more tokens at the problem, which we all know is very expensive.

**[15:49]** Once you make these investments in your codebase, static analysis, and runtime and formal verification, you'll find that many things become possible with these foundations, and you can easily build your own factory on top of them.

![don't automate a bad loop](slides/00-16-05-dont-automate-bad-loop.jpg)
*16:05 · don't automate a bad loop*

**[16:07]** When you're ready, Grok Bot is a great way to build that outer loop. We have tons of connectors, routines that can kick off Cursor cloud agents, and projects, which let you orchestrate hundreds or even thousands of agents.

![Grok Bot as your outer loop](slides/00-16-15-outer-loop.jpg)
*16:15 · Grok Bot as your outer loop*

**[16:21]** As a quick example: whenever we cut a new release now, Grok Bot automatically spins up a new Cursor project that fuzzes the entire application, the entire build, and finds bugs by running the app and using it like a real user. Then it opens fix PRs for each bug it finds, and auto-merges them, as crazy as that sounds. That's because our codebase is good enough that pull requests tend to be good by default, and most product code we land no longer requires deep human review.

**[16:56]** So when you have solid foundations and good organic architecture, you can turn slop into gold, and you can ship with high velocity without compromising on quality.

**[17:09]** My name is Poteto, also known as Lauren. Thank you again for listening to my talk.

*[applause]*

---

## Notes on the cleanup

- **Product name.** The captions hear it as "Grokbot", "Graph Bot", "Grabot", "Gulp bot" and "Growth Bot". The slides say "Grok Bot", so I used that.
- **Company.** Kept "SpaceXSI" as written in the official video title (confirmed).
- **Name.** She says "Potato"; her online handle is spelled "poteto", so I used that (confirmed).
- Other fixes: "Brett Taylor" → Bret Taylor; "Dunanaps" → Dune apps; "a a of code comments" → a lot of code comments; "TLA Plus" → TLA+; "lean" → Lean; "runtime informal verification" → runtime and formal verification; "P stack" → pstack; "kick off cursor, cloud agents" → kick off Cursor cloud agents.
- "Cindy" (the tweet at 11:51) is Cindy Sridharan (@copyconstruct), per the slide.
