---
title: "On custody"
description: "What 'custody' actually means when we talk about cryptographic wallets, and why most interfaces obscure it."
date: 2026-03-12
draft: false
tags: ["cryptography", "design", "ux"]
---

The word *custody* has been doing a lot of work in product copy for the
last few years, and almost none of it accurately. It is a legal term
borrowed from finance, used loosely to mean anything from "we hold your
private keys in a database" to "we sign transactions on your behalf" to
"you have a twelve-word phrase and you're on your own."

This essay is an attempt to disaggregate the term, and to argue that
honest interfaces should disaggregate it too.