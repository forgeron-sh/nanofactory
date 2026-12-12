<!-- Template of a Spec document (Nanofactory V2): the document of an issue of kind Spec, in no project
     (frame.md, The pool). Title: "Spec: <what it builds>". How it is built where code and tests do not decide.
     A delivery heavy in data may move Contract into its own Spec titled "Contract: ...". Under two pages. -->
## Brief

- Goal: what this structure makes possible, in one sentence.
- Structure: components and boundaries, in one sentence.
- Must: conventions and boundaries the code must keep, one per line.
- Must not: what must not depend on what, what must not be touched, one per line.

## Structure

Components and their boundaries, data and its owner, dependencies (with their exact versions and licences), conventions followed. A small diagram or a list, not an essay.

## Contract

The shapes others rely on: data structures, API and tool schemas, file and message formats, error cases. Exact, with one example each.

## Out of scope

What this spec does not decide.

## Open questions

`[OPEN: question]`, one per line. Empty when agreed.

## Details

- Assumptions: each one with how to undo it
- Decided by: NF-9 (decisions it applies, if any)
