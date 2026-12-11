---
name: nf-research
description: Run one piece of research and record it as a `Research:` document in Linear (Nanofactory method). Use for any research, whatever the subject - find a method that works, find software that works, compare options, survey a field, watch a topic. One procedure, a plan of five lines, a sourced report with a legend.
---

# Research

One category, one procedure. A benchmark, a survey, a tool hunt and a method hunt are all research; only the question changes. Needs measuring by running code: `nf-bench` or `nf-spike`.

Inputs: the question, and what it feeds (a delivery, a decision, a pitch, or nothing yet). Read `${CLAUDE_PLUGIN_ROOT}/reference/decide.md`, Research: studies, spikes and benches, and use `${CLAUDE_PLUGIN_ROOT}/reference/templates/research.md` for the document; the plan below goes in its `Question` section.

## 1. Plan (five lines, written before searching)

1. **Question**: one sentence. The decision or action the answer serves.
2. **Done when**: what the answer must contain (a ranked shortlist, a yes or no, a method with steps). Without it the research never ends.
3. **Scope**: in, out, dates covered, languages. Effort: simple fact = 1 searcher and about 10 calls; comparison = 3 to 5 in parallel; wide survey = more, each with a distinct slice.
4. **Source order**: official (docs, specs, code, vendor engineering posts) > measured by third parties (papers, benchmarks with a method) > practitioner reports > marketing and aggregators. Name the authoritative sources to open first.
5. **Known first**: search the team's `Research:` documents; build on them.

## 2. Search

1. Start wide with short queries, read what exists, then narrow.
2. Parallel searchers, one per slice. Each gets: objective, output format (claim, URL, date, grade), sources to use, and its boundary, so that two do not do the same work.
3. Open the primary source for every claim that matters; a summary of a summary does not count. If a page comes back empty, truncated or as a stub, retry another form of the same page (a `.md` or raw variant, the docs index, the repository) before falling back to secondary sources, and say which page could not be read.

## 3. Verify

1. Grade each claim: **official** (primary source read), **third-party** (independent, method visible), **inferred** (your reasoning from either; say from what).
2. A claim with one weak source, or sources that disagree, is reported as such with both. Never fill a gap with a plausible guess.
3. Check dates: a source older than the thing it describes changes is stale.

## 4. Report (the `Research:` document)

Order: **answer first** (the recommendation or finding in five lines, with confidence), **findings** (each claim with its grade and link), **disagreements and gaps**, **what I would test** (the cheapest experiment that would settle each inferred claim that matters; hand to `nf-spike`), **sources** with the date read. Legend at the top: `[O]` official, `[T]` third-party, `[I]` inferred. Set `Kind`, `Checked`, `Feeds`.

## 5. Quality checklist

- [ ] The report answers the question of the plan, in the form `Done when` asked.
- [ ] Every figure and every claim of fact has a link and a grade.
- [ ] Each recommendation rests on `[O]` or `[T]`, or says it is `[I]`.
- [ ] Disagreements and gaps are listed, not smoothed.
- [ ] "What I would test" names a command or an experiment, not a wish.
- [ ] No source is a content farm or an unsourced aggregator.
- [ ] A reader who knows nothing of the thread understands it.
