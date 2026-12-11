<!-- Template of a design document: "Design: <what it frames>", a document of the drive it frames (a delivery's project,
     an initiative, or a ticket). It frames the expected result before or after the work starts, so that an agent does not
     deliver something off target: the surface (what a person sees and does) and the structure (how it is built).
     It may be written in a chat and attached afterwards (designs.md, Attaching a design afterwards).
     Only the Brief is injected into the coder and the reviewer: keep it to 15 lines or fewer, and complete without the rest.
     Agreed means the owner set Status to agreed and Open questions is empty. A decision that disagrees with it wins. -->
## Brief

- Goal: the outcome, in one sentence.
- Surface: what a person sees and does, in one sentence.
- Structure: the shape of the build (components, boundaries, data), in one sentence.
- Must: the lines the result must keep, one per line.
- Must not: what would make the result off target, one per line.

## Surface

What the result looks like and how it behaves: the commands with their flags and output, the screens and states, the files others read, with one example of each. A sketch or an example, never prose about it.

## Structure

How it is built where the tests and the code do not decide it: components and their boundaries, data and its owner, dependencies, conventions it follows, what it must not touch.

## Out of scope

What belongs to later work.

## Open questions

One line each, with the ticket or decision that carries it. Empty when the document is agreed.

## Sources

- Chat or document, URL or path, date read.

## Details

- Status: draft (draft or agreed)
- Attached to: P-FOR-3 (the delivery, ticket or initiative it frames)
- Origin: Claude chat, 2026-12-11 (where it was written, if outside Linear)
- Decided by: FOR-3 (the decisions it applies or must not contradict, if any)
