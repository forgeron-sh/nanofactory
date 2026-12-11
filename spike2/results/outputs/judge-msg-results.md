# Judge results (1-5; Q = "what changed / safe to merge / what to do in <10 s")

## S1 (Ely decides whether to merge)
| Cand | Conclusion first | Readable w/o context | Complete | Concise | No invention | Q <10s |
|---|---|---|---|---|---|---|
| A | 5 | 5 | 5 | 4 | 5 | yes |
| B | 4 | 2 | 4 | 1 | 3 | no |
| C | 5 | 4 | 3 | 5 | 5 | yes |

Notes: B has machine fields and "unknown" noise, plus invented "cargo test" and a PR URL. C omits the reviewer verdict, the test count, the FOR-31 follow-up and the owed proof.

## S2 (Ely must answer a question)
| Cand | Conclusion first | Readable w/o context | Complete | Concise | No invention | Q <10s |
|---|---|---|---|---|---|---|
| A | 5 | 5 | 5 | 4 | 4 | yes |
| B | 4 | 2 | 4 | 2 | 4 | yes |
| C | 3 | 4 | 5 | 5 | 5 | yes |

Notes: A leaves out the fields but keeps telemetry. C opens with state and puts the ask last. B is split across three blocks, with "unknown" noise and an invented "round 1".

## S3 (Ely and the coder who fixes it)
| Cand | Conclusion first | Readable w/o context | Complete | Concise | No invention | Q <10s |
|---|---|---|---|---|---|---|
| A | 5 | 4 | 3 | 5 | 5 | yes |
| B | 5 | 5 | 5 | 3 | 4 | yes |
| C | 3 | 2 | 3 | 2 | 4 | no |

Notes: A is terse ("B1", no commit, PR or CI). B invents the next step "fixes the path comparison ... round 2". C is only the machine session block, with no proof command or expected behaviour.
