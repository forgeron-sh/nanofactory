# Writing the reference

How the files of this reference are written. They are read by agents at every step, so each word costs context; they are also the rules agents follow, so a shorter text must never say a different thing. These rules bind every change to `plugin/reference/` and to the skills.

## The rules

1. Write full sentences, in plain English.
2. Write one rule per line or table row; a paragraph holds at most one rule and its condition.
3. Use a table when three or more items share the same attributes.
4. Write the rule in the present tense, as what is done or what holds, imperative where it is an instruction.
5. Name each label, status, field, template, identifier and section exactly, in backticks where it is a value; never paraphrase one (`nf-audit` and the scripts read them).
6. Write no history: no decision tags such as `(NF-111)`, no "since 0.x", "formerly", "no longer", "which replaced". `plugin/CHANGELOG.md` holds the history of a release, and the Linear decision behind a rule holds its why.
7. Add a "Why" line only when the rule cannot be applied right without it: one line, never a worked example.
8. State each rule once, in the file of its subject; elsewhere, point to it (`work.md`, Findings) instead of restating it.
9. Use symbols (`=`, `→`, `≤`) only inside tables and lists; in prose, write full sentences. Why: telegraphic writing saves words but creates scope ambiguities a reader resolves the wrong way.
10. Keep the name of every file and section other files cite; before renaming one, find its references in `plugin/`, and `scripts/reference-links` must still pass.

## Checking a rewrite

1. Before rewording a text, list its rules, one per line, from the current text.
2. After rewording, check each listed rule against the new text: missing, and also an added fact, a changed order, a widened or narrowed scope, a dropped qualifier or exception.
3. Then have a fresh reader check it: a headless session with no tools, given only the new text, answers questions whose answers the old text gives; or, given both texts, lists each rule of the old one that is missing, weakened or changed in the new one.
4. Fix every drift found, and run the check again until it finds none.
5. A rewrite changes no rule. A contradiction found while rewriting is asked of the owner, and the rewrite applies the owner's answer.

## The shape of the files

- `core.md` holds what every skill needs; each topic file holds the rules of one subject.
- A topic that two sides read (the author and the reviewer of a review, the audit of a ticket and of a team, working a ticket and making it ready) is split by side, or each side's skill names only the sections it reads.
- A skill's step names the files and sections it reads; it never restates a rule.
