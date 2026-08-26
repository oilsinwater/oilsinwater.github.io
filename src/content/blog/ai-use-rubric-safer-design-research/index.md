---
title: "AI Use Rubric for Safer Design Research"
description: "A comprehensive rubric to help designers decide when and how to use AI in high-risk contexts."
date: 2026-02-13
tags: ["llm", "design", "best-practice", "research"]
draft: false
---

## Introduction

---

I am developing this framework with assistance from [Qwen-3](https://openrouter.ai/qwen/qwen3-235b-a22b-2507) and [Sonnet 3.7/4.5](https://claude.ai/), as well as writing and formatting assistance from [TheDrummer: Anubis](https://openrouter.ai/thedrummer/anubis-70b-v1.1). It helps designers—particularly those working in privacy, security, and high-risk contexts—decide when and how to use **Multimodal Models**, **Large Language Models (LLMs)**, and **Diffusion Models**, and critically, when not to.

The goal is enabling "yes, intentionally, with safeguards" rather than blanket rejection, while having rationale for "no" when appropriate. This focuses on the model classes most relevant to design research and product work—Multimodal Models (vision-language, audio-language), Large Language Models (text), and Diffusion Models (text-to-image and adjacent generative media)—but not the full landscape of AI in production. It needs more robust testing but was created for contexts where design decisions affect safety and access.

### Core Challenge

AI tools fundamentally change iteration speed and volume, enabling rapid prototyping but creating new risks. More outputs don't automatically mean better decisions—increased volume can obscure quality issues or amplify harmful patterns at scale. The "actions per minute" (APM) mindset from gaming illustrates this tension: _speed must be balanced against thoughtful evaluation_.

When systems affect people's wellbeing, faster iterative cycles demand more rigorous checkpoints, not fewer. Quick iteration is only valuable when paired with clear criteria for progress versus proliferation—a challenge organizations faced even before agentic workflows emerged.

Yet, using AI responsibly also means holding opposing ideas: transformative yet requiring skepticism, powerful yet prone to subtle failures, essential for some tasks yet actively harmful for others.

---

## Overview

### Purpose

This rubric helps design teams working in high-risk contexts decide when, how, and under what conditions to use generative AI tools. It's built for situations where design decisions can directly affect people's safety, access to information, privacy, or exposure to harm—such as designing tools for activists, journalists, human rights defenders, or communities under digital surveillance.

### Who This Is For

- UX researchers conducting research in high-risks contexts
- Solo designers and small design teams serving vulnerable populations
- Product teams building tools for high-censorship or high-surveillance environments
- Organizations committed to human-centered design that centers marginalized users' needs and safety

### Philosophy

Using AI well in high-risk contexts requires holding opposing ideas in mind:

- AI can be **transformative** yet must be approached with **skepticism**
- It's **powerful** for some tasks yet **prone to subtle failures** that can be hard to detect
- It's **essential** for capacity-building yet **actively harmful** when misapplied to safety-critical decisions

This rubric does not say "don't use AI." It says: **"Use AI intentionally, with clear guardrails, and never as a substitute for human judgment on matters of safety."**

#### Core Principle: Task-Based Assessment

Before using any AI tool on any task, ask yourself: **What is the actual value AI adds here, and what could go wrong?**

The rubric recommends using five sequential gates:

1. **Prerequisite Competencies**
2. **Task-Level Fit**
3. **Risk Assessment**
4. **Collaboration Mode & Oversight**
5. **Deployment Choice**

#### The Five-Gate Framework

Before using AI on any task, assess it through five sequential gates:

|**Gate**|**What It Assesses**|**Key Question**|
|---|---|---|
|**Gate 1: Prerequisite Competencies**|Do you have the foundational skills to use AI effectively and safely?|Can you write clear prompts, manage context, and understand when to use examples vs. not?|
|**Gate 2: Task-Level Fit**|Is this a task where AI actually adds value?|Does AI help with quantity, translation, or curation—or does it undermine learning and critical thinking?|
|**Gate 3: Risk Assessment**|What could go wrong, and how bad would it be?|Who owns this decision? What's the likelihood × severity of an AI error? How will we mitigate?|
|**Gate 4: Collaboration Mode**|How much control should humans maintain?|Should this be human-led with AI assisting (Centaur), or can it be more collaborative (Cyborg)? What oversight level is needed?|
|**Gate 5: Deployment Choice**|Where should the data be processed?|Is this sensitive enough to require local-only processing, or is cloud acceptable with proper anonymization?|

Each gate builds on the previous one. If you don't pass a gate, stop and either build the necessary competency, change your approach, or don't use AI for that task.

### What Makes This Rubric Different

Unlike general AI guidance, this rubric:

- **Prioritizes safety over efficiency**: Faster outputs mean nothing if they expose vulnerable users to harm
- **Emphasizes human accountability**: AI can assist, but a person must own every decision
- **Treats privacy as non-negotiable**: Explicit guidance on what data never touches AI, and when local models are required
- **Includes prompt design literacy**: Teaches _how_ to interact with AI effectively, not just _when_ to use it
- **Provides concrete frameworks**: GRWC, APEX, and ERA give you scaffolds for high-quality prompts
- **Embeds verification throughout**: Assumes AI will make plausible-sounding errors and builds in checkpoints to catch them

### How to Use This Rubric

1. **Start with Gate 1**: Build prompt design and context management skills on low-stakes tasks before using AI on real projects
2. **Work sequentially through gates**: Don't skip ahead—each gate depends on the previous one
3. **Document your decisions**: Use the tracking template to record what AI touched, how you verified it, and who approved it
4. **Treat this as a living document**: Test the rubric on real tasks, observe what works and what doesn't, and refine your team's approach over time
5. **Default to caution**: When in doubt, choose the more conservative path—err toward human-only processing, local models, and more review layers

### What You'll Find in This Rubric

- **Practical frameworks**: GRWC, APEX, and ERA for structuring prompts; decision matrices for choosing between them
- **Task-level guidance**: When AI is helpful vs. harmful, with specific examples for design research
- **Risk management tools**: NIST AI RMF applied to design contexts; likelihood × severity assessment
- **Privacy decision trees**: Cloud vs. local model selection based on data sensitivity
- **Verification checklists**: How to audit AI outputs for errors, bias, and safety issues
- **Real examples**: Before/after prompts, few-shot templates, and scenario-specific guidance

### A Note on Terminology

We use **"gates"** instead of "steps" or "filters" intentionally. A gate can stop you—and should, if conditions aren't met. This isn't a linear workflow where you always proceed; it's a safety framework where sometimes the right answer is "don't use AI here."

---

## Gate 1: Prerequisite Competencies — Prompt Design and Context Management

Before applying this rubric, understand that **how you interact with AI tools matters as much as when you use them**. Effective AI use in design research requires two foundational skills.

#### Prompt Design Literacy

Prompt engineering is the craft of structuring instructions to get better outputs from AI models [12][13]. The difference between a vague instruction and a well-crafted prompt can mean the gap between generic outputs and exactly what you need. Knowing how to prompt effectively isn't just a tech skill—it's a new kind of literacy for the AI age [14].

**Core principles**:

1. **Be explicit and specific**: Don't assume the model will infer what you want—state it directly [12]. Include task, context, desired format, tone, and constraints [13][15]. The more vague your instructions, the more vague the results [15].
    
    |**Less Effective**|**More Effective**|
    |---|---|
    |"Summarize this research"|"Summarize this usability research into 3 key themes, using plain language suitable for a non-technical stakeholder presentation. Focus on patterns that affect user safety."|
    |"Create a meal plan"|"Design a Mediterranean diet meal plan for pre-diabetic management. 1,800 calories daily, emphasis on low glycemic foods. List breakfast, lunch, dinner, and one snack with complete nutritional breakdowns." [12]|
    
2. **Explain why, not just what**: Explaining _why_ something matters helps AI understand your goals and deliver more targeted responses [12]. This is particularly effective with newer models that can reason about underlying objectives.
    
    |**Less Effective**|**More Effective**|
    |---|---|
    |"NEVER use bullet points"|"I prefer responses in natural paragraph form rather than bullet points because I find flowing prose easier to read and more conversational."|
    
3. **Provide examples when format matters**: One or two examples (one-shot/few-shot prompting) clarify subtle requirements better than long descriptions [12][15]. Modern models pay close attention to example patterns—ensure your examples align with behaviors you want to encourage.
    
    **When to use examples vs. not[3]:**
    
    |**Approach**|**When to Use**|**When NOT to Use**|**High-Risk Context Guidance**|
    |---|---|---|---|
    |**Few-Shot** (provide 1-3 examples)|You need specific tone, format, or ethical patterns that are hard to describe in words; working with organization-specific templates|Early ideation where you want fresh, unconstrained ideas; when past patterns might bias away from new solutions|**Always use for**: Consent forms, safety communications, participant recruitment, data anonymization patterns—never let AI improvise ethical norms|
    |**Zero-Shot** (no examples)|Broad brainstorming, generating diverse options, exploratory research where you don't yet know what "good" looks like|When output format or organizational voice is highly specific; when AI might misinterpret intent|Safe for: Idea generation with generic/fictional scenarios, early-stage feature brainstorming|
    
    `Here are two examples of how we've written consent language for research with at-risk populations:`
    
    `[Example 1: "Participation is completely voluntary. You may skip any question or stop at any time. We will not ask for your real name, location, or any identifying details. All responses are stored on encrypted, local servers—never cloud services."]`
    
    `[Example 2: "Your safety is our priority. This interview will not ask about specific security practices, real names, or organizational details. We're interested only in your experience using the tool's interface, not where or how you use it."]`
    
    `Now create consent language for our usability testing sessions, following the same emphasis on anonymity, voluntary participation, and explicit boundaries on sensitive topics.`
    
4. **Give permission to express uncertainty**: "If the data is insufficient to draw conclusions, say so rather than speculating" reduces hallucinations and increases reliability [12]. This simple addition makes responses more trustworthy.
    
5. **Structure complex requests**: Break multi-part tasks into clear steps. Use explicit section markers for complex inputs (e.g., separating background information from instructions). Consider prompt chaining—breaking complex tasks into smaller sequential steps with separate prompts [12][15].
    

---

### GRWC: A Structured Prompt Template

If remembering all of these principles at once feels hard, use the **GRWC framework[3]** as a checklist for high-stakes prompts:

- **G – Goal**: What outcome do you need? (The "what")
- **R – Return Format**: How should the response be structured? (Tables, lists, sections, word count)
- **W – Warnings**: What constraints, risks, or harms must be explicitly avoided? (**The safety component**)
- **C – Context**: What background information does the model need to do this well?

The **"W" (Warnings)** step is especially important in high-risk design work because it forces you to state safety constraints upfront (e.g., "Do not infer user locations," "Do not give security advice," "Avoid stereotypes about high-risk users").

### GRWC Before/After Examples

|**Scenario**|**Before GRWC (Vague)**|**After GRWC (Structured)**|
|---|---|---|
|**Research Synthesis**|"Summarize these interview notes"|**G**: "Identify the top 4 usability barriers in these interview notes that affect task completion."**R**: "Format as a table with columns: Barrier|
|**UI Copy Generation**|"Give me some email subject lines for our sale"|**G**: "Create three email subject lines for our flash sale to maximize open rates among environmentally-conscious millennials."**R**: "Format as a numbered list with each subject line followed by a brief explanation of the psychological trigger it uses."**W**: "Avoid spam trigger words. Keep each under 50 characters. Do not use clickbait tactics or misleading promises."**C**: "We're a sustainable clothing brand. The sale offers 30% off summer items for 48 hours only. Our audience values transparency and authenticity."|

### Additional Prompting Frameworks: ERA and APEX

Beyond GRWC, two additional frameworks can help you structure prompts for specific types of design research tasks:

---

### ERA Framework (Expectation, Role, Action)

Use ERA for **creative tasks** where you need AI to adopt specific expertise or perspective.

|**Component**|**What It Means**|**Design Research Example**|
|---|---|---|
|**E - Expectation**|Define the desired result you want to achieve|"I need a compelling case study demonstrating how our design process addresses safety considerations in high-risk contexts"|
|**R - Role**|Specify the role or expertise AI should assume|"Act as an experienced UX researcher specializing in participatory design with vulnerable populations"|
|**A - Action**|Clearly outline the actions you want AI to take|"Create a 500-word case study following the problem-solution-result structure. Include specific design decisions and their rationale. Use plain language suitable for a non-technical audience."|

**When to use ERA**: Perfect for creative writing tasks, developing educational materials, or when you need AI to adopt a specific professional lens to shape its output.

**ERA example for design research:**

`Expectation: I need workshop facilitation guidance that respects participants' safety and autonomy in a high-surveillance context.

Role: Act as an experienced participatory design facilitator who has worked extensively with human rights defenders and activists in repressive environments.

Action: Create a 3-part workshop outline for co-designing secure messaging features. For each section, include: (1) facilitation instructions, (2) safety considerations, and (3) sample prompts to use with participants. Keep language accessible and trauma-informed.`

---

### APEX Framework (Action, Purpose, Expectation)

Use APEX for **analytical tasks** where context and objectives matter more than role-playing.

|**Component**|**What It Means**|**Design Research Example**|
|---|---|---|
|**A - Action**|Clearly define the specific task to be performed|"Analyze 12 usability test session notes for patterns in task failure points"|
|**P - Purpose**|Articulate the underlying goal behind the task|"To identify the top 3 interface improvements that would reduce user errors during account setup"|
|**E - Expectation**|Describe the desired outcome or deliverable|"Create a prioritized list showing: Issue|

**When to use APEX**: Ideal for research synthesis, data analysis, prioritization tasks, or when the "why this matters" context significantly shapes what good output looks like.

**APEX example for design research:**

`Action: Synthesize findings from 8 expert interviews about secure communication tool design patterns.

Purpose: To build a preliminary framework of design principles that can guide our feature roadmap for users in high-censorship environments.

Expectation: Produce a structured document with:

- 5-7 design principles (each 1-2 sentences)
- Supporting evidence from interviews (anonymized, 2-3 quotes per principle)
- Open questions or tensions that emerged Format as a table for easy reference.`

---

### Framework Selection: GRWC vs. APEX vs. ERA

Choose your framework based on task type and what you need to emphasize:

|**Task Type**|**Recommended Framework**|**Why This Framework Works**|
|---|---|---|
|**Safety-sensitive generation** (consent forms, participant communications, anything involving vulnerable populations)|**GRWC**|Explicit "Warnings" component forces you to state constraints and harms to avoid upfront|
|**Research synthesis & analysis** (coding themes, identifying patterns, prioritizing findings)|**APEX**|"Purpose" component clarifies why the analysis matters and what decisions depend on it|
|**Creative/educational content** (case studies, workshop guides, training materials)|**ERA**|"Role" component helps AI adopt appropriate expertise and perspective|
|**High-stakes work with complex constraints**|**GRWC**|Most comprehensive; includes both context AND explicit safety constraints|
|**Quick analytical tasks**|**APEX**|Streamlined for goal-driven analysis without extra role-playing|

**For high-risk design contexts**: Default to **GRWC** when safety is involved, **APEX** for analytical research work, and **ERA** for educational/creative outputs that benefit from a specific professional lens.

**Pro tip**: You can combine elements—for instance, use APEX's structure but add a "Warnings" component if your analytical task touches sensitive data.

---

### For High-Risk Contexts Specifically

**Always specify sensitivity constraints upfront**: "This involves [vulnerable population]. Do not generate content that could [specific harm]."

**Request explicit reasoning with gap-checking**: "Think step-by-step before answering" helps you audit the AI's logic for unsafe assumptions. Add an explicit gap-check such as: "First, list what you _don't_ know about this context and any assumptions you are making, then reason step-by-step before answering." This makes it easier to spot where the model is guessing.

**Chain-of-thought example:**

|**Basic Prompt**|**Chain-of-Thought Version**|
|---|---|
|"What's the best way to onboard new users to this security tool?"|"Walk me through your reasoning step-by-step:1. First, list what you DON'T know about this user population and what you're assuming.2. Identify the key user goals for security tool onboarding.3. Consider barriers specific to first-time security tool users in high-risk contexts.4. Recommend an onboarding flow.Explain your logic at each step."|

**Why this matters**: You can spot where AI makes incorrect assumptions (e.g., "users can easily contact support"—not true under surveillance) and correct course before accepting recommendations.

**Pre-fill or constrain outputs when precision matters**: For structured data extraction, start the response format yourself (API) or be explicit about output-only requirements.

**Include calibrated confidence requests**: Ask the model to indicate how confident it is and why.

---

### Specifying Output Formats for Easier Verification

Structured outputs are much easier to audit for safety and correctness than freeform prose. When prompting, specify:

|**When You Need...**|**Request This Format**|**Example Prompt Fragment**|
|---|---|---|
|**Systematic comparison**|Table with clear columns|"Format as a table comparing the 3 approaches across: Effort Required|
|**Sequential steps**|Numbered list in order|"Provide as a numbered list of steps, in chronological order. Each step should be actionable and include who is responsible."|
|**Evidence-based claims**|Quotes or citations inline|"Support each theme with 1-2 anonymized user quotes in [brackets]. If evidence is thin, note that explicitly."|
|**Categorized findings**|Sections with headers|"Organize under these headers: **Usability Issues**, **Feature Requests**, **Safety Concerns**, **Open Questions**"|
|**Quick reference**|Constrained paragraphs|"Summarize in 3 paragraphs, each 50 words maximum. Use plain language suitable for non-technical stakeholders."|
|**Multiple options with rationale**|Bullet list with sub-bullets|"List 5 options. For each, include a sub-bullet explaining: (a) the tradeoff and (b) who this works best for"|

**For high-risk contexts**: Prefer tables and clearly headed sections when synthesizing research so that reviewers can quickly see where claims come from and challenge them if needed.

#### Context Management Awareness

Context engineering—managing what information enters the model's limited attention budget—is as important as prompt design [17][18]. Models don't "remember" between sessions; every interaction starts fresh unless you actively manage what goes in. As Andrej Karpathy (ex-OpenAI) describes it: _context engineering is "the delicate art and science of filling the context window with just the right information"_ [19].

**Key concepts**:

1. **Context window limits**: Every model has a maximum number of tokens (words/pieces) it can process at once. This includes your prompt, any documents you provide, conversation history, and the response [19][20]. The context window is the model's "working memory."
2. **More context ≠ better results**: Research consistently shows that as context grows, models struggle to use all the information effectively [17][19][20]. Performance _degrades_, not improves, with excessive context. At 32k tokens, 11 out of 12 tested models dropped below 50% of their short-context performance [19]. The goal is the _smallest possible set of high-signal tokens_ that maximize desired outcomes [17].
3. **Attention is a finite budget**: LLMs have an "attention budget" that gets stretched thin as context grows. Every new token depletes this budget, increasing the need to carefully curate what's available to the model [17]. Like humans with limited working memory, LLMs lose focus when overloaded.
4. **Recency and position matter**: Information at the beginning and end of context tends to be weighted more heavily. Structure critical information accordingly [12][17].
5. **Session management for long tasks**: For extended work, actively manage what stays in context:
    - **Compaction**: Summarize conversation contents when nearing context limits; reinitiate with the summary [17].
    - **Structured note-taking**: Have the agent write notes persisted outside the context window, pulled back in when needed [17].
    - **Clear tool outputs**: Once a tool has been called, the raw result may no longer need to be in context [17].
6. **Local vs. cloud context implications**:
    - **Cloud models**: Context sent to external servers; privacy depends on provider policies. Larger context windows, better performance.
    - **Local models**: Context stays on your machine, but often smaller context windows and lower capability. May require more aggressive context management and clearer prompting.

**Practical context hygiene for design research**:

|Practice|Why It Matters|
|---|---|
|**Strip irrelevant data before input**|Reduces noise; improves focus on what matters; protects privacy|
|**Anonymize early, not late**|Prevents accidental exposure; keeps context clean|
|**Summarize rather than dump**|Respects attention budget; improves output quality|
|**Use reference pointers, not full documents**|For large corpora, point to sections rather than pasting everything; let the model retrieve just-in-time [17]|
|**Reset context for new tasks**|Prevents cross-contamination between research projects|
|**Document what context you provided**|Essential for accountability and reproducibility|

#### Why This Matters for the Rubric

Without prompt design and context management skills:

- You'll get lower-quality AI outputs even on appropriate tasks
- You'll struggle to catch AI errors because you can't audit the interaction
- You may inadvertently expose sensitive information through poor context hygiene
- You can't use local LLMs safely—they demand tighter prompting and closer output review than cloud models, so without AI literacy you can't compensate for their weaker defaults

**Minimum competency checklist before using AI in high-risk design work**:

- [ ] Can write prompts that specify task, context, format, and constraints
- [ ] Understands why explaining intent improves outputs
- [ ] Knows how to use examples effectively (one-shot/few-shot)
- [ ] Understands context window limits and their performance implications
- [ ] Can manage context across multi-turn interactions (summarization, clearing)
- [ ] Recognizes when to reset/clear context for privacy or performance
- [ ] Can adapt prompting strategies between cloud and local models

**Building these skills**: Start with low-stakes practice before using AI on high-risk work. Experiment, observe failure modes, and iterate. Recommended resources:

- Anthropic's prompt engineering guide [12]
- Lakera's comprehensive prompt engineering guide [13]
- Anthropic's context engineering guidance [17]
- CodeSignal's prompt engineering best practices [15]

---

## Gate 2: Task-Level Fit — When AI Adds Value

#### ✅ Use AI For These Tasks[1]

|Use Case|Why It Works|Example in Design Research *|Guardrails|
|---|---|---|---|
|**Quantity / Idea Generation**|You need many options fast; quality of best idea depends on quantity of candidates|Generate 50+ variations of onboarding copy, feedback survey questions, or wireframe layout alternatives|Use generic/fictional user contexts; never use real user data to generate scenarios|
|**Expert-Driven Assessment**|You are skilled enough to spot errors quickly|Designer reviews AI-generated heuristic critiques, usability issue categories, or interaction patterns|Requires sufficient UX expertise; if you can't evaluate quality, don't use this way|
|**Translation Between Frames**|Converting one representation into another; complexity scaling for different audiences|Turning technical usability findings into stakeholder summaries, research synthesis into workshop materials, or raw notes into structured documentation|Always have a human review for accuracy and cultural appropriateness before external sharing|
|**Format Conversion**|Restructuring data without changing meaning (e.g., notes → table, interview themes → CSV, bullets → prose)|Organizing workshop outputs, converting qualitative data into structured formats, reformatting reference documents|Strip identifiers from source data first; use local LLMs if data is sensitive; human verifies the output makes sense|
|**Momentum & Unblocking**|Generating alternatives when stuck; breaking through writer's block or decision paralysis|"Give me 30 ways to phrase this research question" or "Generate 10 alternative ways to structure this feedback loop"|Use for drafts only; final language reviewed by humans; doesn't replace thinking through the problem|
|**Variance & Curation**|You need many variations and will select/edit the best ones; AI as raw material, not final answer|"Give me 15 radically different ways to visualize this data pattern" or "Generate 5 alternative research participant recruitment strategies"|Designer curates and adapts; AI output is never used as-is for high-stakes decisions|
|**Simulated Perspectives**|Getting a first-pass view of how different (generic) audiences might interpret something|"How would someone unfamiliar with VPNs interpret this interface?" or "What questions might a skeptical stakeholder ask about this research method?"|**Never** simulate at-risk personas (e.g., "an activist," "someone under surveillance"); use generic audience types only|
|**Second Opinion on Analysis**|Cross-checking your logic or interpretation on anonymized/aggregated data|"I've coded these themes—do you see a different pattern?" or "I prioritized feedback by severity; does that ranking make sense?"|Use only fully anonymized or aggregated data; human makes final decision|
|**Administrative Ritual Work**|Tasks with low consequences that consume time and attention (e.g., formatting, boilerplate docs)|Meeting agendas, report templates, documentation structure, email summaries|Confirm the task actually needs doing; don't automate things that _should_ require human judgment (e.g., consent language, ethical sign-offs)|

Note*: _These examples assume use of a Multimodal Model, LLM, or Diffusion Model attached to a RAG system (i.e. "Projects", "Custom GPTs", or "Spaces", etc.) or crafted system prompts to help enable the process whenever necessary._

---

#### ❌ Do NOT Use AI For These Tasks[1]

|Scenario|Why It's Risky|What to Do Instead|
|---|---|---|
|**Learning that you need to own**|Shortcutting learning undermines your long-term judgment and decision-making (ie. distilling design decisions)|Do the reading and thinking yourself; use AI as a _companion_ to ask questions and get clarifying examples, but do the core work (can be aided by Open Notebook or NotebookLM)|
|**Very high accuracy required**|AI hallucinations are plausible-sounding; people "fall asleep at the wheel" and don't scrutinize|Human drafting, expert peer review, external fact-checking; accept only lower accuracy tolerances for AI-assisted work|
|**You don't understand AI's failure modes**|AI doesn't fail like humans—it can confidently give bad advice, flatten nuance, remove/misunderstand semantics and coherence, or default to low-risk/Western assumptions|Build fluency through low-stakes practice first; explicitly discuss and document AI errors as a team learning exercise|
|**The struggle is the point**|Deep understanding of user constraints, empathy, ethical trade-offs—these require the cognitive work of wrestling (e.g. thematic analysis)|Do the hard human work; AI can help _around_ it (organizing notes, generating prompts) but not _replace_ it|
|**AI is simply bad at the task**|Some tasks require skills where AI has inherent weaknesses (statistical distributions/precise counting, fine-grained legal language, compliance reporting, predicting real-world behavior of specific populations)|Test AI on low-stakes versions first; share findings with peers; prefer human effort or hybrid approaches|

---

## Gate 3: Risk Assessment — NIST AI RMF

Now for any task you've decided to use AI for work through the NIST framework [2]:

#### GOVERN: Who Is Responsible?

- **Ownership**: Who is accountable for design decisions shaped by AI? (Not "AI decided it"—a _person_ owns it.)
- **Authority**: Who can approve or veto AI-influenced outputs?
- **Escalation**: When does an AI-suggested change need human review before implementation?

**Example checkpoint**: "If this AI-influenced research insight is wrong and we act on it, who explains that error to stakeholders?"

#### MAP: Where Is AI Being Used, and What Are the Risks?

Create a simple inventory, like the following:

|Design Phase / Task|AI Tool Proposed|Risk Level (Low/Medium/High)|Why?|Mitigation|
|---|---|---|---|---|
|Research synthesis|Claude|Low|Summarizing anonymized themes; human expertise validates|Human researcher reviews for accuracy and cultural nuance|
|Usability testing|Local LLM|Low|Generating test scenarios (synthetic users); no real data processed|Designer verifies scenarios are realistic; validation through real user feedback|
|Threat modeling|❌ None|High|Requires deep contextual expertise; AI can produce plausible but dangerously wrong advice|Human-only; expert external review|
|UI copy variants|Claude|Medium|Quantity generation is useful; but copy affects safety messaging|Designer selects final version; UX researcher validates with real users before launch|

**For high-risk contexts, default to: High caution on anything touching safety, threat models, or user behavior patterns.**

#### MEASURE: Likelihood × Severity

For medium and high-risk uses, estimate:

- **Likelihood**: How probable is an AI error in this task? (e.g., "Medium—Claude sometimes misses cultural context")
- **Severity**: If AI gets it wrong, how bad is the impact? (e.g., "High—wrong safety advice could expose users to harm")
- **Result**: Likelihood × Severity = Risk Score

**High-risk contexts**: If severity is high (impacts user safety, access, or privacy), keep AI use to low-likelihood tasks only, or don't use AI.

#### MANAGE: Mitigation Strategies

Define how you'll reduce risk:

- **Data handling**: What information never goes into AI? Where is data processed (cloud vs. local)? How is it anonymized?
- **Human oversight**: In-the-loop (human approves before action)? On-the-loop (human monitors)? Never out-of-the-loop.
- **Validation**: How will you verify AI output with real research, user feedback, or expert review?
- **Documentation**: Who reviewed this? When? What did they check for?

**Example**: "Claude generates 20 UI copy variants for accessibility messaging. Designer selects 5 candidates. UX researcher tests with real users. Final copy approved by accessibility expert."

---

## Gate 4: Collaboration Mode & Oversight Level

#### Centaur vs. Cyborg: Who's in Control?

Two distinct ways of working with AI [6]:

#### Centaur Mode (Recommended for High-Risk Contexts)

- **Human conducts; AI assists**. Clear division of labor.
- Human defines problem → delegates specific tasks to AI → verifies output → makes final decision.
- Example: "I'll structure the research plan. I'll ask Claude to generate interview question variants. I'll select and refine the final questions."
- **Why for high-risk work**: Maintains human agency and accountability; reduces risk of subtle errors propagating.

#### Cyborg Mode (Use Only for Low-Risk, Iterative Work)

- **AI and human deeply intertwined**; co-driving with shared control.
- Rapid back-and-forth; both contribute to developing ideas.
- Example: "Claude and I are brainstorming UI patterns together; I refine as we go."
- **Why risky for high-risk contexts**: Hard to track where responsibility lies; errors can compound; less suited to decision documentation.

**For high-risk design contexts, default to Centaur mode.**

#### Oversight Postures: In/On/Out-of-the-Loop [7]

|Level|Description|When to Use|When NOT to Use|
|---|---|---|---|
|**In-the-Loop**|Human approves every AI action or recommendation before it executes. Full human control.|Anything touching user safety, threat models, security practices, consent protocols, or high-stakes design decisions|Administrative tasks, routine documentation|
|**On-the-Loop**|Human monitors AI work in real-time and can intervene. AI has some autonomy within bounds.|Usability testing plan drafting, feedback loop iteration, user research synthesis|Safety-critical work; decisions affecting user privacy or access|
|**Out-of-the-Loop**|AI operates autonomously; human reviews only periodically or after deployment.|❌ **Never appropriate for high-risk contexts.** Use only for truly low-stakes tasks (formatting, boilerplate).|Anywhere user harm, privacy, or safety is possible|

**Default for high-risk design**: In-the-loop for safety-critical work; on-the-loop for research synthesis; never out-of-the-loop.

---

## Gate 5: Proprietary Cloud vs. Local LLMs — Data, Privacy, and Accuracy Trade-offs

Now there is a critical decision: where does your data go, and what are the implications? There is want here for some exploration of the politics of model selection (e.g. should I use Mistral instead of Qwen or Chat GPT because it is not backed by authoritarian regimes with little to no regard for privacy ). In the case of Gemini, its worth noting that just because your documents are stored in Google Drive/Workspace, doesn't mean Gemini has access and has been (already) trained on that data--less Gemini be rationalized as the default.

#### Proprietary Cloud Models (Claude, GPT-4, Gemini)

**Data Flow**: Your prompt and context sent to Anthropic/OpenAI/Google servers, processed, response returned.

|Advantage|Disadvantage|High-Risk Context Implications|
|---|---|---|
|Best performance, reasoning, and output quality|Data sent to third-party servers; depends on their privacy policies [9]|Not suitable for real user data, threat models, or sensitive operational details|
|Largest knowledge base; best at complex reasoning|Company may use data for model training (varies by policy/contract)|Check data processing agreements carefully|
|Fastest iteration and feedback|No guarantee what happens after processing|Encrypted in transit but not on external servers|
|Larger context windows; better at long tasks||**Acceptable for**: Anonymized research summaries, generic questions, framework development|

**Privacy Rule for Cloud LLMs**: Never send real identifiers, threat models, specific user behavior patterns, or operational security practices to cloud LLMs.

---

#### Local LLMs (Ollama, LM Studio, Open Web UI, AnythingLLM, etc.)[10]

**Data Flow**: Model runs on your machine or local server; no external calls; data stays under your control.

|Advantage|Disadvantage|High-Risk Context Implications|
|---|---|---|
|**Data stays local**; no privacy risk from external servers|Lower performance; smaller models, less nuanced reasoning|Suitable for initial processing of sensitive data before anonymization|
|Zero external dependencies; offline-capable|Slower; requires local compute resources|Good for templating, structure generation, initial synthesis|
|Full control over what data touches the model|Harder to iterate and refine; less sophisticated outputs|**Still requires human validation**; local ≠ automatically accurate or safe|
|Smaller context windows typically|Requires more careful prompting to compensate for lower capability|May need to break tasks into smaller pieces|
|||**Acceptable for**: Raw interview synthesis, initial theme identification, data structuring before human review|

**Accuracy/Validation Rule for Local LLMs**: Local models trade privacy for accuracy--the model will only be as good as your GPU, or lack thereof. So even with local processing, human expert review is _essential_. **Key: never assume "local" means "correct."**

---

### Choosing Between Cloud Models for Design Research[3]

When you _are_ using a cloud model, choose based on task characteristics, not hype or brand loyalty:

|**Decision Factor**|**Question to Ask Yourself**|**Implication for Model Choice**|
|---|---|---|
|**Document length**|Will I process long transcripts (10k+ words), multi-hour interviews, or short prompts?|**Longer documents**: Favor models with strong long-context performance (e.g., extended context windows, stable reasoning over many tokens). **Shorter tasks**: Most frontier models are fine.|
|**Reasoning depth vs. generation speed**|Do I need step-by-step logical analysis, complex trade-off assessment, or just quick content generation?|**Deep reasoning**: Prefer models designed for thoughtful analysis (e.g., models with extended thinking modes). **Quick generation**: Standard conversational models work well.|
|**Multimodal needs**|Am I analyzing images/screenshots alongside text (e.g., UI mockups, user flows with annotations)?|**Yes**: Use image-capable models, but **only with heavily anonymized visual assets**. Never upload real user screenshots, traces, or sensitive UI states. **No**: Text-only models are safer and often sufficient.|
|**Data sensitivity (even if anonymized)**|If this text were leaked as-is, could it still harm someone? Does it contain cultural/political context that could identify communities?|**High sensitivity**: Reconsider cloud entirely; use local models or human-only processing. **Medium**: Use cloud only with aggressive anonymization + contractual data protections. **Low**: Cloud appropriate with standard anonymization.|

**The specific model (Claude, GPT-4.x, Gemini, etc.) matters less than**:

- How well you've **anonymized and minimized** the data before input.
- Whether the model can handle the **length and reasoning complexity** of your task.
- Whether you maintain **in-the-loop human review** for anything safety-relevant.

**Default for high-risk design research**: Models like Claude or GPT-4 typically offer the best balance of long-document handling, nuanced reasoning, and reasonable privacy policies—but proper anonymization and human review are non-negotiable regardless of which cloud model you choose.

---

### Decision Framework: Cloud vs. Local

`Is the data sensitive (real user details, threat models, operational security practices)? ├─ Yes → Use local LLM (or don't use AI) └─ No → Cloud model acceptable if needed for quality

Do you need high-accuracy output that you can't fully verify yourself? ├─ Yes → Cloud model (Claude, GPT-4) + human expert review └─ No → Local LLM is sufficient if appropriate

Is speed/iteration important, and can you afford cloud costs? ├─ Yes → Cloud model └─ No → Local LLM or human-only approach

Can the output affect user safety or access to information? ├─ Yes → Prefer local LLM or human-only; if cloud, in-the-loop human review mandatory └─ No → Either model works; choose based on quality needs`

**Potential default flow for high-risk research contexts**: Local LLM for initial processing → Cloud model for refinement (with anonymized data) → Human expert review before any user-facing use.

---

### Critical Thinking Check: Am I Actually Verifying?

Recent research shows AI affects _how_ we think, not just what we produce:

|**Risk**|**What It Looks Like**|**How to Avoid It**|
|---|---|---|
|**Falling asleep at the wheel**|Accepting AI output because it's polished and confident-sounding|Actively question every output: "Is this true? How do I know? What's missing?"|
|**Over-confidence in plausible-sounding errors**|AI hallucinations sound right; we don't scrutinize|Verify key facts against source material; ask a skeptical peer to review|
|**Loss of critical friction**|Getting answers too easily reduces cognitive engagement; facts don't stick|Embrace some struggle; do the thinking work yourself; use AI as a _companion_, not a replacement|
|**Confidence cascade**|Higher confidence in AI → less scrutiny → harder to catch errors|Explicitly note: "This came from AI; I need to verify it more carefully."|

**Add this to your process**: For every AI-generated output used in design decisions, ask:

1. What could this output be _wrong_ about?
2. How would I know if it's wrong?
3. Who (human expert) needs to verify this before it affects user experience?

---

## Putting It Together

### A Quick Decision Flow

`Decision: Should I use AI for this task?

Step 1: Competency Check Do I have basic prompt design and context management skills? (Can I use GRWC? Do I know when to use few-shot vs. zero-shot?) ├─ No → Build skills on low-stakes tasks first └─ Yes ↓

Step 2: Task-Level Fit Is this a task where AI demonstrably adds value? (quantity, translation, curation, etc.) ├─ No → Don't use AI └─ Yes ↓

Step 3: Risk Assessment (NIST) Map: Where is AI used? What data touches it? Measure: Likelihood of error × Severity of impact? ├─ High severity (safety, access, privacy) → Very careful. Proceed only if low-likelihood error ├─ Medium severity → On-the-loop oversight required └─ Low severity → Proceed with standard guardrails ↓

Step 4: Collaboration Mode Do I have sufficient expertise to verify outputs (Centaur mode)? ├─ No → Don't use AI; skill-build first └─ Yes → In-the-loop (safety) or On-the-loop (research) ↓

Step 5: Data & Model Choice Is my data sensitive (identifiers, threat models, user behavior)? ├─ Yes → Local LLM or human-only └─ No → Cloud model OK if you need quality → Choose based on: document length, reasoning needs, multimodal requirements ↓

Step 6: Verification Plan How will I validate this output before it affects design? ├─ No plan → Add one before using AI └─ Plan in place → Proceed; document your verification process`

---

### Documentation: Tracking AI Influence

For every significant AI-influenced design decision, document:

- **Task**: What did you ask AI to do?
- **Tool & Model**: Which tool (Claude, local LLM, etc.)? Proprietary or local?
- **Prompt Quality**: Did you provide clear task, context, format, and constraints (e.g., using GRWC)?
- **Context Provided**: What data went in? Was it anonymized? How much context?
- **Oversight Level**: In/on/out-of-loop? Who reviewed?
- **Verification**: How did you verify the output? Who validated it?
- **Final Decision**: What did you actually use? What did you modify or reject?
- **Outcome**: (If known later) Did this work well? Any surprises?

**Why**: Accountability. If something goes wrong, you can explain the decision process. If something works well, you learn what AI is good for in your context.

---

### Core Values Checklist

Before deploying any AI-influenced design output in a high-risk context:

- [ ] Real users (or trusted proxies from the community) have validated the core claims, not just AI-generated variations
- [ ] Safety-critical decisions are human-made, informed by AI but not determined by it
- [ ] Threat models and operational security practices are human-expert-driven; AI is not involved
- [ ] Privacy and data handling are intentional; no sensitive data sent to cloud unless contractually protected
- [ ] Accountability is clear; someone owns every AI-influenced decision
- [ ] I can explain _why_ I used AI for this task, not just "it was faster"
- [ ] Vulnerable users' perspectives are preserved; AI has not flattened nuance or edge cases
- [ ] The work is documented so future team members understand how AI shaped the design
- [ ] I used appropriate prompting techniques to get quality outputs (GRWC, chain-of-thought, appropriate examples)
- [ ] I managed context appropriately (not overloaded, properly anonymized, reset between projects)

---

### References

[1] Mollick, E. "15 Times to Use AI (and 5 Not To)." _One Useful Thing_, 2024. [2] NIST. "Artificial Intelligence Risk Management Framework (AI RMF 1.0)." [_nvlpubs.nist.gov_](http://nvlpubs.nist.gov/), 2022. [3] Mindstream by HubSpot Media. "AI Decoded: Your Pocket Guide to Models, Prompts & Must-Try GPTs," 2025 [4] - removed [5] - removed [6] "Strategic Insights: Centaur vs. Cyborg." [_haverin.substack.com_](http://haverin.substack.com/), 2025. [7] "The Human-AI Agents Partnership: In-, On-, or Out-of-the-Loop?" [_lumenova.ai_](http://lumenova.ai/), 2025.

[8] - removed [9] EDPB. "AI Privacy Risks & Mitigations – Large Language Models (LLMs)." [_edpb.europa.eu_](http://edpb.europa.eu/), 2025. [10] Local LLM models: Ollama, LM Studio, Open Web UI documentation, 2025. [11] Microsoft Research. "The Impact of Generative AI on Critical Thinking." [_microsoft.com/research_](http://microsoft.com/research), 2025. [12] "Best practices for prompt engineering." [_claude.com/blog_](http://claude.com/blog), 2025. [13] "The Ultimate Guide to Prompt Engineering in 2025." _Lakera_, 2025. [14] Haentjens, F. "Learning in the Age of AI: Knowledge Workers Need to Become Prompt Literate." _LinkedIn_, 2025. [15] "Prompt Engineering Best Practices 2025." _CodeSignal_, 2025. [16] "Advanced Prompt Engineering Techniques for 2025." _r/PromptEngineering_, 2025. [17] "Effective context engineering for AI agents." _Anthropic_, 2025. [18] "Beyond Prompts: Why Context Management significantly improves AI Performance." [_useai.substack.com_](http://useai.substack.com/), 2025. [19] "LLM Context Management: How to Improve Performance and Lower Costs." _16x.engineer_, 2025. [20] "Understanding Context Window for AI Performance & Use Cases." _Qodo_, 2025.

---