# Raising the Ceiling Without Drowning in Done: Reading Katie Dill’s Talk as an Engineer

*Notes and critique on Katie Dill’s talk, ["Raise the Ceiling: How to Scale Intent, Quality and Artistry with AI"](https://www.youtube.com/watch?v=GLvFTMtw4Jk) (Lenny & Friends Summit, September 10, 2026). Timestamps refer to the [transcript](transcript.md).*

Katie Dill’s thesis is that AI has triggered a software building boom like post-WWII construction, when fast new methods copied the *surface* of modernism without the principles behind it. Left to defaults, AI produces "zombie UI" — generic, prematurely finished, and treated as disposable. Her answer is to "raise the ceiling, not just the floor" (19:45) by holding a clear point of view, encoding standards into the tools agents actually use, editing hard after the build, and spending the time AI saves on real craft rather than just higher output.

It is a design-leader keynote, so parts of it float at manifesto altitude. Still, several pieces cut straight into daily engineering with coding agents — and where her argument gets thin is just as useful to notice as where it lands.

## The argument, stripped of stage polish

Dill diagnoses AI’s default drift through three "watch points":

- **Probable (02:17).** LLMs return what has been popular, not what fits your product. She shows a dark-mode landing page that looks like generic SaaS until you learn it is for an all-you-can-eat Korean BBQ restaurant (02:38).
- **Finished (02:55).** "The temptation of done," which she compares to a microwave burrito: "I'm willing to overlook some pretty serious flaws. It's nearly inedible, but I'm so enamored by the speed of execution" (03:06). One prompt yields rounded corners and drop shadows that *look* complete before the problem is solved.
- **Disposable (03:56).** When work is cheap to generate, ownership slips: "We sometimes let the responsibility for our decisions fall by the wayside and don't really think about the long term. Like, who's maintaining this anyway?" (03:56).

Together, those three produce zombie UI — "the proliferation of patterns ill-suited to the context at hand" (04:13).

![Slide showing a post captioned "everyone and their vibecoded website" above rows of identical castles in Turkey](slides/00-04-23-zombie-housing-turkey.jpg)
*04:23 · Probable, finished, and disposable compounding at scale.*

Her four prescriptions form one chain: **have a point of view**, because "if you don't, AI will give you one" (05:46); **encode your standards into the machine**, because humans won't be in the room for every interface or fix — "the object of design is no longer the screen. It is the system itself" (09:31); **refuse to confuse done with good** (12:22); and **unleash creativity and artistry** (16:26) with the cost savings AI creates.

## Where the talk is strong

Three parts hold up well under scrutiny.

**1. Naming where quality filtering moved.** Most complaints about "AI slop" stop at taste. Dill’s sharper point is structural: "The filter is gone" (12:28). Scarcity used to prune weak ideas before and during the build. Now a team can build twenty prototypes in a week, so "the filtering that used to happen throughout the process now needs to happen after the build, when it is a lot harder to say no" (12:53). Saying no to a doc is easy; deleting a working branch feels wasteful even when an agent wrote it in ten minutes.

**2. Killing the "AI quality bar."** In a critique of an AI-assisted ad, a partner eager to ship asked: *"What's the quality standard for something made with AI?"* (07:08). Dill’s reply is the cleanest line in the talk: "Why should it matter how it was made? It doesn't matter to users how it was made. It matters to them whether it's good or not" (07:25).

![Slide reading "What's the quality standard for something made with AI?"](slides/00-07-25-quality-standard.jpg)
*07:25 · Users only see the output, never the prompt.*

**3. Stripe’s MCP-to-CLI pivot.** This is the most concrete technical lesson in the talk, backed by an honest admission of failure. Stripe first built an MCP exposing their design docs, and "the results were not great. It wasn't specific enough, and it wasn't driving the right outcomes. Three different people could put in the same prompt and get three different results" (11:07). They moved to a CLI built on their design system — "a harness that makes the AI far more obedient" by pulling docs "at the right time and place to avoid context rot" (11:27) — and expanded the system from atomic components to "full templates and flows" (11:45).

![Collage of Stripe's design system showing decision flowcharts, do/don't rules, component trees, and code snippets](slides/00-12-13-templates-and-flows.jpg)
*12:13 · Templates, decision trees, and flows rather than isolated components.*

She immediately caps the claim with Christopher Alexander: *"A system can satisfy every rule and still be dead"* (12:13).

## Where the argument gets thin

From an engineering seat, four spots gloss over real tension.

**"Have a point of view" stays abstract.** Saying Stripe cares about optimism (06:22) and telling people to get "really good at noticing" (08:18) is easy to endorse. In my experience, a useful point of view in software isn't a brand adjective — it is a tie-breaker when latency, scope, and craft collide. Dill gets closer with "go one level deeper than what your customer could see" (08:00), but never shows a trade-off where a point of view forced a painful no.

**Obedience and variation pull against each other.** Section two wants a strict harness — like Gutenberg’s 290-character type system (10:01) — so agents stop drifting across prompts. The closing celebrates John Ruskin’s Gothic architecture, where "not even one column was like another" (20:26), and tells leaders to "protect the strange" (19:20). In real systems, those goals fight. You want strict obedience on auth, billing state machines, shared form patterns, and API contracts, and Gothic variation only where novelty serves the user. Praising both skips the real architectural question: where the boundary sits.

**The editing bottleneck isn't priced.** Her flagship editing examples are marquee creative artifacts: 56 AI iterations on the summit’s opening animation (15:42), and a hand-marbled book cover tuned with AI (18:03). Those show AI widens exploration when someone can obsess over one piece. They don't answer how a small engineering team pays the review tax across dozens of weekly changes — or handles the maintenance tail she raises at 03:56 and mostly drops. Asking "Who is doing this in your organization?" (13:15) names the role, not the bandwidth.

**"New interfaces" overpromises on its examples.** Saying "chats, charts, CLIs: no way is that the epitome of great interaction" (16:50) and invoking multi-touch and the synthesizer (17:13) sets up a paradigm shift. The examples right after — nicer data viz, characterful restaurant sites, AI art, a book cover (17:40–18:17) — are better-crafted versions of existing surfaces.

## What this means when you build with coding agents every day

The rest is my own translation of Dill’s talk into daily engineering across backend services and a Nuxt web app.

### 1. Encoding standards: harnesses and canonical slices beat bloated `AGENTS.md` files

Most teams start where Stripe started: dump conventions into prose (`AGENTS.md`, wiki pages, or a docs MCP) and hope agents follow along. Most hit the same wall — context rot and drift. Ask an agent for an endpoint or page three times, and you get three error-handling styles, three Nuxt data-fetching patterns, and a duplicate helper.

Stripe’s move to a CLI harness plus templates and flows points to a sturdier setup:

- **Move hard rules out of prose into executable checks.** Types, lint rules, contract tests, and architecture checks enforce standards deterministically without eating context. Keep `AGENTS.md` short and reserved for intent, repo layout, and trade-offs that tooling cannot express.
- **Load guidance just in time.** Scoped instructions next to the code (or small scripts/skills invoked per subsystem) beat one monolithic manual an agent skims past.
- **Give agents canonical flows, not just primitives.** Shared UI components in a Nuxt app don't stop an agent from shipping broken loading states, inconsistent validation, or misplaced route fetching. One canonical end-to-end page — with loading, empty, and error states wired up — scales intent better than a component catalog. On the backend, the equivalent is one clean reference slice from handler through validation, domain logic, persistence, error mapping, and logging.

Still, Alexander’s warning holds verbatim in software:

![Slide reading "A system can satisfy every rule and still be dead." — Christopher Alexander](slides/00-12-23-alexander-quote.jpg)
*12:23 · Green CI and clean lint don't mean the change is right.*

A PR can satisfy every check in your harness and still introduce the wrong abstraction or solve the wrong problem.

### 2. Refusing to confuse done with good: reviewing past the microwave burrito

Coding agents make "the temptation of done" (02:55) constant. A PR lands in two minutes with tidy names, clean diffs, and passing mocked tests. It *feels* finished, which is how microwave burritos get merged.

Taking Dill’s editor role (13:15) seriously changes how you review agent PRs:

- **Experience the built thing, not just the diff.** "A lot of things look good in isolation, but when you pull it all together into the user journey, it feels a little disconnected" (13:34). Open the Nuxt route and test slow responses, empty states, keyboard paths, and narrow viewports. Hit the real backend endpoint, check queries and logs, and test failure modes instead of trusting tests the same agent wrote.
- **Hunt for "green cup" decisions.** Dill quotes Nabeel Qureshi: *"One of the things that so offends us about AI slop is the sense that the details don't matter. The cup is green, but it may as well have been blue"* (14:35). Agents leave the same arbitrary choices in code: a new dependency for ten lines of logic, an unexamined timeout, an inconsistent JSON field name, a retry loop nobody asked for. None fail CI; together they leave a codebase where nobody knows what was intentional and what was a coin flip.
- **Delete working agent code without guilt.** Once filtering moves after the build, throwing away a clean-looking branch has to feel cheap. Generation cost pennies; maintaining a mediocre design costs years.

### 3. Spending the savings on the ceiling

Dill’s best question is her closing one: "AI lowers the cost to create. Let's spend some of those savings on making something truly special" (19:45).

For a product engineer, raising the ceiling rarely means 56 iterations on an animation. It means spending the hours saved on CRUD boilerplate, DTOs, and scaffolding on the work deadlines usually kill: clearer error messages when a flow fails, thoughtful empty and loading states in the web app, fixing an N+1 query before it bites, and small touches that show someone anticipated the user’s context — like today’s date in a calendar tab (04:58) or built-in troubleshooting before a flow breaks (05:08).

You don't need Gothic variation on every internal service. You do need an opinionated harness guarding the routine parts, an editor willing to reject "done," and the discipline to spend AI’s dividend on software that feels cared for.
