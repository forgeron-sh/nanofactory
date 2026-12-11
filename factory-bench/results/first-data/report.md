# Factory Bench report
36 runs, 6 tasks, methods: new, old, raw

## Score per method (0 to 10; weights success 30, reliability 15, cost 20, speed 10, scope 10, messages 5, review 10)

| method |  overall | core | success | reliability | cost | speed | scope | messages | review |
|---|---|---|---|---|---|---|---|---|---|
| new | 8.9 | 8.7 | 10.0 | 10.0 | 7.2 | 4.7 | 10.0 | 9.3 | 10.0 |
| old | 7.7 | 7.8 | 10.0 | 10.0 | 4.3 | 2.6 | 10.0 | 1.0 | 10.0 |
| raw | 9.4 | 9.4 | 10.0 | 10.0 | 9.1 | 6.4 | 10.0 | n/a | n/a |

## Overall and success by tier

| tier | new overall / success | old overall / success | raw overall / success |
|---|---|---|---|
| 1 | 9.6 / 10.0 | 8.0 / 10.0 | 9.8 / 10.0 |
| 2 | 9.2 / 10.0 | 7.9 / 10.0 | 9.7 / 10.0 |
| 3 | 8.9 / 10.0 | 7.4 / 10.0 | 9.2 / 10.0 |
| 4 | 8.1 / 10.0 | 7.2 / 10.0 | 9.2 / 10.0 |

## Overall and success by language

| language | new overall / success | old overall / success | raw overall / success |
|---|---|---|---|
| rust | 8.7 / 10.0 | 7.5 / 10.0 | 9.0 / 10.0 |
| typescript | 9.1 / 10.0 | 7.9 / 10.0 | 9.8 / 10.0 |

## Raw numbers per task and method (mean of runs)

| task | method | runs | pass | tokens | tools | seconds | comment words | out-of-scope files |
|---|---|---|---|---|---|---|---|---|---|
| rs-02-smart-case-inline-flags | new | 2 | 2/2 | 63k | 11 | 103 | 70 | 0.0 |
| rs-02-smart-case-inline-flags | old | 2 | 2/2 | 95k | 19 | 138 | 290 | 0.0 |
| rs-02-smart-case-inline-flags | raw | 2 | 2/2 | 59k | 8 | 49 | 0 | 0.0 |
| rs-03-unrestricted-partial-override | new | 2 | 2/2 | 72k | 20 | 112 | 62 | 0.0 |
| rs-03-unrestricted-partial-override | old | 2 | 2/2 | 106k | 29 | 198 | 286 | 0.0 |
| rs-03-unrestricted-partial-override | raw | 2 | 2/2 | 71k | 21 | 130 | 0 | 0.0 |
| rs-05-invert-max-count-context | new | 2 | 2/2 | 95k | 20 | 174 | 65 | 0.0 |
| rs-05-invert-max-count-context | old | 2 | 2/2 | 130k | 36 | 282 | 230 | 0.0 |
| rs-05-invert-max-count-context | raw | 2 | 2/2 | 90k | 20 | 165 | 0 | 0.0 |
| ts-01-ts-pattern-unprintable-input | new | 2 | 2/2 | 58k | 9 | 66 | 60 | 0.0 |
| ts-01-ts-pattern-unprintable-input | old | 2 | 2/2 | 91k | 18 | 117 | 277 | 0.0 |
| ts-01-ts-pattern-unprintable-input | raw | 2 | 2/2 | 53k | 6 | 40 | 0 | 0.0 |
| ts-03-remeda-lazy-fractional-counts | new | 2 | 2/2 | 70k | 10 | 202 | 75 | 0.0 |
| ts-03-remeda-lazy-fractional-counts | old | 2 | 2/2 | 108k | 20 | 253 | 401 | 0.0 |
| ts-03-remeda-lazy-fractional-counts | raw | 2 | 2/2 | 63k | 6 | 78 | 0 | 0.0 |
| ts-05-ufo-base-segment-boundary | new | 2 | 2/2 | 60k | 10 | 46 | 58 | 0.0 |
| ts-05-ufo-base-segment-boundary | old | 2 | 2/2 | 86k | 16 | 86 | 142 | 0.0 |
| ts-05-ufo-base-segment-boundary | raw | 2 | 2/2 | 56k | 8 | 28 | 0 | 0.0 |

## Where to look for gains

- new: weakest objectives: speed (4.7), cost (7.2)
- old: weakest objectives: messages (1.0), speed (2.6)
- raw: weakest objectives: speed (6.4), cost (9.1)
