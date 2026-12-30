<div align="center">

<img src="docs/social-preview.jpg" alt="AI Learning Resources, with Learning built from trail stones beside a lantern-lit path up to a cabin" width="800">

# AI Learning Resources

A community learning path from zero to building your own AI-powered workflows, apps, and agents.

[![GitHub stars](https://img.shields.io/github/stars/conorbronsdon/ai-learning-resources?style=social)](https://github.com/conorbronsdon/ai-learning-resources/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Podcast](https://img.shields.io/badge/Podcast-Chain_of_Thought-purple?style=flat-square)](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)
[![X](https://img.shields.io/badge/X-@ConorBronsdon-black?style=flat-square&logo=x)](https://x.com/ConorBronsdon)

</div>

---

Start at Stage 1 and work forward, or jump to wherever you are.

Anyone can add to the path, including the people who make the resources. [Suggest a resource](https://github.com/conorbronsdon/ai-learning-resources/issues/new?template=suggest-a-resource.yml) or open a PR. [CONTRIBUTING.md](CONTRIBUTING.md) lists the five things a submission needs.

✅ = tested: the maintainer has read, watched or worked through it and recommends it. No mark means that hasn't been confirmed, not that something is wrong with the resource. Chain of Thought links are the maintainer's own podcast and newsletter.

Want the plain-English version first? [AI, decoded](https://chainofthought.show/ai-decoded/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources) on chainofthought.show has short explainers for the same ground, each drawn from a Chain of Thought conversation.

## Contents

- [Prerequisites](#prerequisites)
- [Structured courses](#prefer-a-structured-course) (alternative to the staged path)
- [Stage 1: Understand How AI Works](#stage-1-understand-how-ai-works)
- [Stage 2: Start Using AI Effectively](#stage-2-start-using-ai-effectively)
- [Stage 3: Evaluate What AI Produces](#stage-3-evaluate-what-ai-produces)
- [Stage 4: Build with AI Coding Tools](#stage-4-build-with-ai-coding-tools)
- [Stage 5: Think Strategically About AI](#stage-5-think-strategically-about-ai)
- [Keep Learning](#keep-learning) (ongoing resources)

## Prerequisites

**Git:** Claude Code and many AI tools use Git for version control. If you're new to it, [GitHub's About Git guide](https://docs.github.com/en/get-started/using-git/about-git) will get you up to speed in 10 minutes. Prefer video? [Git Explained in 100 Seconds](https://www.youtube.com/watch?v=hwP7WQkmECE) (Fireship, 3 min) covers the essentials.

## Prefer a structured course?

If you'd rather follow a full curriculum than work through the stages, start with one of these:

| Course | Provider | Format | Level |
|--------|----------|--------|-------|
| [Anthropic Academy](https://anthropic.skilljar.com/) | Anthropic | Self-paced, free | Beginner → Advanced |
| [OpenAI Academy](https://academy.openai.com/) | OpenAI | Self-paced, free | Beginner → Advanced |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | Microsoft | 21 lessons, Python/TS | Beginner → Intermediate |
| [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) | Microsoft | 12-week curriculum | Beginner |
| [LLM Course](https://github.com/mlabonne/llm-course) | Maxime Labonne | Colab notebooks | Intermediate → Advanced |
| [Start Machine Learning](https://github.com/louisfb01/start-machine-learning) | Louis Bouchard | Reading list | Beginner |

Otherwise, follow the staged path below.

---

## Stage 1: Understand How AI Works

You don't need a CS degree. You need mental models for what's happening under the hood so you can reason about what AI can and can't do.

### Start here

- **[Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI)** — Andrej Karpathy (3.5 hrs)
  The single best general-audience walkthrough of how LLMs are built: pretraining, finetuning, RLHF. No technical background needed. If you watch one thing, make it this.
  *Shorter version: [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (1 hr)*

- **[Neural Networks](https://www.3blue1brown.com/?topic=neural-networks)** — 3Blue1Brown (video series)
  The gold-standard visual explainer. Starts with "what is a neural network?" and builds through backpropagation to transformers and attention. Chapters 5-7 cover LLMs specifically.

- **[What Is ChatGPT Doing... and Why Does It Work?](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/)** — Stephen Wolfram
  Deep, readable explainer covering embeddings, tokens, transformers, and the philosophical "why" behind next-token prediction. Also [a book](https://www.amazon.com/What-ChatGPT-Doing-Does-Work/dp/1579550819).

### Go deeper

- **[The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)** — Jay Alammar
  The canonical visual blog post for understanding transformer architecture. More technical than the above, but still accessible with diagrams for every step.

- **[The AI Revolution: Road to Superintelligence](https://waitbutwhy.com/2015/01/artificial-intelligence-revolution-1.html)** — Tim Urban (Wait But Why)
  Written in 2015, pre-LLM, but still the best accessible piece on why AI matters at civilizational scale. Good for the "why should I care" framing.

- **[GenAI Handbook](https://genai-handbook.github.io/)** — William Brown
  Curated roadmap organizing the best scattered resources into 9 structured sections. Good if you want a self-directed syllabus. Written in June 2024 for readers with some coding experience and high-school math.

### Podcast episodes

Episodes from [Chain of Thought](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources) that help build your mental model:

- **[Beyond Transformers](https://chainofthought.show/podcast/43-beyond-transformers-how-liquid-ai-is-rethinking-llm-architecture-maxime-labonne/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Maxime Labonne. Model architectures beyond the transformer — what comes next.

### Before you move on

Explain to someone, in your own words, what pretraining and finetuning each do, and why a chatbot can state something false with complete confidence. If you get stuck, go back to the part you couldn't explain.

## Stage 2: Start Using AI Effectively

You understand the basics. Now make it useful.

### Choosing a tool

There are many AI tools, and more launching every week. The main ones worth knowing:
- **ChatGPT** (OpenAI) — the most widely used, good general-purpose starting point
- **Claude** (Anthropic) — strong at writing, analysis, and long documents (my personal favorite as of 2026)
- **Gemini** (Google) — integrated with Google Workspace
- **Perplexity** — AI-powered search with citations
- **Claude Code / Codex / Cursor / Devin Desktop** (formerly Windsurf) — AI coding tools (see Stage 4)

Don't overthink the choice. Pick one and start using it daily. You'll develop preferences fast.

### Start here

- **[An Opinionated Guide to Which AI to Use to Do Stuff](https://www.oneusefulthing.org/p/an-opinionated-guide-to-which-ai-b22)** — Ethan Mollick
  Which AI to pick, when a free chatbot is enough, and how to hand an agent a real task without giving it more access than it needs. This is the Summer 2026 edition. He writes a new one every few months, so check [his archive](https://www.oneusefulthing.org/archive) for a later version.
  *Video alternative: [AI's Productivity Paradox — and What It Means for You](https://www.ted.com/talks/ethan_mollick_ai_s_productivity_paradox_and_what_it_means_for_you) (TED Talk, 12 min) — live demos of AI transforming productivity.*

- **[How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw)** — Andrej Karpathy (2 hrs)
  A practical tour of his day-to-day LLM use: which tool for which job, settings worth changing, voice, search, and file workflows. The hands-on companion to his Stage 1 deep dive.

- **[Co-Intelligence: Living and Working with AI](https://www.amazon.com/Co-Intelligence-Living-Working-Ethan-Mollick/dp/059371671X)** — Ethan Mollick (book)
  Best single book for non-technical professionals. Four principles: always invite AI, be the human in the loop, treat it as a smart-but-alien collaborator, assume it's the worst AI you'll ever use. Published in 2024, when using AI mostly meant chatbots. His October 2026 follow-up, [Co-Existence](https://www.penguinrandomhouse.com/books/813026/co-existence-by-ethan-mollick/), covers working with AI that is sometimes better than you.

### Go deeper

- **Prompt engineering references** — Useful as reference material, but don't over-invest here. Modern tools handle most prompting complexity for you. If you want to go deep: [Anthropic's guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Anthropic's interactive tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) (free, hands-on), or [DAIR.AI's Prompt Engineering Guide](https://www.promptingguide.ai/) (comprehensive reference).
  *Video alternative: [Prompt Engineering Tutorial](https://www.youtube.com/watch?v=_ZvnD73m40o) (freeCodeCamp, 42 min)*

- **[Christmas Family Photo Prompts](https://nanoprompts.org/use-cases/portrait-artistic-photography/christmas-family-photo-prompts)** — NanoPrompts
  A worked example of briefing an image tool: set the people, positions, crop and light, check the result, then change one thing at a time. The theme is seasonal, but the method works for other pictures.

- **[How to run an LLM on your laptop](https://www.technologyreview.com/2025/07/17/1120391/how-to-run-an-llm-on-your-laptop/)** — Grace Huckins (MIT Technology Review)
  Why you might run an open model on your own computer, how much memory it takes (roughly 1 GB per billion parameters), and what small models get wrong. From July 2025, so choose a newer model than the ones it names.
  *Then try it without the command line: [Get started with LM Studio](https://lmstudio.ai/docs/app/basics) (free app, 16 GB of memory recommended) covers downloading a first model and chatting with it.*

### Know the limits

AI tools hallucinate, leak data to providers, and confidently produce wrong answers as they seek to predict the right response. Before relying on them:
- Never paste sensitive/proprietary data into a tool without understanding its data policy
- Always verify factual claims, especially numbers, citations, and dates
- AI is a collaborator, not an authority — you own the output
- If a tool can act for you, keep approval on for anything that sends, spends or deletes. An agent that reads your email or the web can be tricked by instructions hidden in what it reads (prompt injection)

To practice checking citations:

- **[An AI bibliography: a working DOI can lead to the wrong paper](https://blog.aeneia.pl/en/bibliografia-z-ai-doi-tytul-i-wlasciwy-material-en)** — Aeneia
  How to check that an AI-generated citation points to the right paper and that the paper supports the claim.

### Podcast episodes

- **[He Named His AI Coworker MARVIN. It Runs 90% of His Day.](https://newsletter.chainofthought.show/p/he-named-his-ai-coworker-marvin-it?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Sterling Chin. A practitioner who stopped treating AI as a tool and started treating it like a junior employee. The clearest example of what daily AI integration looks like.

### Before you move on

Give an AI tool one real task from your week. Check every factual claim in what comes back, and write down what it got wrong and how you caught it.

## Stage 3: Evaluate What AI Produces

AI output can't be checked with a simple pass/fail test: the same input can give different answers, and many answers are a judgment call. Evals are how teams find out whether an AI system does its job before users find out it doesn't. Learn this before you build, and the next stage goes faster.

### Start here

- **[Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)** — Hamel Husain
  Why every AI product needs evals, and three levels of testing, from quick automated checks on every change to A/B tests with real users, with a worked example.

- **[Why AI evals are the hottest new skill for product builders](https://www.youtube.com/watch?v=BsWxPI9UM4c)** — Lenny's Podcast with Hamel Husain and Shreya Shankar (video)
  The same ideas framed for product managers and leaders rather than engineers.

### Go deeper

- **[A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/)** — Hamel Husain
  How the teams that improve fastest work: error analysis, simple data viewers, domain experts writing prompts, and roadmaps that count experiments instead of features.

- **[AI Evaluations Clearly Explained in 50 Minutes (Real Example)](https://www.youtube.com/watch?v=uiza7wp1KrE)** — Peter Yang with Hamel Husain (video)
  A worked example from start to finish, if you learn better by watching someone do it.

- **[How do you test an AI system when the output isn't deterministic?](https://chainofthought.show/ai-decoded/how-to-test-an-ai-system/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — AI, decoded
  The plain-English version: test properties instead of exact answers, and rerun the suite on every change.

- **[Test what an LLM extracts when a field disappears](https://gist.github.com/hculap/53b660e78ab88da9ee1ea94fa0ddaf07)** — Szymon Paluch (Python)
  Remove a line from a sample invoice and see why a made-up purchase order number passes a format check. Then run a test that catches it.

### Podcast episodes

- **[Practical Lessons for GenAI Evals](https://chainofthought.show/podcast/5-practical-lessons-for-genai-evals-chip-huyen-and-vivienne-zhang/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Chip Huyen & Vivienne Zhang. What a hallucination is, when it matters, and how to evaluate for it.
- **[Mindset Over Metrics](https://chainofthought.show/podcast/37-mindset-over-metrics-how-to-approach-ai-engineering-hamel-husain/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Hamel Husain. Why error analysis ("look at your data") beats a dashboard of generic metrics.
- **[Explaining Eval Engineering](https://chainofthought.show/podcast/46-explaining-eval-engineering-galileos-vikram-chatterji/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Vikram Chatterji (Galileo). Treating evals as ongoing engineering work, and who writes them.
- **[Every AI Agent Has an Evaluation Gap](https://chainofthought.show/podcast/57-every-ai-agent-has-an-evaluation-gap-alex-ratner-snorkel-ai/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Alex Ratner (Snorkel AI). Why AI capabilities are outrunning our ability to measure them, and where benchmarks fit.

### Before you move on

Collect ten outputs from an AI task you repeat. Mark each one pass or fail, write a sentence on why, then group the failures by cause. That is a small error analysis, and the biggest group is usually what to fix first. Move a rarer failure ahead of it if that one does more harm.

## Stage 4: Build with AI Coding Tools

Hands-on. Install tools, build workflows, connect AI to your actual work. This section focuses on Claude Code and MCP, but the patterns apply to Codex, Cursor, Devin Desktop (formerly Windsurf), Cline, and other AI coding tools too.

### Claude Code

- **[Claude Code Overview](https://code.claude.com/docs/en/overview)** — Anthropic (official docs)
  Start here. Installation (terminal, VS Code, JetBrains, desktop, web), core capabilities, and links to everything else.
  *Video alternative: [Claude Code Beginner's Tutorial](https://www.youtube.com/watch?v=GepHGs_CZdk) (Peter Yang, ~15 min) — hands-on walkthrough from install to building a working app.*

- **[Claude Code Quickstart](https://code.claude.com/docs/en/quickstart)** — Anthropic
  Walk through your first task: explore a codebase, make changes, commit.

- **[Claude Code 101](https://anthropic.skilljar.com/claude-code-101)** — Anthropic Academy
  Free beginner course, from installation and a first prompt through CLAUDE.md, subagents, skills, MCP and hooks. Needs a paid Claude plan or an API key.

- **[Claude Code Best Practices](https://code.claude.com/docs/en/best-practices)** — Anthropic
  Patterns for getting the most from Claude Code — CLAUDE.md setup, workflow patterns, sub-agents.

- **[Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action)** — Anthropic Academy
  Free course for people who already use Claude Code for single prompts: steering long sessions, setting permissions and hooks, scheduling work, and checking what an unsupervised run did.

- **[How Anthropic Teams Use Claude Code](https://www-cdn.anthropic.com/58284b19e702b49db9302d5b6f135ad8871e7658.pdf)** — Anthropic (PDF)
  Internal practices showing how Anthropic's own teams use Claude Code. Good for advanced patterns.

- **[Claude Code GitHub repo](https://github.com/anthropics/claude-code)** — Anthropic
  Public repo for the changelog, plugins, example settings and hooks (`examples/settings`, `examples/hooks`), and filing issues. The CLI itself isn't open source (the license is all rights reserved).

### MCP (Model Context Protocol)

- **[What is MCP?](https://modelcontextprotocol.io/docs/getting-started/intro)** — MCP team
  The docs compare it to "a USB-C port for AI applications." What MCP enables, why it matters, and who supports it (Claude, ChatGPT, VS Code, Cursor, Gemini).
  *Plain-English alternative: [What can MCP actually do?](https://chainofthought.show/ai-decoded/what-can-mcp-do/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources) (AI, decoded) — what MCP unlocks that a chatbot can't, from Block's rollout of MCP-connected agents.*

- **[MCP Quickstart: Build a Server](https://modelcontextprotocol.io/docs/develop/build-server)** — MCP team
  Official tutorial: build a weather MCP server and connect it. Python and TypeScript.

- **[MCP Architecture & Concepts](https://modelcontextprotocol.io/docs/learn/architecture)** — MCP team
  Core concepts: resources, tools, prompts, transports, client-server architecture.

- **[The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)** — Simon Willison
  How hidden instructions in a web page or email can make your agent leak private data, with examples from real products. Read it before you connect a server to anything private: it gives you a three-part check for which combinations of tools are risky.

- **[Official MCP Servers](https://github.com/modelcontextprotocol/servers)** — MCP team
  The small set of reference servers maintained by the MCP steering group; for everything else, the repo points to the [MCP Registry](https://registry.modelcontextprotocol.io/). Browse to see what MCP servers look like in practice.

- **[awesome-mcp-servers](https://github.com/wong2/awesome-mcp-servers)** — wong2
  A curated list of several hundred MCP servers. Good for discovering what's available.

### Building agents

- **[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)** — Anthropic
  The reference piece on agent design: when a simple workflow beats an agent, and the composable patterns (prompt chaining, routing, orchestration) that production systems actually use. Read this before building anything autonomous. It dates from December 2024, and Anthropic notes that much of the tooling it describes has changed since.

- **[Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)** — Anthropic
  Build your own agents on the same tools and agent loop that power Claude Code, in Python or TypeScript. The natural next step once skills and MCP servers feel comfortable.

- **[MARVIN template](https://github.com/SterlingChin/marvin-template)** — Sterling Chin
  An "AI chief of staff" template built on Claude Code: session continuity, goal tracking, daily briefings, and integrations (Google Workspace, Slack, Linear, and more), extensible with commands, agents, and skills. Good example of what's possible once you're comfortable with the basics.

- **[Should recovery resend an action the external service may already have accepted?](https://nickfast2025.github.io/ai-agent-recovery-bulletin/editions/001/index.en.html#Q014)** — AI Agent Recovery Bulletin
  A short case on why resending an interrupted tool call can repeat the action, drawn from two public GitHub issues.

### What to build first

Once you have Claude Code installed, try these as starter projects. Don't have a project? Create an empty folder with a README — that's enough to start.

1. **Add the [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) skill** to a project and run it on something you've written. Seeing Claude audit your own text is the fastest way to understand how skills work.
2. **Write a CLAUDE.md file** for a project you're working on. Start with 3-5 instructions about how you want Claude to behave. Iterate from there.
3. **Install an MCP server** and use it in Claude Code. The [official reference servers](https://github.com/modelcontextprotocol/servers) are good for learning how one works. To connect a service you use, look in the [MCP Registry](https://registry.modelcontextprotocol.io/). The jump from "Claude can read files" to "Claude can access my calendar" is when it clicks.

### Skills & Tools

- **[Introduction to agent skills](https://anthropic.skilljar.com/introduction-to-agent-skills)** — Anthropic Academy. Free course on building, configuring and sharing skills in Claude Code.
- **[agentskills.io](https://agentskills.io)** — Portable skill format that works across 40+ AI coding tools.
- **[AI Tools for Creators](https://github.com/conorbronsdon/ai-tools-for-creators)** — Community list of skills, MCP servers and creative tools for content creators and knowledge workers.

### Podcast episodes

- **[The Critical Infrastructure Behind the AI Boom](https://chainofthought.show/podcast/44-the-critical-infrastructure-behind-the-ai-boom-cisco-cpo-jeetu-patel/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Jeetu Patel (Cisco). Big-picture infrastructure view — networking, compute, the plumbing behind AI.
- **[After Code Gen](https://chainofthought.show/podcast/40-after-code-gen-what-graphite-is-building-for-the-post-ai-dev-stack-greg-foster/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Greg Foster (Graphite). What the dev workflow looks like when AI writes the code.

## Stage 5: Think Strategically About AI

The hardest part isn't using AI — it's knowing what it changes about your work, your industry, and your decisions.

### Start here

- **[Situational Awareness: The Decade Ahead](https://situational-awareness.ai/)** — Leopold Aschenbrenner
  A long, detailed argument about where AI is heading and what it means for security and geopolitics. Written in June 2024, so check its predictions against what has happened since.
  *Video alternative: [Leopold Aschenbrenner on Dwarkesh Podcast](https://youtu.be/zdbVtZIn9IM) (~4.5 hrs) — the full conversation covering AGI timelines, trillion-dollar clusters, and national security implications.*

- **[Co-Intelligence](https://www.amazon.com/Co-Intelligence-Living-Working-Ethan-Mollick/dp/059371671X)** — Ethan Mollick (book, also listed in Stage 2)
  The strategic framing chapters are as valuable as the practical ones. Read it twice — once for "how" and once for "what it means."

- **[Block Cut 4,000 Jobs and Blamed AI. The Truth is More Complicated.](https://newsletter.chainofthought.show/p/block-cut-4000-jobs-and-blamed-ai?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Conor Bronsdon
  What actually happens when a company restructures around AI. The gap between the headline and the reality.

### Podcast episodes

- **[First Code, Then AGI](https://chainofthought.show/podcast/23-first-code-then-agi-softwares-event-horizon-with-poolside-founders-jason-warner-and-eiso-k/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Jason Warner & Eiso Kant (Poolside). Big-picture thinking on the path to AGI through software specialization.
- **[How AI Velocity is Rewriting the Rules for Engineering Leaders](https://chainofthought.show/podcast/36-how-ai-velocity-is-rewriting-the-rules-for-engineering-leaders-chatprds-claire-vo/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Claire Vo (ChatPRD). Leadership accountability framework for AI adoption.
- **[From Demo to Defensibility](https://chainofthought.show/podcast/38-from-demo-to-defensibility-how-to-build-an-ai-business-that-lasts-aurimas-grici-nas/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Aurimas Griciūnas. Why most AI demos don't become real businesses, and what separates the ones that do.
- **[How Block Deployed AI Agents to 12,000 Employees in 8 Weeks w/ MCP](https://chainofthought.show/podcast/48-how-block-deployed-ai-agents-to-12-000-employees-in-8-weeks-w-mcp-angie-jones/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Angie Jones. Concrete enterprise deployment with real numbers.
- **[Architecting AI Agents: The Shift from Models to Systems](https://chainofthought.show/podcast/42-architecting-ai-agents-the-shift-from-models-to-systems-aishwarya-srinivasan/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Aishwarya Srinivasan. How to think about agents as systems, not just models.

### Before you move on

Pick one claim about how AI will change your field. Write down what evidence would prove it wrong, and set a date to check.

## Keep learning

Ongoing sources worth following once you've worked through the stages:

- **[One Useful Thing](https://www.oneusefulthing.org/)** — Ethan Mollick's Substack. The best ongoing writing about AI's practical impact on work. Updated regularly.
- **[Chain of Thought newsletter](https://newsletter.chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources)** — Weekly updates on AI tools, workflows, and what's working in production.
- **[How I AI](https://www.youtube.com/@howiaipodcast)** — Podcast focused on how people actually use AI in their daily work. Practical, not theoretical.
  *Start with: [How to write AI agent loops in Claude Code and Codex](https://youtu.be/JoXbk2fm7jM) (Claire Vo, 29 min) — covers four loop types (heartbeat, cron, hook, goal) and builds two working automations on screen.*
- **[Dwarkesh Podcast](https://www.youtube.com/@DwarkeshPatel)** — Long-form interviews with AI researchers, founders, and thinkers. The best deep-dive conversations on where AI is heading.
  *Start with: [Will Scaling Work?](https://www.dwarkesh.com/p/will-scaling-work) (essay, 2023) — a dialogue weighing whether scaling laws keep holding or hit a data wall, still holds up years later.*
  *Also: [What Fully Automated Firms Will Look Like](https://www.dwarkesh.com/p/ai-firm) (essay, 2025) — lays out what a company run mostly by AI agents actually looks like, not just that it's coming.*
- **[Simon Willison's Weblog](https://simonwillison.net/)** — Deep, practical coverage of LLMs, tools, and the developer experience side of AI.

---

## About

Maintained by [Conor Bronsdon](https://github.com/conorbronsdon). I host [Chain of Thought](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources), a podcast about AI infrastructure, developer tools, and how practitioners use AI in production. Many of these resources were discovered through conversations with guests on the show.

Subscribe to the [Chain of Thought newsletter](https://newsletter.chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-learning-resources) for weekly updates on AI tools, workflows, and what's actually working in production.

## Contributing

Know something that would help someone at one of these stages? Send it in:

1. [Fill in the suggestion form](https://github.com/conorbronsdon/ai-learning-resources/issues/new?template=suggest-a-resource.yml)
2. Or open a PR that adds one entry to the right stage

A submission needs a working link, a clear fit with one stage, a plain one-line description, a note on your connection to the resource, and a star on this repo. The details are in [CONTRIBUTING.md](CONTRIBUTING.md).

Not sure what to add? [These open issues](https://github.com/conorbronsdon/ai-learning-resources/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22%2C%22good%20first%20issue%22) list the gaps we most want filled.

---

## Disclaimer

*This is an independent personal project, not affiliated with, sponsored by, or endorsed by any company. All views expressed are my own.*

## License

MIT (see [LICENSE](LICENSE)).
