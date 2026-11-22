# Poteto (creator of pstack) on shipping thousands of PRs a month at SpaceX — Matt Pocock, live

Video: https://www.youtube.com/watch?v=MN9dGgmLyso

A live conversation between **Matt** Pocock (host) and **Lauren** Tan, a.k.a. Poteto. Transcript from YouTube's auto-captions, lightly cleaned: obvious mis-hearings fixed, filler words and stutters removed. The captions don't say who is speaking, so the speaker labels are mine, worked out from the conversation. Section headings are mine too. Notes on cleanup are at the end.

---

## Intro

**[00:00] Matt:** Hello folks, I've got another treat for you today. Last time on this podcast-y thing we had Uncle Bob, and we talked about software quality, agents, lots of cool stuff. Now we have an incredible guest who I'm delighted to welcome, who's been exploding on Twitter recently about software factories, increasing the quality of your work, increasing your velocity, and climbing the trust ladder with agents so you can ship more and more. It's Poteto. Welcome, thank you so much for joining.

**[00:36] Lauren:** Thanks for having me. Very excited to be here. Big fan of yours.

**[00:41] Matt:** And a huge fan of yours. People have been talking about this like it's the meeting of the skill minds, the skill Mount Olympus or something, because we both have very popular skill libraries. As I was saying before we started, I haven't used a ton of yours, and I want to get all the juice out of your brain so I can use it properly.

**[01:01]** Where I want to start: you gave a talk about ten days ago and posted it on X, and it went absolutely nuts. "How I shipped 2,500 PRs last month to production," about 3 million views. I watched it, loved it, recommended it, and I want to run this almost as a Q&A of that talk, because I had tons of questions. You talk about a trust ladder with agents: as you trust agents more, you can get them to do better things, or scale up to more agents. So what's your story of climbing the trust ladder, and how did that work when you got to SpaceX?

## Climbing the trust ladder

**[01:56] Lauren:** The journey began even before I joined Cursor, which is now SpaceXAI. I used to work at Meta on the React team. After Meta I took a month off because I was feeling burnt out, and of course, what do you do when you're burnt out? You start a new side project. I was using AI to write code, but I started to realize I was spending so many hours micromanaging one agent.

**[02:36]** At the time, around January or February, people were really obsessed with orchestration. This was before things like the Cursor agents window had become popular, so people were still in TUI land, in their terminal, all talking about the custom orchestrator they'd built. I got a bit nerd-sniped by that. While building my toy project, I got nerd-sniped by "how do I make my AI coding setup more efficient?"

**[03:13]** I took a step back and realized I was spending all this time micromanaging a single agent. I was creating skills, and finding it quite hard to measure the impact of a skill, so I was flying blind, but iterating really fast. That project eventually became the basis of pstack, even though I didn't know it at the time. That early set of skills is still open source if anybody wants to look: it's on my GitHub as poteto/noodle, n-o-o-d-l-e. In there you'll see some skills and a "brain" directory.

**[04:06]** I was really interested in how to extract my own ability and give it to the agent. I realized all I was trying to do was teach the agent to write code more like me and do workflows more like me, and skills were an entry point to that.

**[04:28]** After I joined Cursor, I started working on the agents window, and it had a lot of performance issues; it was pretty laggy. Since I had React experience, I was asked to help out. That beginning of the Cursor journey was very manual. I was deep in flame graphs and heap snapshots, trying to see why exactly the app was so slow. And I came back to the same realization: I was the bottleneck. I was doing everything manually. I was the meat proxy between my agent and Chrome DevTools, and I was really annoyed by that.

**[05:18] Matt:** What month is that? Where are we in the timeline?

**[05:22] Lauren:** I joined Cursor in March, so this was probably early April. I didn't have any skills; I'd abandoned my personal skills because I didn't think they'd be relevant anymore. But working on the agents window, and now on Grok Bot, I realized a lot of the lessons from building that initial set of skills were very relevant, especially around verification and being very rigorous in your work. In my experience, even the frontier models tend to take shortcuts. They tend to do the easy thing. So a lot of the skills I've built are about how to make the easy thing the right thing.

## Domain expertise matters more than ever

**[06:22] Matt:** Distilling your expertise and turning what you do every day into processes feels super familiar to me; it's exactly what I've been doing with skills. A lot of people think domain expertise is getting less useful as people rely more on AI. What do you think, as a vibe check before we start?

**[06:51] Lauren:** I actually feel domain expertise is more important than ever. I think I wrote this on X at some point: as the models get smarter and more capable (the frontier models are just so good; I love Opus 5.5, by the way), the bottleneck is no longer the agent. It becomes your ability to express your intent and goals clearly enough that the agent can understand and carry them out.

**[07:33]** That's why I think people with a lot of domain expertise have a huge advantage, especially if they're a bit techno-curious. Think of a doctor, a lawyer, someone with deep expertise in a non-engineering domain. If they're just a little tech-savvy and can figure out how to use agents, they can build really great products, if they have a clear enough vision and can articulate it so the agent can build it. That's really the bottleneck these days: the transfer of your intent and vision to the agent.

**[08:23] Matt:** I've been obsessed with language basically since agents dropped. Thinking constantly about the composition of words, how to make things sharper, what might be hidden in the phrases I'm using. What I love is when you find a word the agent hooks onto, and it goes, "Okay, I'm going to reinforce that word and reuse it in my thinking traces." TDD was an early example. There's a lot of chat about whether you should use TDD with agents. It doesn't matter: what you're doing is getting the agent to think about TDD, write tests, prioritize things differently. And that's why I think grilling works so well.

**[09:11] Lauren:** Yeah, it draws those words out of you. Or at least it helps the agent understand your thinking so it can propose those words, and you can say, "Yes, exactly that."

**[09:23]** I've actually copied some of the tips you've shared. One of my favorites from the past couple of weeks is about reducing or eliminating tautological tests. One of my pet peeves with agents is all the useless tests they write. Not many people necessarily know the word "tautology," especially if English isn't their first language, but there's a lot of meaning in it. It's almost compressed: you compress a lot of intent and meaning into words. I totally agree. I've always been interested in language, both programming languages and natural human languages and how they came to be. With agents it's like natural language meeting programming language, but it's all language under the hood. It's all communication.

**[10:23] Matt:** Totally. I did a drama degree, so I've been thinking about language and Shakespeare for a long time, and this all feels very familiar.

## The Michelin kitchen, not the software factory

**[10:31] Matt:** The thing I want from you is the software factory stuff. "Software factory" is the big buzzword, and it's what I'm thinking about too; I'm releasing a course in that direction. It's scaling yourself up to PR numbers that sound ridiculous to people who don't understand how this works. I want to get from people running one to five agents today up to hundreds of agents at once, and how that functions. So I'd love to hear your metaphor of the Michelin kitchen instead of the software factory, because I think it says a lot about how you think about this.

**[11:20] Lauren:** I've never really liked the term "software factory." Not because it isn't accurate, but when a lot of people think "factory," they don't equate it with quality or craft, which are very important to me and to a lot of technologists building products. We care about the user experience and the things we're building. So while I think "software factory" is apt, it can conjure up negative connotations.

**[11:58]** "Michelin kitchen" is what I've landed on. It feels much more aspirational, and I like the metaphor because I like food (I'm called Poteto, of course) and I like cooking. When you cook a meal for yourself, it's utilitarian: you're just trying to feed yourself and survive. But it can be transformed into art. That's what a Michelin-starred chef, or any good cook, can do: take something ordinary and turn it into a delicious meal that takes you back to your childhood.

**[12:39]** It mirrors the trust ladder I talk about. Imagine your journey as a home cook. You do all the cooking yourself: you cut the vegetables, do the prep, do the cleanup. You're a one-person show. Now a thought experiment: you're cooking a meal and you add people. Your partner, your brother, your sister, and suddenly your whole family is in the kitchen. Most people would get very stressed by that. So many people mucking around in your kitchen with no idea where the utensils are.

**[13:27] Matt:** I have a max capacity of one person in the kitchen.

**[13:28] Lauren:** Absolutely. So it's apt, because when you ask how to go from being a solo cook to having a few sous chefs helping you, how do you divide the work in a way that makes sense? Not dividing work for its own sake, but so the whole is better than the sum of its parts.

**[14:00]** The Michelin kitchen works really well there. If you become a chef, you're not cooking all the food yourself anymore. You're almost the tech lead of the kitchen, or its CEO. Chefs have to organize the whole kitchen: when to order ingredients, how to store them, how and when to prepare them. It's a whole job that isn't just cooking.

**[14:36]** That mirrors how engineers write code today. You're not writing the code yourself anymore; you have agents. But you as the human are still responsible for the final outcome. Your name and reputation are still attached to the work. So how you set up your kitchen (your skills, your environment, your codebase) is ultimately the new set of ingredients that go into building product.

## Verification: hands and eyes for the agent

**[15:12] Matt:** What I love about your approach is how much focus you put on the environment the agent operates in. A lot of people think: the agent is good, I probably can't make it better, let's trust what the model people put into the harness and model combination. I can't mess with Claude Code's internals or whatever. But you can change the environment the agent operates in. You can change the codebase and give it tools for verification, so it can verify its own work. What I loved in your talk is how much focus you put on verification. That's the lever for generating trust. Can you talk about what that concretely looks like? Let's look at practical ways people can improve their own kitchens.

**[16:14] Lauren:** I've said this a lot: even if you don't use pstack or your skills, the single most important skill in your toolkit is verification. For those who don't know, it's the idea that you give your agent hands and eyes, so the agent can run the code, interact with it like a normal user would, and also debug it: take traces and snapshots.

**[16:56]** Funnily enough, that was the first skill I built when I joined Cursor, and it's what started to let me climb the trust ladder in a way my other skills hadn't. No matter how good some of the others were, like the how skill, the why skill, the unslop skill, I was still the proxy between my agent and the output. If the agent can't see the result of its work, there's no way it can iterate.

**[17:34]** That's where people start talking about loops. "Loop" can seem abstract; what is an agent loop? To me, the most important part of a loop, the part that makes it a loop, is verification, because the agent can verify its own work, and that takes you out of the equation.

**[18:04]** One of my very first use cases for verification was the performance work on Cursor's agents window. I wanted to get to a point where I could do hill climbing, a term I think the labs use a lot: you have some rubric or way to score something, and because you have a loop, an agent can continually try to improve it. Andrej Karpathy also famously released something called autoresearch with a lot of these ideas.

**[18:43]** So verification is probably the most important skill in pstack and many other toolsets, and the most important thing to focus on. I've spent a lot of time tuning the verification skill. And internally, every app that Cursor / SpaceXAI has now has a verification skill that is auto-maintained. It's become critical infrastructure for our team, because everybody uses it.

## Why the verification skills have their own CLI

**[19:24] Matt:** And you went pretty far with that. In your talk you showed that you built a custom CLI for it. What does that CLI do, and why did you build it? It shows how deep you're going.

**[19:39] Lauren:** This was a tip I learned early on. Back in January or late last year, the big concern was the context window. Compaction and summarization weren't that good yet, and there was almost a meme in the community that once your agent compacted once, it became kind of stupid for the rest of the session. So there was a lot of thinking about being very efficient with context, and that was the inspiration for the CLI in the verification skills.

**[20:34]** Now it's less about context, because harnesses have gotten a lot better at summarization, though I still think there are benefits to a clean context window. The CLI is really a way to take the deterministic parts of what the skill does, encode them in a script or CLI, and take away judgment that would otherwise be spent unnecessarily.

**[21:08]** I think of agents and skills as a gradient. Some parts of the work are entirely judgment-based: things that require thought, putting together multiple pieces of context. Others are deterministic. If you want to refactor code from one pattern to another, that's very mechanical; you don't need an agent to come up with it in a novel way each time. You'll see this in a lot of my other skills too: I extract the deterministic parts into code and leave only the parts that require judgment to the agent.

**[22:00]** So I think of the CLI as a wrapper, with light instructions on how to use the custom tools inside the skill. I don't think the CLI is that interesting on its own. It's not novel software; it just talks to Playwright and the Chrome DevTools Protocol and calls a bunch of APIs. It's glue.

**[22:24] Matt:** No, it's fascinating, because it's a way of hiding information from the skill. It keeps the skill quite small, I imagine, and delegates the complicated deterministic stuff into a script within the skill. You're compressing information and making the agent do things more consistently.

**[22:45] Lauren:** Yeah. And if you care about the context window, it helps, because the agent doesn't need to reinvent things.

**[22:56]** One thing I noticed early on, before we had a CLI, was that the agent would try to verify its work but basically rebuild the world each time, and every agent did it differently. That's very inefficient, and not just in context but in speed: an agent had to go off and write the scripts, test them, find they don't work; the last agent had one that worked but discarded it. So it was obvious I should turn it into a CLI inside the skill, so every agent that uses it benefits.

**[23:38]** It's also a good push for people: how much of your skills and rules could actually be deterministic? One of my core principles is making efficient use of determinism and non-determinism. Let agents shine at the non-deterministic parts, because that's what they're trained for, and make the mechanical, straightforward parts pure determinism. You see this in migrations too, another big thing I've talked about: moving from one technology to another, especially one that's better for agents. A lot of that migration can happen through scripts and CLIs, like codemods that crawl the abstract syntax tree and transform code mechanically. A script does it instead of the agent.

## Constraints: the Dune framework

**[24:52] Matt:** Totally makes sense. There's another thing there: you're taking stuff away from the agent and putting it into the environment. If you notice something the agent always gets wrong, you want to make it impossible within the environment. That comes down to code quality. I talk a lot about what a good codebase is, and a definition I like is: a good codebase is one that's easy to make changes in without things screwing up. That means lots of guardrails, so the agent or the human is constrained to very narrow paths. You talk about that in your talk, not only for automated checks (linting, type checking and so on) but in how you design abstractions. I think you even built a framework for your agents to work in. How important is that compared to other things you could be doing, like building features or shipping work?

**[26:14] Lauren:** I almost feel the new job of the engineer is really to spend time on the environment. I almost tweeted this yesterday. If you haven't spent time building trust in your agents, building skills and tools, you can get stuck very low on the trust ladder. You don't trust your agents' work, so the only way to cope is to lock in and micromanage them, which is very time-consuming. And in that mode you don't have the luxury of thinking about higher-level things, like making yourself more productive.

**[27:03]** The analogy: as a developer writing code yourself, imagine you'd never taken the time to learn your tools. You'd never heard of VS Code or Vim, only Notepad, and you'd never heard of Git. You haven't spent the time sharpening your knives. With a dull knife, everything takes a long time. And if deadlines are looming, you're stuck in a rut: no sharp knives, no good tools, but under pressure to ship, so all you can do is focus on that. But if you can find the time to think about your setup... back to cooking: if cutting garlic is super slow, there are garlic presses. You put it in, squeeze, and it's super fast. Tools were invented for a reason. If you run a Michelin kitchen and your cooks have no tools, everything is extremely inefficient, and every cook makes something up of their own. So to me, tools and determinism take that part away.

**[28:42]** And like you said about constraints, a slight tangent: we both have a background in TypeScript. You've obviously done a lot with TypeScript and Total TypeScript, and you're a leader in that space. I adopted TypeScript pretty early and gave a talk or two at TSConf many years ago. One was about type systems and constraining types. One of my favorite things about TypeScript is type narrowing: you go from a very broad type that could be anything, and through type guards and runtime checks you narrow the space and say, "This isn't just a string, it's a very special kind of string, a constant," and you determine that through the type system.

**[29:45]** There are a lot of parallels with constraints in your codebase. You're constraining the space; if you think about category theory, you're constraining the number of possible types that can exist, down to just one. For us, that's the framework called Dune. It's not open source. The way I describe it, it's kind of like an internal Next.js for our Electron apps, but it comes with a lot of really restrictive lint rules, and the codebase is designed so there's really only one way to do something. We use a lot of conventional patterns: every feature has its own directory, and something discovers features through a registry by crawling the codebase. That convention plus the lint rules make an environment where it's actually very hard to write bad code.

**[31:01]** That frees up your own mental capacity, and the agent doesn't have to think about it anymore: if I want to add a feature, it goes in a new feature directory, all its code goes there, and I'm not going to append to a god file. That was actually the inspiration for feature directories: the first couple of versions of Grok Bot were made of about eight god files, each at least 10,000 lines long, and I had to break them into smaller pieces.

**[31:43]** That's another important part: observing how agents fail. Every time you see a mistake or something that could be done better, step back and ask: how do I turn this into a lint rule? How do I make the codebase make this impossible? It comes back to my background with TypeScript and type systems: how do I constrain the space so I know precisely what I'm working with.

**[32:18] Matt:** Totally. And it's funny you mention TypeScript and god files in the same sentence, because TypeScript famously has a 25,000-line type checker file. Although they've probably rewritten that in Go by now.

**[32:34]** Okay. So the environment is important. You should watch your agent like a hawk, and turn any mistakes it makes into things in the environment. The benefit is that you're not overloading your agent with rules it has to remember. It's in the environment, so the agent stumbles into the rules and bounces off them at exactly the right moment.

## Where 2,500 PRs come from: inner loop and outer loop

**[32:59] Matt:** We still haven't talked about the 2,500 PRs. Where do they come from? You've climbed your trust ladder, worked on your environment, and now you want to scale up. What are the mechanics? You're not initiating 2,500 chats a month; that can't be right. Are there automated triggers that start work in your repo? How does the software factory trigger work by itself?

**[33:32] Lauren:** I'll definitely say the prerequisite for a very high volume of pull requests is the environment, the stuff we just talked about. I wouldn't have been able to do this if I hadn't spent the time thinking about the kitchen, the knives and the tools for my agents. I think of it as: I've spent the time building one kitchen and one restaurant, and now I don't have to be there anymore.

**[34:14] Matt:** You open a chain of restaurants.

**[34:16] Lauren:** Exactly. You're Gordon Ramsay: you've taught your executive chef all the tricks of coming up with a great menu, the kitchen is set up really well, and now you can open your second and third restaurant. I see each project I work on, each big chat, as a restaurant. I have multiple operating at the same time, and I'm helicoptering between them, some more than others depending on how in the loop I am.

**[34:55]** But there are external triggers and context those projects don't have, and for a long time I was the proxy for that. The best example: a project is working on a feature or fixing a bug, and you're getting bug reports, but they go to Slack, Linear or X. Those external systems aren't connected to your inner loop. I like to talk about the **outer loop** and the **inner loop**.

**[35:32]** I don't know if I'm using the definition correctly, but to me the inner loop is my agent engineers working on the code, building toward an intent, or a snapshot of my intent. The thing is, that snapshot can go stale. New information comes to light, and I have to be the proxy and transfer that context to my agent. If you don't have triggers pulling information back into the inner loop, you have to play that role: you're off in Slack or X gathering context about bug reports, feature requests, someone saying our back-end infrastructure has some limitation, and you have to ferry all of that to your agent.

**[36:27]** That's where tools like Grok Bot are really good, because they help you automate the outer loop. When you connect the two loops, it's very powerful, because your agents can now get context for themselves. A simple example: you have the Slack MCP, or your own harness with a subscription to a Slack channel. Now you can tell your agents: subscribe to this channel; every time there's a bug report, go triage it. Reproduce the issue using the verification skills we've already built, and all the other skills we've set up so I have a lot of trust that these agents can understand the bug and verify it still exists on main, and isn't about the user's setup or data, or a dependency they didn't install.

**[37:45]** Creating those two loops and connecting them is a very important part of the job these days, especially if you're thinking about scaling yourself. A big theme is always asking: where am I the bottleneck in this process? Why do my agents need me to answer this question? Then I think about how to get the agent to answer its own question, not by hallucinating or guessing, but with real data. A lot of people talk about a "company brain" or a "context graph." I feel those terms are unnecessarily complex and abstract. To me it's just: take information my agent needs that I'd otherwise have to pass along myself, and teach it how to get it. That removes me from the equation.

**[38:47]** So how I arrive at 2,000 or however many PRs is that I have all these loops set up, and that lets me open chain restaurants. I can really parallelize myself. I'm not sitting there creating 2,500 chats. Cursor has a new feature called **projects**, which are coordinator agents. Coordinator agents are really good at delegating and not doing work of their own: they manage and supervise almost a list of tasks and spawn sub-agents to do them. So I'm constantly feeding context, or teaching the agents how to get their own context, and they go off and do the work.

**[39:35]** The last thing I'll say: the big unlock for getting to 2,000 PRs was starting from the question and working backwards: how do I get to the point where my agent can merge its own code? Because the obvious thing people ask when I tell them I shipped 2,000 or 2,500 pull requests last month is, "How did you review all that? Your team must hate you."

**[40:05] Matt:** Do you mind if we go there in a second? It's a good question.

**[40:09] Lauren:** Yeah, yeah.

**[40:10] Matt:** I want to deepen this analogy a bit. Before, if you're manually initiating all those chats, it's like you're bringing the orders to your chefs by hand. Whereas if an agent is doing the expo, the kitchen can sort of run itself. What does that concretely look like? You've got these Grok Bots subscribing to channels and pulling in Slack messages, and it sounds like a couple of coordinator agents, chief-of-staff agents, monitoring that. When you look at your computer to manage your agents, what does it look like?

**[40:49] Lauren:** This is somewhat confusing, but we're working on simplifying and unifying it. There's Grok Bot (you can use other tools too, of course), and I largely think of these tools as your outer loop. They have connectors. A lot of people call them personal agents. They connect to your email, your calendar, Slack, all these different services, and they're a great source for pulling context into your work.

**[41:29]** Same as with humans: when I worked at Netflix, one of the biggest things managers talked about was "context, not control," which funnily enough carries over so well to the agent world. You can drive to an outcome through control, by micromanaging, but what you want is to provide context instead: teach the agent, or your engineers, how to be self-sufficient, so you don't have to micromanage them.

**[42:09]** So, concretely: I have some Grok Bots that look at my Slack channels, my X, my email, Linear. They have routines that subscribe, so they're constantly watching. I'll tell them things like, "Watch for bug reports about the Grok Bot desktop app, and whenever you find one, send it to my Cursor project." One of the really cool things about Grok Bot is that it connects to Cursor. A Cursor project is really a coordinator agent in the cloud with its own computer, and all it does is manage agents. It's your executive chef, your chief of staff. It doesn't do the work itself; it delegates, orchestrates and manages the work of sub-agents that report to it, drives the work forward, and passes context to them.

**[43:27] Matt:** So if you get a sudden burst of issues, say 30 at once, the coordinator agent can figure it out and delegate.

**[43:34] Lauren:** Exactly. It gets the 30 or so payloads and spawns sub-agents. A coordinator agent can actually use a bunch of different topologies of agents and figure out the best way to distribute the tasks to your team. I use Cursor projects a lot, and Grok Bot a lot: **Cursor projects are my inner loop and Grok Bot is my outer loop.** Grok Bot takes all the external context and gives it to the projects, because it can send messages to them directly. You don't even have to open Cursor. You can just tell Grok Bot: create a project for this series of tasks; they're all related.

**[44:20]** For example, you've had a big burst of issues all about performance: your app is slow. They're connected, and maybe some even share a fix. You could spawn one agent per task, but then you lose the thread between them, and you may duplicate work. You may not think about the higher-level problem. When you solve bugs, it helps to have multiple slightly different reports, because they help you zoom out: "When I looked at this one report I thought the bug was here, but seeing all the others, it's actually up here."

**[45:07] Matt:** Got you. So that's why you have so many agents in that loop. If a bug report comes in and you spawn a single agent for it, that agent will duplicate work with other agents when multiple reports come in about the same thing. Fascinating. So this endless series of triggers from real users filing real reports adds more orders into the factory. Other than bug reports, are there other sources you use to push these PRs?

## Gardening, and a buffer instead of a fire hose

**[45:51] Lauren:** Funnily enough, some of it comes from reading the code. To clarify, the 2,500 PRs obviously aren't 2,500 features. A lot of the work is spent on **gardening**, another term I really love. This matters more when you have a big team of human engineers, and it goes back to the environment: a really good environment doesn't just help you and your agents, but everybody on your team. Think of a new hire with little context on your engineering practices. With a really good environment, they can be productive from day one. They don't have to open a bunch of low-quality PRs; they can just start turning out really good code. ...I sort of lost my train of thought.

**[46:58] Matt:** I've got a follow-up: what are the mechanics of triggering? When do you trigger an agent to go look at the code? Some people might say do it every hour, on a cron job...

**[47:16] Lauren:** Oh, yeah. I saw some of your recent tweets about setting up routines, which are great. I have routines like that too. A simple example: React has a lot of footguns, as I'm sure you know. So I have an agent constantly looking for banned patterns. The interesting thing is that I don't tell it to fix the issue first. I tell it to append it to a document. Every couple of days I look at it and see, "Actually, these are all the same thing."

**[48:02]** You almost want a buffer, a queue. Sometimes that's more effective than spawning lots of sub-agents to fix every single thing. In pure execution mode, executing on orders coming in very fast, you sometimes miss the big picture. A buffer forces you to think about it, because you have artifacts you can look at and use your own human judgment on (or use an agent for that, too). You give the agent and yourself a way to identify patterns you might miss if you only solve one bug at a time. That's also the benefit of a chief-of-staff agent: it can see the forest, in addition to doing the execution.

**[49:04] Matt:** Fascinating. My brain is exploding a bit with the chief of staff in the software factory. I might have to change some of the course I'm filming next week.

## Review: sampling, not tasting every dish

**[49:15] Matt:** Let's talk about review, because this is the reply you always get: did you taste all 2,500 of those dishes as they swept past you? And I assume the answer is a version of no.

**[49:34] Lauren:** You don't want to be in a position where you never taste your food again. But at scale, you can't taste every dish that comes out of your kitchen, especially with multiple restaurants. It becomes about **sampling** and thinking about the processes. Maybe this is where the factory analogy is more apt: as a quality supervisor in a factory, you can't look at every item, so you sample. Every day you go in, look at the quality of the pull requests and the code the agents are writing, and scrutinize it very rigorously. You think about all the inefficiencies and bad patterns, and then about how to course-correct the *environment*, not that single agent.

**[50:31]** If it was a one-off, maybe there's nothing to fix. But if multiple agents have the same issue, taking the same shortcut, propagating the same workaround everywhere, that's a sign to amend your kitchen or factory: your skills, constraints, lints, type systems, adjusted so the problem doesn't happen again. Do that enough times and the environment is so constrained and guides you so well that you can just step away. That's the dream.

**[51:19]** And I'll definitely say it's very hard to get to this point. I don't want to sell this as something you can do easily by using pstack. It takes a lot of time and effort to think about your code, see where your agents fail, and thoughtfully, intentionally set up guardrails and constraints so they do the right thing by default.

## Is it a dark factory?

**[51:47] Matt:** And to go back to the software factory analogy, this isn't a dark factory, right? The lights are on.

**[51:55] Lauren:** It kind of is, actually.

**[51:56] Matt:** Is it?

**[51:57] Lauren:** It's dark in the sense that my agents merge their own pull requests. I go to sleep, and my agents work 24/7. I have the equivalent of more than ten chiefs of staff, each on a different area. One is working on the performance of the Grok Bot desktop app. One is fixing bugs users report. One is exploring rewriting it in a different language just for fun, reimagining it as a native app. It's just a toy.

**[52:38]** When you spend the time setting up your environment, you get to a point where you review the pull request *after* it has landed. Full autopilot is something you can do in pstack, and it triggers a very intense, rigorous verification loop. It spawns a bunch of verifier agents for every pull request, and they fuzz: actually run the application, click around and use it like a real human, look for regressions and bugs in your implementation. Then it fixes what it finds itself, does it again, and eventually gets the PR to a state where it can land.

**[53:26]** It's quite token-intensive. You can tune it: instead of ten verifier agents you might use one, or just tell the agent to verify its own work. But verification plus the environment is the combination that gives me the confidence to step away and say, "Agents, go merge your thing. I'll review it in the morning by looking at my commit history."

**[53:59] Matt:** And if you see problems, you go and course-correct.

**[54:02] Lauren:** Right. I revert or modify, add new lint rules, whatever. It takes time to get there, but once you do, it feels so magical. I tell people I'm sleeping so much better now. The very first day I turned on the dark factory was very scary: "What if I cause a SEV? What if I break something overnight?" It took a lot of bravery, but somehow I did it, and now my agents merge their own code while I sleep. It's dark in that sense.

**[54:44] Matt:** It's dark sometimes, right?

**[54:48] Lauren:** That's true.

**[54:49] Matt:** Because I think of a dark factory almost like Karpathy's original definition of vibe coding: the code almost doesn't exist; you forget that code is a thing. Your approach is totally different. The code and the environment are essential, and if they're bad, you get bad outputs. Garbage in, garbage out. So it's a different thing. Maybe there's a dimmer switch: some parts dark, some parts light. Maybe that's why the kitchen is a better analogy.

**[55:27] Lauren:** The restaurant, because even as a restaurateur you still go to your restaurants every now and then to take a peek and taste the food.

**[55:41] Matt:** The idea of sampling instead of blocking is really important, I think.

## One-way doors and verifiable domains

**[55:44] Matt:** You're obviously in a pretty security-conscious environment. Maybe there are folks working on medical applications, law or finance. Some PRs are two-way doors: you can merge and then revert, it's cheap to walk back. But some PRs are one-way doors: they cause data loss or do something that can't easily be walked back. How do you deal with situations where most of your PRs are one-way doors? Is this something you just wouldn't recommend?

**[56:28] Lauren:** Really good question. It all comes back to the quality of the verification you can get out of your agent. In domains where the work is verifiable, this is easier, and one-way doors become two-way doors in a sense. But if you're working on something very hard to verify programmatically, it's very hard to get to this point. So verifiability of the domain is an important requirement. Software engineering happens to be quite verifiable in a lot of cases, maybe not totally. Some aspects of mathematics are another example, if you write a proof.

**[57:35]** It's a great question I don't really have the answer to, and the industry and we as engineers will have to figure it out. My hope and prediction is that we'll see more and more interesting new agent-oriented programming languages. One of the most fascinating I've seen so far is called **Bend**, which kind of marries programming with proofs. For those not familiar, proofs let you formally verify that some code is mathematically correct, especially if you've written it in a very functional way. For the longest time you had to do that in a separate language like Lean or TLA+, where you'd construct the proof and use a solver to determine that you've covered all the cases and don't have, say, a race condition.

**[58:58]** So, to sum up: if you can figure out how your agents can truly verify the work in a way that gives you confidence, you can have the PRs merge. If it compiles, and the proofs show it's correct, why wouldn't you merge it? But of course, not all domains are verifiable. It's a tough one.

## pstack, Matt's skills, and your own skills

**[59:31] Matt:** I think we've got to think about wrapping up; we're nearly at the hour. Have you got something after this? I've got something before I give my son dinner.

**[59:40] Lauren:** I can go a bit longer.

**[59:42] Matt:** Okay, let's go five minutes longer. One more question: how do you see pstack, and skills in general? We talked about this before we went on air: people think of it as "my skills versus your skills." How do you combine frameworks? How do you use pstack with my stuff, and what should you take from each? I see skills as just derived from process; they're processes turned into words. I'd love to know how you recommend people take pstack and my stuff and turn them into their own processes.

**[60:35] Lauren:** I think you shared a tip today that's very relevant: go look at your previous transcripts and mine them. Look through your own prompts to the agents where you correct them or constantly have to intervene, take the higher-level learning, and turn it into a reusable skill, so agents stop repeating the mistake.

**[61:04]** I think pstack and your skills are very complementary. I totally agree a skill is really just process. At the end of the day, a skill is just English, just Markdown. You can weave and combine them in a way that makes sense to you. But I do think everyone should have their own set of knives. I keep going back to the cooking analogy because it's so apt: every chef who goes to a different restaurant brings their knives with them. The tools go with them. So trust, to me, is really about trust in your own tools. When you spend the time sharpening them and understanding them really well, you can do great things.

**[61:54]** Everybody's skills and toolset will look different. Someone might find a lot of success combining your grill-me, grill-with-docs or wayfinder skills with some of the execution skills in pstack. Some people will use more of yours, some more of mine. At the end of the day it comes back to how much you trust me and Matt. If you trust us both, use our skills, of course. But I also encourage you to look at your own transcripts. Tell the agent to look through the patterns you've used and the times you've had to intervene, and suggest turning them into lint rules or new skills.

**[62:41]** I often say past chats are a treasure trove of context, because they're the process materialized. It's the real process, not an abstract idea in your head. You can see how it happened in practice and extract so much from it. So much so that I have a skill in pstack called **recall** that does exactly that. I was working on virtualization for the Cursor app and there were a lot of bugs. Every time I started a new chat, I thought, "There's so much good context in the last one; how do I bring it over?" That's where looking at past transcripts came from, and recall collapsed and compressed that workflow into a skill, so I didn't have to write a long essay every time: "Go look at all these chats..."

**[63:45]** I largely think of skills, especially as agents get more capable, as encoding workflows. Skills from last year were more about implementation details, like the exact script commands to use. With the latest models you can delete those parts and focus on the workflow, so a skill becomes more like a series of steps in your process. Over time I think skills will get smaller and more compact. And they're very compatible. If you want, read our skills and combine them into your own: combine wayfinder with Poteto mode and make your own custom mode. The thing I love about skills is that they're so malleable. You can do anything you want. It's just language.

**[64:44] Matt:** Absolutely. There's nothing magical in them. They're just words. If there is any magic, it's the words chosen, the phrases used, and the thinking that went into turning abstract process into language. Once that thinking is done, it's just there, on the surface, and you can nick it. Lauren, thank you so much. This has been glorious.

**[65:11] Lauren:** This has been super fun. I really enjoyed talking to you. Hope we can do it again.

**[65:16] Matt:** I'd love to do it again. Absolutely.

**[65:20] Lauren:** Monday? Let's do it.

**[65:22] Matt:** Yeah, let's do it. Part two. Well, thank you so much. I'm going to close the stream here; Lauren and I will chat a little and stay on. Thank you all so much for watching.

---

## Notes on the cleanup

- **Speakers.** The captions only mark where the speaker changes, not who it is. I assigned Matt and Lauren from the content. Short interjections ("Yeah", "Right") were dropped or folded in.
- **Names and products.** "potato" → Poteto; "PAC" / "P stack" → pstack; "Grockbot" / "Graph Bot" / "Grabbot" / "Grogbot" → Grok Bot; "Laura" → Lauren; "Andre Carpathy" → Andrej Karpathy; "Playright" → Playwright; "Nex.js" → Next.js; "Typescript conf" → TSConf; "potato mode" → Poteto mode.
- "like 2 land" → "TUI land" (confirmed by Krishna).
- **Inferred, not checked:** "potato noodle n o d l e" → the repo poteto/noodle; "unsop skill" → unslop skill; "grill me with docs, or wayfinder" → grill-me, grill-with-docs or wayfinder (Matt's skills); "what if I call the SE" → "what if I cause a SEV"; "bend d bend" → Bend (a language from HigherOrderCO).
- "25,000line type file" (32:25) is Matt's reference to TypeScript's very large type checker file; I wrote "type checker file".
- Matt says her talk was about "2,500 PRs last month"; the talk itself (the first transcript) says 3,000. Left as spoken.
