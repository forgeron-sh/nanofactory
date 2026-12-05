+++
id = "DEC-0003"
title = "Repositories keep their existing decision and mission numbers when they move to Nanofactory"
status = "accepted"
kind = "process"
date = "2026-12-05"
supersedes = []
superseded_by = ""
+++

## Context

Codebase is at MIS-0093, Minifactory at MIS-0010, Stackforge at D-166. Commits, reports and notes refer to these numbers.

## Decision

Each repository keeps its numbers; counters continue from the highest existing number. Stackforge's `D-nnn` become `DEC-0nnn` with the same number, and each file names its old id.

Accepted by the owner on 2026-12-05.

## Options set aside

- Start again from 0001: breaks every existing reference.

## Consequences

A future import into Minifactory must set its counters from the imported numbers, or renumber; this is a mission on the Minifactory side.
