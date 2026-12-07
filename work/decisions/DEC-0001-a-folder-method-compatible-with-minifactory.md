+++
id = "DEC-0001"
title = "Work is organised with a folder-only method that keeps the Minifactory model's identifiers, fields and states"
status = "superseded"
kind = "process"
date = "2026-12-05"
supersedes = []
superseded_by = "DEC-0007"
amended_by = ["DEC-0005", "DEC-0006"]
+++

## Context

Codebase, Minifactory and Stackforge each run a different variant of an older method, and Minifactory, which should run the work, is not finished. The study in `docs/analysis.md` shows what worked and what cost time.

## Decision

The three repositories use Nanofactory: a `work/` folder (decisions, initiatives, missions, spikes, inbox, log), the method of `.nanofactory/METHOD.md`, two checklists and five skills. No CLI. Decisions and missions keep the identifiers (`DEC-nnnn`, `MIS-nnnn`), field names and states of `crates/minifactory-model`. One agent runs a mission end to end; the repository's check in CI is the only gate.

Accepted by the owner on 2026-12-05.

## Options set aside

- Wait for Minifactory: blocks the three repositories for an unknown time.
- Keep each repository's current method: three variants to maintain, and the costs listed in `docs/analysis.md` §3.
- GitHub issues as the tracker (Stackforge's declared model): it was never used, and it ties the work to one host.

## Consequences

The method is installed by a Codebase layer (DEC-0004). Initiatives and spikes have no counterpart in the Minifactory model yet; their import needs a mission there.
