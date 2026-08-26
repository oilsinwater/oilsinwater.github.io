---
title: "Human-Centered Threat Modeling"
description: "Beyond the UI: Threat modeling for Bitpart activists."
date: 2024-12-01
repoURL: "https://github.com/throneless-tech/bitpart"
draft: false
---

## Overview

Bitpart is a secure mass communications platform for activists and human rights defenders using Signal (expanding to WhatsApp and other platforms). This case study shows how human-centered threat modeling—combining disaster game workshops, personas non-grata, and socio-technical vulnerability mapping—revealed that threats to secure tools aren't purely technical. They're human, organizational, and existential.

---

## Introduction: Security Before Crisis

Security work often begins after something breaks. A vulnerability is discovered. A tool fails. A person is harmed. Teams scramble to respond.

But what if you could get ahead of threats *before* they materialize?

Between September and December 2024, Superbloom conducted threat modeling and risk assessment for Bitpart, working closely with the Throneless team. This wasn't a traditional security audit—checking boxes against a threat matrix. It was something different: an exploration of what could go wrong across human, technical, and organizational dimensions.

The core insight: **Threats aren't just technical. They're socio-technical. They span from the UI to user environments to the stress and capacity of the people building and maintaining the tool itself.**

For a platform serving activists under government surveillance, people facing arrest, journalists in occupied territories—this distinction is the difference between a tool that protects and a tool that puts people in danger.

---

## The Design Problems We Were Solving

### Problem 1: Moving from Reactive to Proactive Security

Most development teams encounter threat modeling as a response. Something goes wrong. Or a security professional gets involved late and says, "Here's what we should have thought about."

But for tools serving high-risk users, reactivity is existential risk. By the time you discover a vulnerability, activists using your tool might be exposed, arrested, or harmed.

The challenge: How do you help a team think holistically about threats *before* crisis hits? How do you surface not just technical attacks, but cascading failures, social engineering, the places where people under stress make mistakes?

### Problem 2: Centering Humans in Security Design

Most threat models start with systems and attackers. "What could a nation-state do to breach our infrastructure?" "What are the OWASP top 10?" These are necessary questions.

But they're incomplete for high-risk communities. Activists face socio-technical threats:
- Device seizure (physical threat that makes encryption irrelevant)
- Organizational targeting (spear-phishing campaigns against your network, not your infrastructure)
- Cognitive overload (security best practices fail when you're exhausted, threatened, or operating under surveillance)
- Social engineering (reputation attacks, infiltration, trust exploitation)

These threats don't appear in traditional threat models. They're human. Organizational. Contextual.

The challenge: How do you design secure software grounded in empathy for real user contexts, not just technical threat models?

### Problem 3: Connecting Security to Sustainability

Here's a threat most security frameworks ignore: What happens if the project dies?

For Bitpart, heavy reliance on Signal infrastructure, small development team, volunteer contributor base—the tool's viability is itself a security property. If Throneless runs out of funding, if the one developer maintaining the project burns out, if Signal changes its API policy, Bitpart becomes unsafe because it becomes unmaintained.

For open source projects serving high-risk communities, sustainability threats *are* security threats.

The challenge: How do you map the relationship between project viability and user safety?

---

## Our Approach: Anxiety Games and Holistic Threat Mapping

We designed an approach that moved across three dimensions: **user stress, system vulnerabilities, and organizational capacity**.

### What We Did

**1. Anxiety Games (Disaster Workshops)**

We invited the Throneless team into a series of facilitated workshops we call "anxiety games" or "disaster scenarios." The framing: *Imagine it's two years from now. Something has gone seriously wrong. What happened?*

The structure was deliberate. We gave prompts designed to surface real, likely threats rather than panic-driven catastrophizing. We were careful: people naturally gravitate toward either "it can't happen" or "everything is doomed." We steered toward grounded, plausible scenarios.

What emerged: admins under arrest still holding live data. Users whose devices are seized with Bitpart still logged in. Network failures during coordinated protests. Support teams so overwhelmed they stop following security procedures.

These weren't theoretical. They were grounded in how activists actually work.

**2. Personas Non-Grata**

From the anxiety games output, we developed "personas non-grata"—detailed threat actor profiles. Not abstract attackers ("state-sponsored adversary"), but realistic, specific ones:

- The infiltrator (person who joins a group to gather intelligence)
- The burned operator (compromised admin who doesn't know it)
- The forensic investigator (law enforcement recovering deleted data)
- The platform dependence failure (Signal changing policy or blocking Bitpart)

Each persona had motivations, capabilities, and tactics. They weren't hypothetical—they were based on documented cases and workshop scenarios.

**3. Vulnerability Chain Mapping**

Once we understood likely threats, we mapped conversational flows, data flows, and user journeys through that threat lens. Where could a threat actor exploit? Where would the system cascade failure?

For example: an admin gets arrested. Their device is in police custody. Bitpart still holds encrypted data. The encryption is strong—but the admin's laptop password is simple (they've been typing it 50 times a day for months). Police cracks it. Now they have the database. The encryption there is also strong. But what if an admin was added as a database admin? What if that admin's credentials were poorly managed?

We traced these chains across the system: technical, yes, but also human (Does the team have training? Do they follow procedures under stress?) and organizational (Is there backup admin? Is there a succession plan?).

**4. Contributor Mapping and Sustainability Assessment**

We created journey maps of the contributor experience. How does someone become a maintainer? What knowledge do they hold? What happens if they leave? This revealed critical vulnerabilities: Bitpart's security was entirely dependent on a few key people. If any of them burned out, stepped back, or were arrested, the project became unsustainable.

---

## What We Discovered: Five Critical Insights

### Insight 1: The Admin as Critical Vulnerability

Admins hold the highest privilege. They manage users, configure security settings, send system updates, manage the infrastructure. In traditional threat models, this is "by design"—someone has to be trusted.

But the anxiety games revealed something more troubling: admins operating Bitpart *are* activists themselves. They face the same threats as their users:
- Device seizure (police raid their home)
- Malware (spyware targeting activists)
- Organizational targeting (social engineering, infiltration of their group)
- Burnout and cognitive overload (coordinating security for hundreds of people while under constant threat)

And when admins are under stress, security practices fail. They skip confirmation steps. They use simple passwords. They share credentials. They don't follow update procedures.

**Insight:** Traditional "admin training" misses the reality. You can't train someone out of the threat they're facing. Instead, platforms must implement controls that work *even when people are stressed, exhausted, or under direct threat*. Nudges instead of instructions. Automated safeguards instead of manual procedures. If the system requires perfect behavior from admins, the system will fail.

### Insight 2: Security-Usability Isn't a Tradeoff—It's an Implementation Choice

Early in Bitpart's design, there was tension: Signal's API has significant limitations. It doesn't support buttons, rich formatting, or graphical UIs. This forced Bitpart into a text-command interface: type "/start" to begin, "/broadcast" to send.

A traditional security perspective says: "Text commands are less usable. They require memorization. Users will make mistakes. But they're more secure because they don't expose the interface to the same attack surface as buttons do."

This framing treats security and usability as opposed.

But it's not true. Through the anxiety games and conversational flow analysis, we found something different: typed commands *can* be just as usable as buttons—if the system provides progressive disclosure, clear error messages, and confirmation steps that don't fatigue users.

For example: instead of requiring users to type "/broadcast targets:network01 message:..." (memorization-heavy), Bitpart could guide them through a conversation: "Send to network01?" "Type yes to confirm." Usable *and* secure.

**Insight:** The tension between robust security and accessibility is a design problem to solve, not an excuse to choose one at the expense of the other.

### Insight 3: Data Opacity Prevents Informed Consent

We asked a simple question in the threat modeling: *Can a user answer this question: "What happens to my data if my device is seized?"*

The answer: No. Bitpart's documentation didn't clearly explain data retention, deletion policies, who can access what, what persists on different devices.

For activists considering whether to use Bitpart, this is a trust problem. You can't consent to risk you don't understand. High-risk users *need* to understand precisely what data Bitpart keeps, for how long, under what circumstances it's accessible to law enforcement.

This isn't a legal checkbox ("We comply with GDPR"). It's a foundation for trust. Communities under threat need to answer: *Is it safe to send my real information through this tool?* Without clear data transparency, they can't.

**Insight:** Data opacity isn't a privacy policy problem. It's a threat modeling failure. Users can't assess whether to use a tool if they don't understand what happens to their data.

### Insight 4: Dependency Vulnerabilities Are Existential

Bitpart is built on Signal. Signal's API is controlled by Signal's team, hosted on Signal's infrastructure. If Signal changes its policy, blocks Bitpart's access, or is taken offline, Bitpart stops working. Instantly.

A traditional dependency management approach says: "Use a major, well-maintained platform. It reduces your risk."

But for a tool serving activists in countries where Signal is already blocked, dependency on Signal is itself a threat. If an autocratic government blocks Signal, every Bitpart instance in that country becomes useless overnight.

The anxiety games surfaced this vividly: *It's next year. Signal has been blocked in three countries. Your users can't access Bitpart anymore. Now what?*

**Insight:** For tools serving high-risk communities, technical redundancy isn't optional hardening—it's fundamental architecture. Build with the assumption that your primary platform could disappear.

### Insight 5: Feature Integration Expands Attack Surface Geometrically

In conversations with the Bitpart team, we learned about planned features: VPN distribution, eSIM provisioning, secure device configuration backups. These are *useful* features—they address real needs in high-risk contexts.

But they're not isolated features. Each one is a new attack surface. VPN distribution means managing credentials. eSIM provisioning means managing carrier relationships. Backup configurations mean storing sensitive device setup information.

Each integration multiplies the ways the system can fail. A QR code exploit (documented in Ukraine) becomes a Bitpart exploit if QR codes are used for setup. A VPN provider breach becomes a Bitpart breach if VPN access is mediated through Bitpart.

**Insight:** Feature expansion in security tools has compounding risk. Every new feature should be threat-modeled independently and in combination with existing features. The question isn't "Is this feature useful?" It's "Can we secure this feature *and* maintain security across the whole system?"*

---

## From Threat Identification to Admin Prototyping

Once we'd identified the core threats through anxiety games and personas non-grata, the next phase was critical: **translating those threats into design decisions**. This is where theory becomes practice, where insights become interfaces.

We focused on the admin interface—the control center where all the risks converge. Admins make decisions about data retention, authentication, user access. If admins aren't supported by smart design, all the threat modeling in the world doesn't matter.

### The Compliance and Security Tension

Early in prototyping, a core tension surfaced: admins need to follow best practices in security and data protection (GDPR, CCPA compliance, consent protocols), but the tools and requirements can't be so burdensome that admins under threat simply ignore them or work around them.

Traditional compliance approaches say: "Check these boxes. Fill out these forms. Follow this process." This works for organizations with legal teams and dedicated compliance staff. It fails for grassroots organizations running Bitpart with a part-time tech person.

So we reframed it: **How can Bitpart make compliance effortless?** Not by reducing requirements, but by designing systems that guide admins toward secure, compliant behavior without requiring expertise or exhausting cognitive capacity.

### Using Threat Findings to Inform Prototypes

We took the specific vulnerabilities from anxiety games and built prototypes that addressed them:

**Session Timeout Problem** (from the "admin arrested" scenario)
- Anxiety games revealed: if an admin is arrested with a laptop still logged in, attackers get full platform access.
- Prototype solution: configurable auto-logout (15-30 minutes for sensitive functions, max 8-12 hours regardless of activity), with progressive warnings and a "panic button" for immediate remote logout across all devices.
- This wasn't security theater—it was designed around the *realistic scenario we'd gamed out*.

**Data Transparency Problem** (from the "user consent" scenarios)
- Anxiety games revealed: users couldn't answer "What happens to my data if my device is seized?" because documentation was unclear.
- Prototype solution: at every point in a conversation flow where data is collected, show the user: what's being collected, why, where it's stored, who can access it, how long it's kept, how they can delete it. Plain language. Progressive disclosure (don't overwhelm with all info at once).
- We distinguished Bitpart-managed data (which Bitpart controls) from Signal-managed data (which it doesn't). Crucial distinction for users assessing risk.

**Admin Privilege Escalation Problem** (from the "infiltration" scenarios)
- Anxiety games revealed: if an infiltrator becomes an admin, they have full access. How do you invite people safely?
- Prototype solution: multi-factor authentication beyond single-method (invitation codes, magic links, PINs, session renewal), progressive disclosure of admin functions (not all admins see all controls immediately), audit trails of admin actions.
- This was informed by the "personas non-grata" we'd developed—the infiltrator scenario directly shaped MFA requirements.

**Credential Sharing Problem** (from the "overworked admin" scenarios)
- Anxiety games revealed: when admins are stressed and overworked, they share passwords via insecure channels (text, email) to help each other. This creates vulnerability.
- Prototype solution: session management tools that don't require credential sharing, invitation flows that create time-limited access codes, clear documentation of how to manage multi-admin scenarios.
- By making shared credential use unnecessary, we reduced the pressure admin teams face.

### Sourcing Best Practices

Throughout the prototyping, we didn't invent from first principles. We sourced and adapted best practices from:

**Chatbot Design:** How do platforms like customer service bots handle consent and opt-out? We adapted their progressive disclosure patterns to Bitpart's security context.

**Banking and Financial Services:** How do password-protected systems handle session security and unusual access patterns? We looked at fraud detection systems (which use similar logic to threat detection).

**Human Rights Tools:** How have other tools in the space (Signal, Tor, SecureDrop) handled similar problems? We reviewed their documentation, design decisions, and learned from both their successes and failures.

**Accessibility Standards:** How do WCAG and inclusive design frameworks approach complex information? We borrowed progressive disclosure and clear language principles for compliance documentation.

**Activist Community Practices:** What do experienced activists already do to stay safe? We interviewed admins in the field, documented their workarounds, and designed features that scaled their smart practices into the platform itself.

The key: we didn't treat compliance as bureaucratic burden. We treated it as a design problem to solve for real people under real constraints.

### Scaffolding Best Practices

A core principle from the design research was "scaffold best practices"—make it nearly impossible to use Bitpart *without* following secure, compliant processes. Don't require willpower. Require nothing.

In the prototypes, this looked like:

- **Templates for consent messages:** Admins can't opt out of collecting consent; they can only choose from templates designed by experts and activists together. This ensures consent is actually informed.
- **Mandatory data transparency flows:** Before an admin can collect user data, they specify retention policy, access controls, and deletion procedures. Only then does the form validate.
- **Security defaults:** Disappearing messages on by default. Session timeout on by default. Kill switches on by default. Admins have to *deliberately choose* less secure options, which creates friction that makes them think.
- **Guided incident response:** If we detect unusual login patterns, the admin sees a prompt: "We noticed something unusual. Review your sessions? Log out everything?" This makes incident response a guided process, not something only experts can execute.

The principle: don't lecture about security. Design systems where secure behavior is the path of least resistance.

---

## Outcomes and Impact

The threat modeling delivered concrete outputs:

**1. Comprehensive Vulnerability Assessment**
A detailed map of interconnected risks: admin privilege escalation, data retention failures, platform dependency risks, contributor sustainability threats.

**2. Admin Interface Prototypes**
High-fidelity prototypes for admin dashboards, authentication flows, session management, and incident response tools—all designed with the specific threats and admin constraints we'd identified.

**3. Compliance Framework**
Clear requirements and scaffold systems for GDPR, CCPA, consent protocols, and data transparency—designed to be burden-free, not burdensome.

**4. Contributor Journey Maps and Governance**
Documentation of how someone becomes a maintainer, what knowledge they need, succession planning to address key person risk.

**5. Data Transparency Framework**
Clear documentation of what data Bitpart retains, when it's deleted, who can access it—so users can make informed decisions.

**6. Best Practices Sourcebook**
A guide to where each design decision came from—what threat triggered it, what best practice informed it, how it was tested with users. This becomes documentation for future contributors and for communicating with users.

**7. Threat Literacy**
Most importantly: the Throneless team and future contributors now have shared understanding of the threat landscape. They've gamed it out. They've imagined the hard scenarios. They've prototyped responses. They're equipped to make proactive security decisions, and they have design tools that make secure decisions the easy decisions.

---

## Key Takeaways for Your Project

### Lesson 1: Play the Disaster Game Early

Before you build the defenses, explore the threats. Use structured scenarios. Invite the whole team. Imagine failure states. This costs time upfront but saves you from discovering critical vulnerabilities after deployment.

### Lesson 2: Security Extends Beyond Your Software

Threat models that focus only on code and infrastructure miss the threats that actually harm people:
- User environments (device seizure, arrest, malware targeting)
- Admin capacity (burnout, cognitive overload, stress)
- Organizational viability (contributor retention, funding, key person risk)

Map all three dimensions.

### Lesson 3: Empathy Isn't Optional in Security Work

Threat models built on empathy—understanding real user contexts, real stress, real organizational capacity—surface threats that generic security frameworks miss. Talk to the people using your tool. Understand their threats. Then design with that understanding embedded.

---

## Appendix: Key References

- Anxiety games workshop notes and outputs
- Personas non-grata profiles
- Conversational flow vulnerability analysis
- Data flow and journey mapping documentation
- Contributor journey maps
- Threat assessment final report
- Recommended readings on socio-technical security, disaster game methodology, and threat modeling in activist contexts
