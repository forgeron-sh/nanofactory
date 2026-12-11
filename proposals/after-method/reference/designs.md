# Design documents

A **design document** frames the result a delivery or a ticket is expected to give, so that an agent does not deliver something off target. It is a Linear document titled `Design: <what it frames>`, from `templates/design.md`. It holds the surface (what a person sees and does) and the structure (how it is built).

## What it is and is not

- A decision (`decide.md`) is one choice with its options; a design document is the shape of the result, and may cite decisions.
- An accepted decision wins over a design document that disagrees with it (`core.md`, Principles, 5).
- A design document holds no ticket and no implementation steps (`core.md`, Writing and sizing the work, Principles for every level, 3).
- It is never a file in git (`core.md`, Principles, 10).

## Where it lives and how it is attached

- Its drive is the level it frames: a delivery's project, an initiative, or a ticket (`records.md`, Drives). A design for a delivery lives in the delivery's project.
- A design is **attached** by the `Designs:` line of the `## Details` of the delivery or ticket it frames: titles of design documents, separated by commas (`Designs: Design: Sign-in flow`).
- A ticket without a `Designs:` line is framed by the `Designs:` line of its delivery. A ticket's own line adds to the delivery's, never replaces it.
- Its `Details` carry `Attached to:`, the identifier of the level it frames.
- Its `Status` is `draft` or `agreed`. Only the owner sets `agreed` (`core.md`, Owner-only moves), and only with `Open questions` empty.

## The gate

- A `Feature` delivery whose `Design:` line says `document` meets its design gate when every document of its `Designs:` line is `agreed` (`design-gate.md`, The Design line).
- A draft design frames the work but does not open the gate.

## What the coder and the reviewer see

- The coder reads, at **Read**, the `Designs:` line of the ticket and of its delivery, and the **Design attached** comments of the ticket, then runs `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/design-brief brief <file>` on each document. The script prints its `Brief` and its `Out of scope`.
- The coder reads `Surface` or `Structure` in full only for the part that touches the ticket's `Scope`.
- The reviewer reads the same output, and reports any change that breaks a `Must` or a `Must not` as a finding (`reviewer.md`).
- The brief is the only part injected by default: it stays at 15 lines or fewer.

## Attaching a design afterwards

A design written in a chat, or a Linear document made elsewhere, is attached to existing work in four moves, none of them a ticket:

1. Make the document in the drive of the level it frames, from `templates/design.md`, its content kept as written and its `Brief` written if missing. A document that already exists in another drive is copied, every link pointed to the copy, then the original archived (`records.md`, Drives).
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/design-brief check <file>`; fix what it reports.
3. Add the title to the `Designs:` line of the delivery or ticket. For a ticket that is `In Progress`, `In Review`, `Human` or `Problem`, whose description only the owner edits, comment **Design attached** on it instead.
4. Read back the record, and tell the owner the title, its `Status`, and what the coder will now read.

A ticket is made only when the owner asks for one: a `Task` of the `Design` milestone that cites the document as its deliverable.
