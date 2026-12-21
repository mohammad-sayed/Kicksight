# Kicksight

Football team app where coaches publish squad decisions once and players see what changed and how it affects their role.

## The problem

In many amateur teams, squad decisions travel through group chats. A player learns whether to turn up, but often still has to ask:

- What role should I prepare for?
- What changed since the coach posted the squad?
- Why did we practice that movement, and what does it mean for me on match day?

The idea behind this project is that a coach can communicate a decision once, and each player can see what changed and what is expected of them. Whether that holds up in practice is something the project aims to find out, not something it assumes.

## What this project is

This is a learning-first portfolio project. The goals, in order of priority:

1. **Engineering depth.** Android performance work (profiling, benchmarking, baseline profiles, memory leak detection) and thorough testing (unit, screenshot, instrumentation, and end-to-end). Then a Kotlin backend that closes the loop with the app, then other clients.
2. **A public, honest portfolio.** Decisions, specs, test results, and measurements are kept in the repository so the work can be judged on evidence.
3. **Real use by one team.** A small pilot with a single amateur team, to report real observations.
4. **Enjoyment.** Football is the motivation, and the scope is kept small enough to stay fun.

## How it is built

**Spec-first, with [GitHub Spec Kit](https://github.com/github/spec-kit).** Each feature starts as a written specification, then a plan and tasks, before any implementation. The specs stay in the repository as part of the record.

**AI-assisted delivery.** Implementation is largely carried out by coding agents, steered by a single developer who owns the design decisions, reviews the output, interprets test and profiling results, and approves releases. Agent instructions live in [`AGENTS.md`](AGENTS.md).

**Pure native clients.** Each client is built with its platform's own tools. There is no shared Kotlin Multiplatform module. Clients and backend will agree on a shared API contract instead.

**One repository per part.** This repository holds the product story: idea, plan, specs, branding and design. Each client and the backend live in their own repository with a `Kicksight-` prefix, so each has a clean history.

## Project parts

Each part's README has its current status.

| Part | Where |
|---|---|
| Players' Android app | [Kicksight-players-android](https://github.com/mohammad-sayed/kicksight-players-android) |
| Backend | To be added later |
| Coaches' web app | To be added later |
| iOS app | To be added later |
| Design | [`Design/`](Design/README.md) |

Spec Kit configuration and templates live in `.specify/`.

## Data and privacy

All data in this repository, including screenshots and test fixtures, is fictional. No real player names, contact details, or photos are stored here, and no secrets are committed.

## Copyright

Copyright (c) 2026 Mohammad Sayed. All rights reserved. You are welcome to read this repository, but please do not use, copy or modify its contents without written permission.
