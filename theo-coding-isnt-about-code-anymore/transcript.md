# Coding Isn't About Code Anymore — Theo (t3.gg)

Video: https://www.youtube.com/watch?v=GtJKFhztgdM

Transcript from YouTube's auto-captions, lightly cleaned: obvious mis-hearings fixed, filler words and stutters removed. Screenshots are frames grabbed from the video, placed next to what he says while they're on screen. Notes on cleanup are at the end.

---

## Intro: we're gardeners now

**[00:00]** I've been spending a lot more time talking to engineers outside of my little bubble in San Francisco recently. It's a combination of the events I've been going to, the courses I've been helping with, and all sorts of other things. I've been having a lot more of these conversations about what it means to code with AI, and what even is an engineer today. I've been thinking about this a lot and wanting to do a video on it for a while.

**[00:21]** But I'll be real with you guys. I know what my comment section looks like, and I know how much a lot of you will hate this video. So honestly, I'm not doing it for those people. I'm probably going to ignore the comments on this one entirely, because I fear what they're going to look like. I'm not making this video for the people who will leave the nasty comments that "Theo's not a real engineer, he's just a JavaScript dev who thinks AI is so smart; it probably is smarter than him." We can ignore those people.

**[00:47]** This video is for developers who are actually trying to ship, take advantage of these technologies, and figure out what their role is over time. Because if you haven't changed how you code over the last year as a result of these tools, you might not actually have a job in the next year or two. We are at that point now. I've danced around it for years, and I was wrong. Everything has changed, and most importantly, the way we work and what our roles are has changed, on a really deep, fundamental level.

![Everything has changed.](slides/00-01-00-everything-has-changed.jpg)
*01:00 · Everything has changed.*

**[01:15]** The simplest way I can put this is that we're not really engineers anymore. So if we're not engineers, what are we? Are we tech leads? Product managers? Designers? Visionaries? I'm going to make the argument that our role is gardeners. The best thing we can do now is maintain a healthy garden. This is going to take a lot of explanation, and I'm going to do my best. But if I'm wrong about this whole "engineers are becoming gardeners" thing, then I guess I'm just an influencer, and I'm not a very good influencer if I don't take a quick break for today's sponsor.

![We're not engineers anymore. Gardeners.](slides/00-01-45-gardeners.jpg)
*01:45 · We're not engineers anymore. Gardeners.*

## Sponsor: CodeRabbit

**[01:49]** I don't know if you've noticed, but it seems like a lot of stuff is being hacked recently. That's because as good as AI is at writing code, it's also pretty good at writing exploits. There's a problem, though: the models we use every day don't have the capability to really scan and tell us what could be insecure about our code, but they're more than happy to write insecure code. That's why we need to be actively monitoring every change that goes in, understanding the blast radius of the changes we make, and ideally be able to deep scan our work to find things that were missed in the past.

**[02:20]** Good news: today's sponsor is CodeRabbit, and their new CodeRabbit Secure product is here for just this. They can do deep scans to find things you might have missed in the past, and they can scan every PR as it comes in, making sure it is as secure as possible. Back in my day, an exploit being discovered often wouldn't be exploited for two or more years. Now, as soon as the patch is live on the repo, we see people exploiting it immediately. The best thing you can do is make your code secure before it even goes out. When you start shipping faster, it's much easier to let things slip through the cracks. Understanding the reachability, exploitability and blast radius of every change has never been more important. You can get started now with 14 days free at soydev.link/coderabbit.

## What I love about engineering

**[03:06]** This is one of those videos that's going to have a lot of layers and get a little chaotic, so sorry in advance to you and to my poor editor. I already see people in chat who are concerned this is going to be a sad video, and I really don't want it to be. I'm going to start backwards a bit, because I want people to stop being scared of this part and instead be excited about it.

**[03:36]** So let's fixate first on the idea of engineers. I don't know about y'all, but the thing I love about engineering is the feeling of finding the right pieces, assembling them the right way, and creating something meaningful and impactful. I love the LEGO building-block aspect of things, and most importantly, I love how you can change the size of the blocks, so to speak.

**[04:03]** With LEGO you always have the same low-level building blocks. In engineering you have different levels of primitives. The building blocks could be the actual silicon in the chip, or you can abstract higher and write assembly, or higher still to a language like C, or use runtimes, packages and other tools. You can build your code so that the lines, the functions or the modules are composable. The flexibility in where you break things apart, and how dynamically we can assemble them, is just so fun. That's why I love writing software. That's why I love building.

**[04:51]** And what I've been scared of is losing that. A lot of people seem to fear that the feeling of tinkering, finding the right pieces and putting them together the right way, is going to be gone when you start using AI. And it is. A lot of what we loved about software dev just isn't there anymore when you go down this rabbit hole. And that sucks.

**[05:14]** But the good news I hope you get out of this video is that when you come out the other end, the types of problems you'll be solving, the tools you'll be assembling, the building blocks you'll be building with, are so much more fun than anything I've had building software before. I've been going to bed at 6 a.m. once or twice a week recently because I get so sucked into what I'm building. It's so fun and rewarding. And I'm not doing this out of fear or FOMO or worry that I'll be left behind. I'm doing it because I love it right now.

**[05:48]** So if you're coming in here fearing what's happening, I hope you can open your mind a bit and tone down that fear slightly, because I felt it too. I'm lucky that my career is not just software dev, so I got through it faster: it didn't feel like my world was crumbling, just one of my hobbies. And then I found a deeper love for it on the other side. Let me explain how I got here.

## Twitch: product and platform

**[06:12]** I don't know how to make this video any way other than really personal, so I'm just going to do that. The best place to start is my time at Twitch. I was at Twitch from 2017 to 2021. I hopped around teams a decent bit, but I want to focus on roughly 2019 to 2021.

**[06:41]** From 2017 to 2018 I did pretty well. From 2018 to 2019 I almost got fired, because I just didn't like what I was working on after the team I'd joined Twitch for folded and the exec who pulled me into Twitch retired. I was just not happy. The main reason I survived that window was that my new manager, who I got thrown under in a team shake-up, had taken a liking to me and knew I was a decent-ish engineer: not great, but motivated.

**[07:14]** He was a front-end guy. I was a deep-systems back-end guy, mostly doing video infrastructure in Elixir, and I'd had to move to a different video team, the VOD team, working in Go, and I was miserable. He saw how miserable I was, pulled me aside and told me to go try this new React + TypeScript thing we were starting to use more internally. I didn't like it much at first. But then hooks happened, when React added more functional programming patterns, and I got, for lack of a non-pun way to say it, hooked. I was already a huge functional programming nerd from Elixir, and the mental model for hooks clicked so much better for me.

**[07:56]** I went from feeling like I didn't belong to "oh, I understand where everything is in my head. I know how all these parts come together. I understand the system. I can change anything in it and know what will happen." That was the first time I had that feeling about something that mattered: I understood the outside and the inside of it, and could reason about how things would behave when changes were made.

**[08:22]** I didn't get that same intuition on the VOD team, especially since I was joining a team that already had a gigantic codebase in a language I wasn't familiar with, built in a way I wasn't used to. So when React hooks happened, at the same time Twitch was moving away from the old, decrepit Ember + Rails codebase for the site toward Go + GraphQL + React + TypeScript, that was a huge shift for me. I got to be there when things started being made, and I got to advocate for this new way of building, seeing a bit earlier than others why it was valuable. Most people on this huge rewrite had been writing React for five years and web code for ten. I'd moved to web code a few weeks prior, with a bunch of weird niche functional programming experience. And I was so genuinely excited that they pulled me under their wing for the team running the core web product.

**[09:26]** A bit of background on how teams were structured at Twitch. Most teams are feature teams. Right now I'm live and have a bunch of people in chat: the chat team owns all chat-related things. There's a team for the creator dashboard, the view where I see everything going on in my stream. And one of my personal favorites is the mod tools team, which built a lot of the moderation platform that lets mods keep chat safe, like the mod view I built and have talked about in other videos. Funny enough, those are the three teams I was on for core product at Twitch.

**[10:08]** Each of those teams owns one specific surface area entirely. Mod tools owns the back-end infra, the database, the client, the web code, everything people interface with. Chat owns the back end, the protocols, how messages go to and from chat, the emote stuff, and so on. Creator dashboard is similar. That's one of the two main types of teams at Twitch, and there's a very hard separation between them. I'll call this side **product** and the other side **platform**.

**[10:51]** Because while mod tools, chat and creator dashboard owned their portions of the website, back end and database, we still needed teams to make sure the APIs didn't fall over and could scale the way Twitch did. It's not each product team's responsibility to make sure everything scales and plugs in perfectly with everything else. It would be hell if every team had to build its own scalable infra. So we also had teams like **browser clients**, which managed the repo for the website, the Electron app when that was still maintained, and the smaller mobile site we were pushing in other countries. There was the **GraphQL edge** team (we called the GraphQL API "the edge" because it was the front-facing thing user APIs hit, which then federated out to services owned by different teams). And there were database platform teams, a video infrastructure platform team, and so on.

![My time at Twitch: product teams vs platform teams](slides/00-11-50-product-vs-platform.jpg)
*11:50 · My time at Twitch: product teams vs platform teams*

**[11:57]** That meant a relationship had to be built between the product teams and the platforms they built on. This ended up being one of my favorite parts of working at a company like Twitch. I spent most of my time on product and was never formally on a platform team, but if you asked the platform teams, some might say otherwise, because I spent so much time hanging out with them. With browser clients, the people who ran the repo for the Twitch site, I was the only non-platform person in their weekly planning meetings, because I just cared a lot about the platform.

## Fix the cause, not the symptom

**[12:38]** This all started with a conversation early on. I was reading the docs for the new Twitch rewrite in React, trying my best to apply them to my code, and I made a PR that was not very good. A guy named Derek jumped on it, came over to my desk and asked me why I wrote it that way. I showed him the pages in the docs that led me there and the examples in the codebase I was referencing. He thanked me, said it was super helpful, ran back to his desk, and within 30 minutes had two PRs up: one removing the junk in the docs that misled me, and one rewriting all the code in the codebase that had confused me.

**[13:18]** That's when I realized how important that work was. If you aren't setting up your team for success, you're constantly lowering the bar. Every time something gets as far as a pull request that isn't good, that's an opportunity to improve things so the next person doesn't make the same mistake. If you don't take those opportunities as soon as you see them, the quality of everything around you erodes really fast. That was the first time I'd really seen it in action. I like this framing from Twitch chat (thank you, Thallus): "Do not fix the symptom, fix the cause." Exactly.

**[14:04]** I ended up really loving this. When I was on the internal safety tooling team (before mod tools), we ran our own clone of the Twitch infrastructure so it was easy to hop between internal and external tools. But our repo had about 300 users instead of millions, so I could experiment with ideas we weren't sure were ready for the main Twitch repo and bring them to browser clients: "Yo, we dogfooded these four ideas. These two kind of worked. This one seems worth it. We should figure out how to do it on the main site." They loved that so much that, to this day, a lot of my friends from Twitch are from the browser clients team. They offered multiple times to let me switch teams, but I just liked building product too much.

**[14:57]** I love building things people actually use, that make their lives better in some small way. I don't like the platform side unless it's making a product better, and I don't like the product side unless the platform is good and keeps improving. It's the relationship between making a product that solves real problems and building platforms that let those products grow that made this so fun for me.

**[15:27]** So, huge shout-out to the browser clients team at Twitch for flipping how I think about engineering. It was one of the moments that formed the way I work now. And I've been thinking back on it a lot recently, because I've been trying to figure out why I was able to move to working with agents so quickly.

**[15:46]** I already see the comment: "The reason Theo could move so fast is that he was writing shitty JavaScript slop, so he doesn't care about code quality." I hope what I'm describing shows exactly the opposite: that code quality is as much a communication and organization problem as it is about the code you're writing and the quality of the engineers. Ideally, an okay engineer and a phenomenal engineer can both write code good enough to merge without degrading the quality of your codebase.

**[16:22]** Before the next section, I want to call out a few things I didn't say. I didn't talk about becoming a manager. I didn't talk about super intense code review processes. I didn't talk about building a bunch of guardrails and unit tests to prevent things from going certain ways. I didn't talk about code coverage. All I've talked about is the relationship between setting up a platform that good product can grow out of, and setting up product to give feedback to the platform, so they grow together.

## Going solo: Ping and the T3 Stack

**[16:52]** So what happened next? I quit my job at Twitch. That was a big forcing function for how I worked. It changed not just what I cared about, but why. At Twitch I cared about the platform because it set up my coworkers and other teams to build better product. Everything I did there was about making it easier for all of us to ship good stuff, not necessarily faster, although that was a nice consequence. I was regularly pulled in to get timelines back on track when roadmaps blew up, but I really just wanted to build the platform so the right thing was easy and there were no examples of how to do the wrong thing.

**[17:49]** But then I went from a company with 1,500 employees to a company with one: me. My priorities had to shift. When I started Ping, I no longer had a browser clients team making sure our Webpack bundle worked properly, a video infrastructure platform team, or a GraphQL edge team. My first instinct was to replicate what those teams did. I was spinning up GraphQL back ends powered by Elixir and crazy complex client bundles where I manually managed how they were split. I made a product that kind of worked, but I ended up doing the jobs of all these people who were no longer my coworkers.

**[18:44]** I realized I had to change how I thought about this. I still wanted to set up my codebase so the right thing was easy and the wrong thing was hard, but I had to make everything faster, easier, and less work to maintain. And then a thing happened that people who've been here a while have heard of: the **T3 Stack**. It happened because I needed the confidence of the platforms I was used to, without the friction it took to build them.

**[19:16]** To be clear, I didn't really create the tools, and my innovation wasn't particularly innovative. I took tools people were using well and assembled them into one: Next.js with TypeScript on the client and Next.js as the server, React on the client, and Tailwind, because I'd finally started to like Tailwind. The more important pieces were how the front end and back end worked together. The back end used Prisma for the database, for full-stack type safety from the database to the back end. And I used a new tool I'd fallen in love with, tRPC, which made it easy to define functions on the back end in TypeScript and call them from the front end without defining a bunch of contracts. You still got a contract, but the contract was TypeScript, not another language like GraphQL or a standard like OpenAPI.

![I quit my job at Twitch → Ping.gg → T3 Stack](slides/00-19-20-ping-t3-stack.jpg)
*19:20 · I quit my job at Twitch → Ping.gg → T3 Stack*

**[20:06]** That's what blew me up on YouTube initially. I made this before I even did YouTube videos; my first video was me streaming, trying to explain it to people I'd met on Twitter when I was a nobody. And yes, chat, you remember correctly: I learned tRPC because Tanner Linsley gave it to me as homework. He saw that Fred Schott (creator of Astro) and Ryan Carniato (creator of SolidJS) were following me on Twitter, so when I asked to join one of his Twitter Spaces, he let me up. We talked about some weird proposals I had for making contracts between back end and front end easier, he brought up tRPC, and I explored it and fell in love immediately. Alex, the main creator and maintainer of tRPC, is still a good friend. That's also the community we got Julius from, who's now the T3 Code guy.

**[20:52]** So much happened because of this T3 Stack moment, and that moment happened because I loved how good it felt to have a platform you understood and could build on confidently. Most of the T3 Stack came out of my product. I was building the best stack I could within Ping to make the product as easy to maintain as possible, while also doing my YouTube channel and all the fundraising for what became T3 Tools (now T3 Code and T3 Chat): getting into Y Combinator, the business side, sales, marketing, everything. I couldn't spend 10 to 15 hours a day coding like I wanted. So I put a lot of effort into making sure that when I did have time to code, it was clear where it should go. I was probably split 50/50 between platform code, making Ping easier to work on, and actual product code.

**[21:48]** That sounds insane: half the pull requests I filed as a solo dev didn't affect users at all. But those PRs made the other half way easier to land. That's the pendulum swing I've been doing my whole career since: knowing when to tap out of product because something is harder than it should be, go back to the platform, make it easier to build on, and once it's in a good state, go back and build the feature. Learning when and how to switch sides, and not treating them as different roles or teams you can only do one of, leveled me up more than almost anything in my career.

## The JSON blob story

**[22:38]** That's why I made all the friends I did at Twitch: I was the platform teams' favorite product guy, and the product people loved me because I was their connection to the platform. I can't tell you how many times I got blocked in a product meeting because other engineers or a team lead were convinced there was no way the GraphQL edge team would let us do the thing that was obviously right.

**[23:02]** So I'd hop on a quick call with the guy running that team, Tony: "Hey, I'm probably not the right person for this because I'm not the back-end engineer on my team, but..." We needed a weird recursive data structure for the layout of the dashboard (everything there is modular and can be nested), and the best way to encode it was just a JSON blob. My team insisted the GraphQL team would never let us put a JSON blob in the GraphQL API, and that we had to build a super complex node system to fetch everything as a flat array and reconstruct it into the dynamic layout. I knew this was wrong and stupid, but I couldn't convince my team.

**[23:46]** So I went to Tony and explained the problem, without telling him the options. He interrupted me: "Why don't you just store the JSON blob?" I asked if there was any reason not to. He thought for a second and said no, that seems right. I asked how I could convince my team. He said, "I don't know. None of them ever hit me up." Then he spent the rest of the call venting about how frustrating it is to be on a platform team in GraphQL land, feeling like nobody on the product side cares about what he does, stuck saying no to shitty PRs all day. He was so thankful someone from the front-end product side called him. We ended up chatting all the time, and Tony is still a very good friend; I believe he runs a lot of platform at Netflix now. Love Tony to death.

**[24:36]** These conversations shaped who I am. The realization was that so many pieces of friction you hit as a dev are one conversation and one small change in the platform away from not needing to exist. And all of it is such a waste of time: I put more time into those conversations trying to get a JSON blob stored than into building the dashboard itself. It was insane.

**[25:07]** One thing I was really thankful for when I left was that I could do the thing on both sides and constantly refine both ends. On teams like creator dashboard, every conversation was about which option cost us the least internal political capital. Is it better to invent our own node graph system to represent some pretty basic data, or to have a conversation with a team that might say no, lose the time, and end up doing it the hard way anyway? Some of that was internal politics, but a lot was the platform itself and one side's lack of understanding of the other. That's why I got so deep into blurring the lines between them, and I think that's the biggest reason I'm having so much fun now.

## My last hand-coded overhaul: T3 Chat → Convex

**[25:51]** Let's fast-forward. Instead of the start of something, I want to talk about the end of something: my last big hand-coded overhaul. Probably the last time in my life I sat down and rebuilt something by hand. The few times I tried to have agents help, they just couldn't do it, so I gave up and did it all myself. Someone in chat already guessed it: **T3 Chat moving to Convex**.

**[26:24]** I was super skeptical of Convex at first; it seemed like a closed-source alternative to the T3 Stack that I didn't love. Since then, Convex has become open source and way more mature than anything I had built for this. It's a combination of a back end, a database, an API layer, and an SDK for client and server. I've talked about it a lot in other videos. It's still how I love to build most full-stack services.

![My last big (hand coded) overhaul](slides/00-26-30-last-hand-coded-overhaul.jpg)
*26:30 · My last big (hand coded) overhaul*

**[26:50]** Before I was ready to use Convex in T3 Chat, I was building my own sync engine by hand, and it was horrible. It worked, but maintaining it was hell. Porting T3 Chat from my custom sync engine to Convex was one of the hairiest, most difficult overhauls I've ever done. When I finally merged that 25,000+ line PR, most people didn't feel a difference, beyond things being more likely to stay in sync if they used it on their phone and computer at the same time.

**[27:27]** It's probably the most I've ever worked on one big underlying tech change. I spent a whole month on it: I started the month with COVID, and at the end of the month I learned I had to have my hand reconstructed, so I knew it would be my last time sitting and coding for a while. It had rough edges. We were one of the biggest Convex customers at the time, so it caused not outages, but weird edges breaking for things we did a lot of that other customers didn't. They smoothed it all out quickly. But damn, it was so much work, and so much fun. None of our users could really have noticed the difference until it shipped, and after that is when we got to start doing the fun stuff.

**[28:07]** I didn't do this overhaul because I was tired of maintaining the custom sync code, although I was, or because the database costs were absurd, although they were. I did it because we'd scaled up the team a bit. I'd pulled Julius in full-time, Mark was constantly putting out the fires I was creating, and I was the only person who could touch the back-end database code, because it was the right-ish platform for what we needed but I was the only one who understood it. So I was blocking my team constantly, and it was fragile and breaking all the time. The move to Convex fixed that, and let me not code for a few months because of my hand while we kept iterating on T3 Chat and improving the product.

**[28:53]** What I'm trying to say is that I love these overhauls, the ones where no one outside can or should feel a difference, but we know they set us up to work much more effectively. And then you get to feel the increased movement that you and your teammates get on the product side once it lands. The exciting thing about this overhaul was watching how many more PRs Mark and Julius put up and landed because they could move around the codebase so much more easily.

## Slop is slop, wherever it comes from

**[29:26]** Hopefully you can see where we're going now. I was writing slop before agents were. The setup we had for T3 Chat before Convex was a bunch of Theo sync-engine slop, constantly causing friction and getting in my team's way. I was an incredibly effective chef when it came to cooking slop. Even at the time, I wouldn't have defended how it was implemented, only why. (And yes, as chat pointed out, that's why there are five videos of me switching the database in T3 Chat.) It was a great opportunity to try things, learn, and build a scalable platform at an absurd pace while running my channel and my company. I loved every moment.

**[30:08]** But the important thing about my slop is that it was blocking my team. Where the slop comes from doesn't matter, and neither does who your team is. Let me reframe it: **Sonnet 4.5 slop was blocking Opus 5.5.** You see where we're going.

![I was writing slop before agents. My slop was blocking my team. Sonnet 4.5 slop was blocking Opus 5.5.](slides/00-30-20-slop-before-agents.jpg)
*30:20 · I was writing slop before agents. My slop was blocking my team. Sonnet 4.5 slop was blocking Opus 5.5.*

**[30:23]** All the time and effort I spent on the platform side of this line, setting up my team and myself to be more successful, was always something I loved, both because it's fun and because I'd see the impact on the other side. It took a long time to see that impact, and even longer to make the changes, but it was satisfying work that made me feel like an engineer. **This work has gotten ten times more important than it's ever been.**

## Everything is malleable

**[30:57]** One of the first conversations where I felt like I shouldn't be allowed to be there: I was tweeting, back when I had about 50 followers, about TypeScript stuff at Twitch. Our TypeScript checks had gotten to 15 to 20 minutes, and `npm run dev` took 3 to 5 minutes just to start working on a project. I was so desperate to fix it that I replied to Daniel Rosenwasser from the TypeScript team on Twitter, asking about some TypeScript performance stuff he was talking about. He DM'd me, we chatted, and I got to introduce him to the browser clients team, brokering a meeting between Twitch's platform team and the TypeScript team, at 21, when I felt like I didn't belong anywhere yet.

**[31:53]** That was the moment of: oh, all of these things are malleable. They can all be changed and improved. They're made by people no more special than you or me, and you can just talk to them, work with them, and get things changed. And to this day: when I just put out TS Rust, the TypeScript team reached out, we had a great talk, and I got to chat with Anders Hejlsberg, the creator of TypeScript, the language that changed my life. That's so cool. The same mindset that led me to reply to Rosenwasser on Twitter is the mindset that led me to build TS Rust.

## Gardening

**[32:44]** And the best way I can describe that mindset is **gardening**. I use gardening as the analogy because I want to emphasize that we shouldn't be the ones growing the code. We now need to build environments where the code can grow in the right direction, with the right nutrients, support systems and monitoring, so that the likelihood a plant grows successfully is as high as possible, and the likelihood you can recover it before it becomes a weed and infects your garden is as high as possible too.

![Gardening.](slides/00-32-50-gardening.jpg)
*32:50 · Gardening.*

**[33:14]** I know this because I was already doing it. The time I spent improving type checks at Twitch was to make it so everybody could work on the codebase more easily, check things faster, work more confidently, and grow. A few months ago, working on T3 Code, I saw how much time was spent in our CI and how much RAM and CPU my machines spent type-checking. Even with the TypeScript Go rewrite, T3 Code is a massive project and takes a lot of CPU time to check.

**[33:46]** Previously, in those situations, the effort to make things better was so high and the value so low that it was rarely worth it. At Twitch, we had a bunch of incredible Go engineers; we absolutely could have dedicated 20 people to rewriting TypeScript in Go before the TypeScript team even thought of it. But that would have been an absurd undertaking, not worth it to unblock a measly 600 to 800 front-end engineers from waiting on their dev servers. **Now I'm rewriting TypeScript in Rust so that a three-person team can move slightly faster.**

**[34:28]** The cost-benefit analysis used to be really hard, but we'd still do some of these. To adopt hooks more heavily, we had to move from Apollo GraphQL 2 to 3 on the client. Apollo had removed a bunch of legacy stuff we used heavily across Twitch. So we made one shared PR with the move to Apollo 3, took every TypeScript file that broke as a result, put them in a Google Sheet sorted alphabetically, and had volunteers claim chunks. Each of us manually fixed the type errors in our files and tested that the code still worked. Thousands of files across a gigantic codebase. That's what it took to change our GraphQL client, one package that lets us define GraphQL queries. It took about eight people plus a bunch of helpers more than a month. **That's one prompt now.**

**[35:45]** Historically, gardening work was only worth it if you were shipping at such scale, with friction so high, that you could justify the insane investment. That only happened at big companies architected to split platform and product. A lot of companies are struggling right now because they didn't separate product and platform properly, and their product engineers are stuck doing platform work they don't understand well enough, and can't keep up.

## Agents are blocked harder than we were

**[36:16]** But the calculus is very different now. I've been hinting that agents make these kinds of changes way easier. That's one side of the equation. The other side is arguably more interesting. All the things blocking me and my teammates were annoying, but best case, if I could file 10 PRs a week with them broken, fixing them might get me to 12 or 15. **Your agents get blocked much harder by these things.**

**[36:47]** If it takes 5 minutes to spin up the dev server to check whether the code works, your agent is blocked insanely deeply. If you're using 5-minute cache TTLs, you're also wasting a ton of tokens, because you won't hit cache reads when you wait that long to validate a change. If your CI is too slow or uses too much RAM and CPU, you're heavily limited in how much work you can parallelize. If your release pipeline is too slow, and you're scared of releasing because it might take too long, or worse, there's something bad in it and the fix release takes even longer, you won't be hitting merge as much.

**[37:26]** Constant maintenance of the platform has never been more important, because neglecting it blocks your agents even harder than it blocked us. All the work you can do to trim these pieces of friction, kill these weeds, and get these problems out of your garden is so important.

**[37:45]** And there's one really big reason I've been dancing around: **slop grows faster than weeds do.** If you aren't constantly maintaining your garden, you'll very quickly come back to a garden made up mostly of weeds. This is the problem destroying so many things, and this is what our job is going to be. We have to spend a ton of time making sure we put the right fertilizer in the garden. Once the plants sprout, we have to put the right posts up and wrap the right material around them so they keep growing vertically and don't fall over and break. And we have to remove weeds as soon as we notice them.

![Slop grows faster than weeds.](slides/00-37-50-slop-grows-faster.jpg)
*37:50 · Slop grows faster than weeds.*

## Examples from T3 Code

**[38:30]** To give an example of the work I'm talking about, here's a PR I'm particularly proud of. I deleted around half of all the unit tests in T3 Code. The more I looked at them and worked in the codebase, the more I realized how many were useless, and more importantly, how useless tests multiply and lead to more and more unnecessary edge cases being tested for no good reason. That's how I deleted 250,000 lines of code in one PR, and we've had no regressions that any of the deleted tests would have caught. Of the 11,000 tests, I brought back four total. This is a phenomenal example of gardening. This is the kind of thing that is our job now.

![PR #22557: delete 11k low-signal tests so CI runs faster and flakes less (+5,771 / −258,735 lines)](slides/00-38-45-delete-half-the-tests-pr.jpg)
*38:45 · PR #22557: delete 11k low-signal tests so CI runs faster and flakes less (+5,771 / −258,735 lines)*

**[39:14]** Great follow-up question from chat: how do we prevent it from happening again? By monitoring it. We made some guidance changes to the repo, to AGENTS.md and things like that, to steer agents away from writing bad tests. Just deleting the slop, killing the weeds, helps a lot, but bad tests still popped up here and there. So whenever one of us noticed one, we'd ask the person who contributed it to find the thread where it happened and ask their agent: why? What led you to add this test? Why did you think it was a good idea? We used that to go to the root of the problem, whatever stem the weed grew from, and kill it.

**[39:58]** That's one type of gardening. Here's another one I'm really fond of. I was getting tired of performance regressions in the wire protocol: how data gets from the server on your machine, where everything runs, to the client on your phone or computer. I'd put a ton of time into making it as efficient as possible, as little as about 5 KB to load even a big thread. But it kept regressing. After a week of improving the performance, subtle, small PRs that didn't look like they'd cause problems did.

**[40:38]** So I built the **thread transfer impact** tool: an action that runs on every PR, takes a bunch of real event data from real Codex and Claude threads, runs it through a fully simulated end-to-end pipe, and checks how much data goes through. It prints the result in every PR and flags big red X's when anything causes a meaningful regression.

![Thread transfer impact: the CI comment posted on every PR](slides/00-40-30-thread-transfer-impact.jpg)
*40:30 · Thread transfer impact: the CI comment posted on every PR*

**[41:03]** This worked incredibly well, for a few reasons. It puts feedback in the PR that a babysitting agent will notice and address. It gives developers and reviewers clear feedback on whether the metrics we care about are changing. But most importantly, and this is really silly, it tells the agent that this is something we care about and should optimize for. Going back to the garden analogy, it's like the wooden stake you put next to a plant so it grows in that direction. This one small CI check, which takes under 45 seconds, maybe 30, has been an incredibly useful post in the garden, guiding the plants to grow the right way, away from the weeds.

**[41:56]** Do you know how much fun it was to do this work? I'm a bit of a nerd about protocol stuff, but I really like representations of data and finding the right set of data to send between platforms, products and features. And that side of my brain has never been so valuable. The vast majority of my work on T3 Chat after month two was unblocking my team by improving the platform so everyone else could build the features our users needed. **Now I'm doing that with and for agents.**

**[42:27]** I'm building the best possible codebase to contribute to. It might have some tedious parts and some strict checks, but it's the best damn garden I've ever been lucky enough to see, much less work in. And I'm constantly quadruple-checking my agents to see where they get stuck, what weeds they trip over, what fertilizer confuses them most, what posts they need to grow against. If you don't think that's engineering, I don't know if you ever were an engineer. I've never felt more like I was building a platform than I do today, and it's so much fun.

## What a healthy garden gets you

**[43:05]** Even if you don't love this kind of maintenance and platform work, I think you'll love what happens on the other side. That's the magic that took me from enjoying this for its own sake to almost feeling bad for any second I'm not doing it, because I've seen how much impact it has.

**[43:21]** This is PRs merged per day since T3 Code started, and my face is covering the vertical lines because of how vertical they are. This is what happens when you maintain your garden well. We went from consistently about 2 to 20 PRs merged a day, to a slow weekend day being 60, and active days in the 400+ range. That's because our garden is really healthy.

![T3 Code: PRs merged per day](slides/00-43-30-prs-merged-per-day.jpg)
*43:30 · T3 Code: PRs merged per day*

**[43:50]** Don't tell me Poteto stumbled on the same goddamn analogy as me! Why am I learning this now? I didn't even see this post; I would have liked it. Thank you, chat. Apparently I'm not as unique as I like to think. Lauren and I are too aligned recently; it's dangerous. Anyway, she seems to fully agree: "every team needs a gardener. someone quietly watching the stream of PRs flowing into your codebase, noticing the smells: the third isRecord this week, the lint suppressions creeping like ivy across your carefully planned garden. a steady hand tending the weeds that would engulf it in slop if left unchecked." Yep.

![Lauren (@poteto) on X: every team needs a gardener](slides/00-44-05-poteto-gardener-post.jpg)
*44:05 · Lauren (@poteto) on X: every team needs a gardener*

## Outro

**[44:28]** If I go any longer, this video will literally go on forever, so I'll stop here. Let me know if you enjoyed this, and if you can, fight the obnoxious commenters, because I know they'll be obnoxious on this one. If you liked it, let me know if I should do more like this, because I'd love to talk more about the techniques I've been using to maintain my garden and make my codebases pleasant to work in. Some are working great; some I don't know yet. But it's a really fun time to be building this way.

**[44:58]** I've never enjoyed my work more than I do today, and I hope some of what I shared helps you enjoy it the same. I know this whole world is changing really fast and that it's scary, but if you find the magic within it, it's also the most fun it's ever been. And if even one of you can now see the magic where you might have missed it before, this was worth all the shitty comments I'm about to see.

**[45:18]** Until next time, peace, nerds.

---

## Notes on the cleanup

- Section headings are mine; the video has none.
- Name fixes: "Tanner Lindsay" → Tanner Linsley; "Fred Shot" → Fred Schott; "Helsberg" → Anders Hejlsberg; "Thallus" (a chatter) left as heard.
- "Sun at 4.5 slop was blocking Opus 5.5" → "Sonnet 4.5 slop" (matches his whiteboard at 30:15).
- "the exact who pulled me into Twitch" → the exec; "VOD team in working go" → working in Go; "whole request" → pull request; "agents and D" → AGENTS.md; "Love Tony death" → love Tony to death; "she sees to fully agree" → seems.
- "everything here is mobile and can be built nested" → "modular". Inferred.
- "real Codex threads and threads" → "Codex and Claude threads" (matches the CI table on screen).
- The Poteto quote at 43:50 is copied from her post as shown on screen.
