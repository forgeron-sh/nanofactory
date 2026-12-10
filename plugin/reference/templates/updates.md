<!-- Templates of the updates of a project (a delivery) and of an initiative (METHOD.md section 4, "Updates and statuses").
     Written by planning, only when something happened: no update without news, never one per ticket.
     Line 1: the event, alone, in bold. Then an empty line and what happened, in plain sentences a person reads without
     context. Then the facts, one per line, each with its label. A fact with nothing to say is left out.
     Every update has a health, set in Linear's own field (On track, At risk, Off track), not written in the text.
     Copy the shape of the event you write, not the example values. Never put inline code in bold. -->

## Project updates

### Planned

**Planned**

This delivery will make tickets the only unit of work, so that each one is reviewed on its own pull request. It starts once FOR-19 is accepted.

Decided by: FOR-19
Target: 2026-12-18

### Started

**Started**

The owner gave the go today. The first tickets are ready: the method text, then the audit.

Ready: FOR-21, FOR-22
Start: 2026-12-14
Target: 2026-12-16

### Progress

**Progress**

The method and the audit are done and merged. What is left is the migration of the existing team, which waits on the release.

Closed: FOR-21, FOR-22, FOR-23
Left: FOR-26
Time: 180 of 240 min

### At risk

**At risk**

The parser change needs a decision on the include syntax, and the owner has not taken it yet. The target date holds if it comes this week.

Waiting on: FOR-25

### Verdict changed

<!-- Health: At risk when behind, Off track when the date cannot be met without a cut (the Position line then names the points to cut), On track otherwise. The Position line is copied from scripts/schedule, never retyped or computed by hand. -->

**Verdict changed**

The project is now behind its committed date: two tickets closed later than the straight line to the target asked. The date stays; the position says what it takes to reach it.

Position: FOR-9 (FOR) 2026-12-14 to 2026-12-18 (3 of 5 working days): planned-to-date 9.00 pts, done-to-date 5.00 pts (measured 8 pts beside, 2 of 2 tickets), variance -4.00 pts = -1.60 day(s) at 2.50 pts/day, required rate 4.00 pts/day over 2 working days, needed allocation 160% against share 100%, verdict BEHIND: no allocation reaches the date as it stands; to cut 3.00 points to reach the date at full allocation
Date: unchanged, 2026-12-18

### Paused

**Paused**

We stop here until the codebase release is out: the new version cannot be built without it.

Resumes when: the codebase tag is published

### Completed

**Completed**

Every exit criterion is met: configurations can include other files, and the sample repository uses it. Two tickets went over budget, both on the parser.

Summary: the Delivery summary document of this project
Proof page: its link, the first line of the Delivery summary
Target: planned 2026-12-16, done 2026-12-15
Points: planned 21, measured 24 (velocity, tickets Done of this delivery)
Time: 410 of 480 min
Next: the pilot on another repository

### Canceled

**Canceled**

The pilot is dropped: the repository it targeted was archived.

## Initiative updates

### Planned

**Planned**

A new delivery joins this initiative: configuration includes.

Delivery: Configuration includes

### Started

**Started**

The first delivery of this initiative has started. Nothing is measured yet.

Current: 0 tickets worked end to end by an agent (Linear, team NF)

### Delivery completed

**Delivery completed**

Configuration includes are done: agents now work tickets end to end in this team. The next step is a second repository.

Current: 6 tickets worked end to end by an agent (Linear, team NF, 2026-12-18)
Next: the pilot delivery

### Delivery canceled

**Delivery canceled**

The pilot was dropped, so the outcome is only proven on one repository for now.

### Progress

**Progress**

The measure moved without a delivery ending: a second team started working tickets this way.

Current: 9 tickets worked end to end (Linear, teams NF and FOR, 2027-01-08)

### At risk

**At risk**

At this pace the target will not be met by the end of the period: one delivery out of three is done.

Current: 6 of 20 tickets (Linear, 2027-01-15)

### Completed

**Completed**

The outcome is reached: agents deliver through Linear on both repositories.

Current: 21 tickets worked end to end (Linear, 2027-02-02)
Summary: the Initiative summary document of this initiative
Proof page: its link, the first line of the Initiative summary

### Canceled

**Canceled**

We drop this initiative: the owner chose to keep the work in git.
