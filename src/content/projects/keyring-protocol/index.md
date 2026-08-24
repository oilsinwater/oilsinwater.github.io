---
title: "Keyring — A protocol for portable identity"
description: "Designing the surface of a key-management protocol that lets users move their cryptographic identity between apps without surrendering custody. Research, identity model, and component library."
date: 2026-04-08
draft: false
demoURL: "https://keyring.example"
repoURL: "https://github.com/oilsinwater/keyring"
---

A research-grade design system for an identity protocol. The work
includes the mental model, the trust boundary sketches, and a small
component library for builders embedding the protocol in their apps.

The interesting problem here is the seam between *the user understands
what they own* and *the user understands what they're trusting the
counterparty with*. Most key-management interfaces solve one and obscure
the other.