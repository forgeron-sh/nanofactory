# Factory Bench by role

## Coder (judged before review, 6 tasks, fixed tickets)

| coder | score | success | cost | speed | scope | messages |
| --- | --- | --- | --- | --- | --- | --- |
| new | 8.8 | 10.0 | 8.8 | 4.7 | 10.0 | 9.3 |
| old | 6.7 | 10.0 | 5.6 | 2.6 | 10.0 | 1.0 |
| raw | 9.1 | 10.0 | 9.1 | 6.4 | 10.0 | n/a |

## Reviewer (judged on frozen diffs: 2 known defects, 1 clean, 2 upstream fixes with real findings)

| reviewer | score | detection | no false alarm | cost | real findings on upstream fixes |
| --- | --- | --- | --- | --- | --- |
| new | 10.0 | 10.0 | 10.0 | 10.0 | 1 |
| old | 9.8 | 10.0 | 10.0 | 9.1 | 2 |

## Author (ticket writing, judged by a fixed coder, new method)

| author | score | coder success | coder cost | ticket length |
| --- | --- | --- | --- | --- |
| old | 8.7 | 10.0 | 9.2 | 4.7 |
| raw | 4.3 | 5.0 | 4.4 | 2.5 |

## Mix coder x reviewer (tier 4 outputs, run 1)

| coder \ reviewer | old | new |
| --- | --- | --- |
| old | 2/2 valid, 67k tokens review | 2/2 valid, 64k tokens review |
| new | 2/2 valid, 71k tokens review | 2/2 valid, 63k tokens review |

Mix cells still to run for a full 2 x 2 x 2 (author x coder x reviewer): see README, section Roles and mixes.
