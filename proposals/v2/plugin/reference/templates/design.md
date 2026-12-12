<!-- Template of a Design document (Nanofactory V2): the document of an issue of kind Design, in no project
     (frame.md, The pool). Title: "Design: <what it frames>". It frames what the end user, a person or an agent,
     sees and does, so that an agent cannot deliver something off target. How it is built goes in a Spec.
     Under one page. Agreed = the owner moved its issue to Done, with no [OPEN] left. -->
## Brief

- Goal: the outcome, in one sentence.
- Surface: what a person sees and does, in one sentence.
- Must: the lines the result must keep, one per line.
- Must not: what would make the result off target, one per line.

## Surface

Each command with its flags and output, each screen and state, each file others read, each message: one concrete example of each. An example, never prose about it.

## Behaviour

Three to five cases, `When <situation>, then <result>`, one of them a failure. Each can become a test.

## Off target

- Acceptable: one example of a result that is fine, even if not the one imagined.
- Unacceptable: one example of a result that misses, even if it passes the cases above.

## Out of scope

What belongs to later work.

## Open questions

`[OPEN: question]`, one per line, with what it blocks. Empty when agreed.

## Details

- Assumptions: each one with how to undo it
- Sources: the chat, document or page it comes from, and the date
- Decided by: NF-9 (decisions it applies, if any)
