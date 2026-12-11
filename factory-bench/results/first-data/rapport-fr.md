# Factory Bench : premières données, méthode actuelle (old), nouvelle (new) et ticket brut (raw)

Rien n'est mergé, rien n'a été écrit dans le vrai Linear. Linear et GitHub sont simulés par des fichiers. Modèle de mesure : Sonnet, via sous-agents (`claude -p` n'est pas authentifié dans ce conteneur). La constitution du banc (choix et validation des tâches TypeScript et Rust, étude des benchmarks existants) a été faite par des agents Opus. Méthode "new" : `proposals/after-method/` de la branche `claude/project-thread-e4d4e6` (PR 66).

## Résumé

- Le banc existe : 12 tâches réelles validées (5 TypeScript, 5 Rust, 2 Python), un script pour préparer, valider et noter, un barème de 0 à 10 par objectif, un rapport par run et une comparaison A/B.
- Premières données : 36 runs d'auteur (6 tâches, 3 méthodes, 2 runs) et 8 reviews. **Tous les runs passent les tests cachés.** Sur ces 6 tâches, le taux de réussite ne départage donc rien : seuls le coût, la vitesse et la longueur des messages bougent.
- Ce qui est solide : "new" coûte environ 0,68 fois les tokens de "old" (0,64 à 0,73 sur chacune des 6 tâches) et 1,07 fois le brut. Les messages sont 4 fois plus courts. Ce qui n'est pas démontré : que "new" soit meilleur en qualité.

## Composition du banc

| Tâche | Palier | Langage | Source | Licence | Date du correctif | Lancée |
|---|---|---|---|---|---|---|
| ts-01 ts-pattern, entrée non imprimable | 1 | TypeScript | ts-pattern PR 391 | MIT | 2026-11 | oui |
| ts-02 pathe, resolve UNC | 2 | TypeScript | pathe PR 246 | MIT | 2026-07 | non |
| ts-03 remeda, compteurs fractionnaires en lazy | 3 | TypeScript | remeda PR 1469 | MIT | 2026-10 | oui |
| ts-04 vue, ordre des watchers sync | 3 | TypeScript | SWE-bench Multilingual vuejs__core-11589 | MIT | 2024-08 | non |
| ts-05 ufo, base à la frontière de segment | 4 | TypeScript | ufo PR 313 | MIT | 2026-01 | oui |
| rs-01 ripgrep, négation gitignore nue | 1 | Rust | ripgrep issue 3527 | Unlicense ou MIT | 2026-11 | non |
| rs-02 fd, smart case et drapeaux inline | 2 | Rust | fd issue 2184 | MIT ou Apache-2.0 | 2026-10 | oui |
| rs-03 fd, `-u` et override partiel | 3 | Rust | fd issue 2192 | MIT ou Apache-2.0 | 2026-10 | oui |
| rs-04 bat, progression du cache sur stdout | 3 | Rust | bat issue 4129 | MIT ou Apache-2.0 | 2026-11 | non |
| rs-05 ripgrep, `-v -m` avec contexte | 4 | Rust | ripgrep issue 3593 | Unlicense ou MIT | 2026-11 | oui |
| py-01 sympy, Rational avec chaînes | 1 | Python | SWE-bench Verified sympy-24562 | BSD-3 | 2023-01 | non |
| py-02 sympy, dimensions en addition | 3 | Python | SWE-bench Verified sympy-24213 | BSD-3 | 2022-11 | non |

Chaque tâche est validée : les tests cachés échouent sur le commit de base et passent avec le correctif de référence (`bench validate`). Détail des sources, des candidats écartés et des outils par langage dans `notes/typescript.md` et `notes/rust.md`. Contamination : 9 tâches sur 12 sont postérieures à juin 2026 et absentes des jeux publics ; ts-04, py-01 et py-02 sont des instances publiques gardées exprès pour comparer. L'étude des benchmarks existants (SWE-bench et Verified, Multilingual, Multi-SWE-bench, SWE-bench-Live, Aider polyglot, Terminal-Bench, tau-bench, METR) est dans `notes/existing-benchmarks.md` : on en retient les tests cachés copiés après le run, le correctif de référence obligatoire, un historique git vierge, pass^k comme mesure de stabilité, et l'intervalle calculé par tâche.

## Objectifs et barème

Sept objectifs notés de 0 à 10 à partir de mesures : réussite (30), fiabilité sur les reruns, c'est-à-dire tous les runs d'une tâche passent (15), coût en tokens (20), vitesse (10), hors-scope (10), longueur des messages (5), tours de review (10). Un run raté a 0 en coût et en vitesse. Barème complet, bornes et raisons dans le `README.md`. La colonne `core` (réussite, fiabilité, coût, vitesse, hors-scope) est la seule comparable entre méthodes, car le brut n'a ni messages ni review.

## Résultats

Moyennes sur 6 tâches (ts-01, ts-03, ts-05, rs-02, rs-03, rs-05), 2 runs par case. Tokens : total du sous-agent, environ 50k de contexte de base inclus.

| Méthode | Réussite | Tokens | Appels d'outils | Durée | Mots de commentaires | Score core | Score global |
|---|---|---|---|---|---|---|---|
| old | 12/12 | 102,7k | 22,9 | 179 s | 271 | 7,8 | 7,7 |
| new | 12/12 | 69,6k | 13,4 | 117 s | 65 | 8,7 | 8,9 |
| raw | 12/12 | 65,3k | 11,6 | 82 s | 0 | 9,4 | 9,4 |

Notes par objectif (0 à 10) : coût old 4,3 / new 7,2 / raw 9,1 ; vitesse 2,6 / 4,7 / 6,4 ; messages old 1,0 / new 9,3 ; réussite, fiabilité, hors-scope et review : 10 partout.

Par palier (score core, réussite à 10 partout) : palier 1 : old 8,0, new 9,6, raw 9,8 ; palier 2 : 7,9 / 9,2 / 9,7 ; palier 3 : 7,4 / 8,9 / 9,2 ; palier 4 : 7,2 / 8,1 / 9,2. Par langage : TypeScript old 7,9, new 9,1, raw 9,8 ; Rust 7,5 / 8,7 / 9,0.

Reviews (palier 4 seulement : ts-05 et rs-05, 2 runs chacun, 8 reviews) : toutes "valide", 0 bloquant, un seul tour. Coût d'un review : old 68,5k, new 63,1k. Pipeline auteur plus review sur le palier 4 : old 177k, new 141k tokens, soit environ 20 % de moins.

Comparaison A/B (bootstrap sur les 6 tâches) : new contre old, tokens x0,68 [0,65 ; 0,70], significatif ; réussite +0,00, aucun écart. new contre raw : tokens x1,07 [1,05 ; 1,09] ; réussite +0,00.

## Lecture prudente

Significatif :
- Coût : l'écart old / new est présent sur les 6 tâches, dans les deux langages, avec des rapports entre 0,64 et 0,73. C'est la mesure la plus fiable du banc. new reste à environ 7 % du brut.
- Longueur des messages : 271 contre 65 mots, 4 fois moins, mesurable sans interprétation.

Pas significatif, ou pas démontré :
- Qualité et réussite : 36 runs sur 36 réussis. Ce n'est pas "new vaut old", c'est "ces tâches ne mesurent pas la qualité de Sonnet avec ces méthodes" (effet plafond). Je ne peux rien affirmer sur la réussite, ni pour ni contre.
- Review : 8 reviews, 0 défaut trouvé, 0 faux bloquant. Les tâches de palier 4 n'ont pas déclenché de boucle de review. Le piège de ts-05 est énoncé dans les critères d'acceptation ("tous les helpers"), donc même le brut l'a couvert. C'est un défaut de conception de ce ticket, pas une preuve que les reviewers sont inutiles. rs-05 (piège ajouté par l'agent Opus sur un deuxième chemin de code) a aussi été résolu par les trois méthodes.
- Durée : bruitée. 12 sous-agents en parallèle sur 4 cœurs, compilations Rust concurrentes. L'ordre (old plus lent que new, plus lent que raw) est cohérent, les valeurs absolues ne le sont pas.
- Hors-scope : 0 partout après correction de l'heuristique. Les fichiers d'origine (`CHANGELOG.md`, tests dans le même fichier source en Rust) donnaient des faux positifs, d'où `scope_extra`.

Biais à garder en tête :
- Les tickets étaient "nus" : sans Budget, Scope ni statut Todo, que la méthode old demande. Tous les agents old ont continué en inventant un budget de 60 min et l'ont écrit dans Started. Le coût réel de old dans un vrai Linear est donc peut-être un peu différent (plus ou moins).
- Les runs d'auteur old et new de palier 4 s'arrêtent à la demande de review : le commentaire Done, l'audit et la session ne sont pas écrits. Les mots de commentaires old y sont sous-estimés.
- 2 runs par case : pas de barre d'erreur sur la réussite ; l'intervalle sur les tokens est calculé entre tâches, pas entre runs. La littérature trouvée (arXiv 2602.07150) donne un écart d'un run à l'autre de 2 à 6 points même à température 0, donc il faut au moins 3 runs et un banc plus dur.
- Un agent seul note sa propre famille de modèle ; aucun juge de qualité n'a été utilisé ici (tout est mesuré, rien n'est jugé).
- Pas de bac à sable : les agents ont reçu l'ordre de ne lire que leur dossier de run et les fichiers de méthode.
- Incidents corrigés pendant le banc : l'heuristique de hors-scope comptait tout fichier source (bug de répertoire courant de `git apply`) ; le scoring Rust en parallèle a fait échouer une fois 4 tests d'intégration, relus en série (réussis, notés dans les runs) ; `bench score` rejoue maintenant une fois un échec.

## Où chercher des gains (ce que le banc montre déjà)

1. Le coût de old vient du protocole : environ 23 appels d'outils contre 13, 271 mots de commentaires, des commentaires Started, Progress, Done. new récupère la plus grande partie de l'écart avec raw. Ce qui reste (7 %, 4 appels d'outils, 35 s) est le coût de la méthode elle-même : TODO, tests d'abord, message de fin.
2. La vitesse est le point faible des deux méthodes, surtout en Rust (compilations). Piste : un `scripts/check` plus rapide ou ciblé dans la consigne, plutôt que la suite complète que certains agents lancent en plus.
3. Review : sur ces tâches elle coûte 63 à 68k tokens pour 0 défaut trouvé. Elle ne vaut le coup que sur des tâches où un défaut est probable ; il faut des tâches de palier 4 plus dures pour la mesurer.

## Suite proposée

1. Durcir le palier 4 : tickets qui ne nomment pas la règle générale, deux ou trois pièges par tâche, tirés de bugs réels de relecture. Objectif : que le brut échoue au moins un cas sur trois, sinon le banc ne peut rien dire sur la qualité.
2. Lancer les 6 tâches restantes (dont les 2 Python et ts-04, SWE-bench public, pour se comparer à la littérature) et passer à 3 runs par case, puis 5 là où deux méthodes sont proches.
3. Mesurer la boucle complète (review, correction, tour 2) dès qu'un cas la déclenche, et attribuer le coût par rôle.
4. Garder un lot de tâches de test jamais utilisées pour régler les méthodes.
5. Volet auteurs (rédiger le ticket pour un problème donné, puis mesurer la facilité de l'exécution) : non fait ici, priorité basse comme demandé ; il se branche sur le même banc en remplaçant le ticket fourni par le ticket rédigé.
6. Le schéma des flux (auteur, delivery, release) demandé par Ely n'est pas dans ce livrable.

## Fichiers

`factory-bench/` sur la branche `claude/project-thread-t4avom` : `README.md`, `bench`, `report.py`, `tasks/`, `prompts/`, `notes/`, `results/first-data/` (`runs.jsonl` avec une ligne par run, `report.md` généré, ce rapport). Les dossiers de run (diffs, commentaires et fichiers Linear simulés) sont dans `/tmp/runs`, perdus avec le conteneur ; seuls les chiffres sont conservés dans `runs.jsonl`.
