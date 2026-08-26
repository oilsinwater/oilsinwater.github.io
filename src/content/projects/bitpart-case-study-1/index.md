---
title: "Designing Bitpart: Use Case Diagrams"
description: "How Use Case Diagrams grounded a Signal chatbot in real-world risk."
date: 2024-09-01
repoURL: "https://github.com/throneless-tech/bitpart"
draft: false
---

## Overview

Bitpart is a secure mass-communications chatbot platform built on Signal for activists, journalists, and human rights organizations. This case study shows how, in the absence of any UI, UML-style use case diagrams—grounded in qualitative research—helped clarify core functionality, align personas with flows, and prioritize features for high-risk users.

---

## Context: Designing a Chatbot Without a UI

Between March and September of 2024, Superbloom worked with Throneless to design Bitpart, a Signal-first platform for secure mass communications. The stakes were immediate and serious: activists, journalists, and human rights defenders in high-risk contexts depend on tools that don't expose them to harm. The starting point offered no traditional guidance—there was no user interface, just an intended tech stack and a handful of client-defined use cases (broadcast messaging, digital security support, group management).

We were designing in the dark, literally. No dashboard. No CLI mockups. No buttons. Just questions: *What does this system need to do? For whom? Under what threats?*

This constraint forced an essential realization: we couldn't proceed the way most projects do. We couldn't sketch screens first and work backward to logic. We had to start with the system itself—what it actually does for real users under real pressure. And we had to ground that system thinking in the messy, uneven realities of activists and human rights organizations under threat.

The cautionary tales were always present: tools deployed during the Arab Spring that put people in danger because teams hadn't centered safety from day one. Tools built by engineers who assumed use cases that didn't reflect how people actually worked. We couldn't repeat those mistakes. We had to balance safety, security, privacy, and usability *from the very first design decision*.

---

## The Design Problem: Visualizing Functionality Without Screens

Three core problems emerged:

**First:** How do you visualize and communicate core system functionality when there's no agreement on whether there will be a dashboard, CLI-only setup, or any graphical interface at all? Traditional design tools (wireframes, user flows) assume a UI. We didn't have one.

**Second:** How do you understand user–system interactions at a level detailed enough to surface essential functionality, system boundaries, and emergent threats for both admin users (who manage the platform) and end users (who receive messages)? This required moving beyond "happy path" thinking into complexity: What happens when an admin is arrested mid-operation? What happens when a user's device is seized with Bitpart still logged in?

**Third:** How do you avoid launching a high-risk tool without fully understanding the harms it might expose users to across different threat landscapes? We needed a method that centered vulnerability early, not as a post-hoc security audit.

---

## Research: Grounding the System in Real Users

We started with qualitative research. 28 remote interviews across activists, journalists, support organizations, and tool builders. Expert interviews. Background research on secure tools and conversational design patterns. We listened for tensions, contradictions, and moments where tools failed people.

What emerged was a landscape of competing demands:

- **Security–usability tradeoffs:** Users wanted strong protection, but not at the cost of tools so complex they're abandoned under pressure.
- **Information overload and burnout:** Activists receive dozens of messages daily. How do you build a system that informs without overwhelming?
- **Phones as critical vulnerabilities:** A phone is a security tool *and* a target. How do you design around device seizure, malware, spyware?
- **Trust and reputation as gatekeepers:** In underground networks, trust is currency. How do you design a system where reputation signals work?
- **Uneven digital security knowledge:** Some users are sophisticated. Others are new to encrypted tools. How do you serve both?
- **Platform constraints:** Signal's API has limitations. WhatsApp's too. We had to design knowing what wasn't possible.

From this research, five context-specific personas emerged—anchors that became real to the design team. Not abstract "personas." Real people the team had interviewed. Their names. Their jobs. Their fears. Their daily contradictions.

---

## The Turning Point: Reclaiming Use Case Diagrams

Here's where most design teams would skip to wireframes. We did something else: we used UML-style use case diagrams.

This might sound like a step backward—use case diagrams feel formal, technical, even antiquated in an age of design systems and journey maps. But that's exactly why they worked.

Most use case diagrams are purely technical artifacts: boxes and stick figures drawn by engineers to document system logic. They're treated as throwaway sketches, precursors to "real" design work.

We inverted that. Rather than use case diagrams *for* developers, we created use case diagrams *with* research. We grounded every element in the realities we'd heard:

- **Actors** weren't abstract roles. They were personas. The activist using Bitpart to coordinate protests. The support org admin managing a distributed network. The Bitpart system itself (a key realization—the chatbot is an actor within the system boundary, with its own constraints and behaviors).
- **Preconditions** captured context: What has to be true before someone can broadcast? Before an admin can manage group membership? What threats exist *before* the use case even starts?
- **Main flows** reflected how people actually work, not idealized processes.
- **Alternate flows** modeled what happens when things go wrong: network failure, device seizure, social engineering.
- **Postconditions** weren't just technical outcomes. They were about safety: Was the user exposed? Did data persist when it shouldn't?

Use case diagrams, grounded this way, became something radical: a bridge between research insights and system architecture. They made human context visible in technical design.

---

## How We Used Use Case Diagrams

We defined three foundational use cases, with sub-cases and dependencies:

**1. Secure Broadcast Messaging** (base use case)
- Actors: Admin user, end users
- Preconditions: Admin authenticated and authorized; end users subscribed to distribution list
- Main flow: Admin sends message → Bitpart receives → Signal delivers to all subscribers → delivery confirmation logged
- Alternate flows: Network failure, device offline, user blocked by Signal, admin device compromised mid-send
- Postconditions: Message delivered or failed state logged; no residual data on Bitpart servers

**2. Automated Help Desk / Tiplines** (base use case, extends broadcast)
- Actors: End users, support responders, admin
- Preconditions: Help desk configured; user can send messages to Bitpart
- Main flow: User sends question → Bitpart routes to support responder → responder replies → response delivered to user
- Alternate flows: User identity needs protection, responder under surveillance, support team overwhelmed
- Postconditions: User identity protected; support team has tools to manage load without burning out

**3. Group / Channel Management** (extends broadcast)
- Actors: Admin, group moderators, group members
- Preconditions: Groups configured; members invited
- Main flow: Admin invites user → user joins → updates go to group → moderator manages membership
- Alternate flows: Infiltration (bad actor joins), device seizure mid-management, member needs to exit safely
- Postconditions: Group state consistent; exit paths don't expose inactive members

What made these diagrams powerful wasn't complexity. It was that they forced alignment. Every person in the room—Superbloom, Throneless, the client—had to agree on what a "secure broadcast" actually meant. On what could go wrong. On what the system needed to protect.

The diagrams also revealed dependencies: broadcast was the foundation. Everything else built on it. If broadcast wasn't bulletproof, nothing else mattered.

---

## From Use Cases to Conversation Flows and User Stories

Once actors and flows were clear, movement into conversational design became confident. We already knew:
- What the user's goal was (send a message, join a group, report a problem)
- What had to happen in the system for it to be safe
- Where friction was necessary and where it was harmful

From use cases, we mapped Signal conversational flows. What do you type to a chatbot to broadcast? What responses does it give? When does it ask for confirmation? When does it refuse?

These weren't arbitrary. They flowed from the use case diagrams.

For example: the broadcast use case showed that admins sometimes send under pressure or surveillance. The conversational flow therefore built in a confirmation step—"You're about to send to 2,847 people. Cancel?" But not so much friction that people skip safety checks when stressed.

User stories followed naturally. Not "As an admin, I want to send a message" (too vague). Instead: "As an activist admin coordinating a protest, I need to broadcast to my network in under 60 seconds, even on a slow connection, without my device state betraying my location." That's a user story grounded in research, in use cases, in real threat.

Design principles emerged from the same well: "Assume the worst." "Transparently minimize harm." "Balance simplicity and friction." "Scaffold best practices." These weren't decorative—they came from the use case analysis.

---

## Outcomes: Focused Scope, Clear Priorities

By September, the scope was clear: three base use cases. Everything else was secondary.

This mattered. The original list had been longer, vaguer. Clients always want more features. Teams always want to build more. Use case diagrams made scope concrete. They showed what was foundational and what wasn't—what the system *had* to do first to be safe, and what could wait.

The team could now talk to funders, to partners, to contributors with clarity: "Here's what Bitpart does. Here's why it's safe to start with this. Here's what comes next."

More importantly: they had alignment. Superbloom, Throneless, the client, and the activist networks who would eventually use Bitpart—everyone had shared understanding of what the system needed to do.

---

## Lessons for Other Teams

**Lesson 1: Use case diagrams are an underused early-stage design tool**, especially when there's no UI yet. For backend-heavy systems, conversational interfaces, and platforms serving complex user bases, they're not throwaway artifacts—they're decision-making tools.

**Lesson 2: Ground use case diagrams in qualitative research and personas.** This transforms them from technical documentation into shared language. Make them human. Make them real.

**Lesson 3: Explicitly model actors, system boundaries, and dependencies when designing for high-risk users** whose threat landscapes are complex. The threats aren't hypothetical. Model them as alternate flows.

**Lesson 4: Use case diagrams make scope visible.** This is harder than it sounds. Teams resist clarity on what *not* to build. Diagrams make that conversation unavoidable.

**One reflection:** Looking back, we'd explicitly treat the Bitpart system itself as an actor earlier. And as Bitpart expands to WhatsApp and other platforms, this approach should scale—different platforms become different actor environments with different constraints, all mapped through use cases.

---

## Appendix: Key References

- Bitpart background research report (2024)
- Five context-specific persona profiles
- Base use case diagrams (broadcast, help desk, group management)
- Signal conversational flow documentation
- Design principles framework
- Interview data (anonymized, with consent)
