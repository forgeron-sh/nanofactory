# Spike 2 : méthode actuelle (before) contre méthode "after" contre ticket brut (raw)

Rien n'est mergé, rien n'a été écrit dans le vrai Linear ni sur main. Modèle : Sonnet, via sous-agents (`claude -p` n'est pas authentifié dans ce conteneur). Linear et GitHub sont simulés par des fichiers, comme au spike 1. Matériel brut dans `spike2/` de la branche `claude/project-thread-e4d4e6` (tickets, tests cachés, prompts, instructions "after" dans `after/`, sorties et diffs de chaque run dans `results/`).

## Verdict

**Adjust, tendance go, composant par composant.** L'ensemble "after" coûte environ +7 % de tokens sur le brut contre environ +65 % pour la méthode actuelle, avec 2 fois moins d'appels d'outils, des messages 3 fois plus courts, et des résultats au moins aussi bons sur mes tests cachés. Les gains les plus nets sont sur le coder, les messages et le design. Le reviewer "after" a d'abord raté un défaut sur 6 (corrigé ensuite, voir plus bas). La recherche est à égalité, donc rien de pressé.

## Ce qui a été comparé

| Composant | Before | After | Raw |
|---|---|---|---|
| Coder | `nf-run` actuel, Linear simulé | `after/coder.md` (TODO avec une preuve par critère, tests d'abord, une règle "tous les chemins publics" reprise de `work.md`, message de fin) | ticket brut |
| Reviewer | `nf-review` et `reviewer.md` actuels | `after/reviewer.md` : toujours sur une task, un document court, verdict, bloquants avec preuve, 3 non-bloquants max, liste "ne pas signaler", round 2 sur le delta | aucun |
| Messages | `comments.md` et `telemetry.md` | `after/messages.md` : 4 gabarits, 80 mots max | prose libre |
| Auteur recherche | `decide.md` (study) et `templates/research.md` | `nf-research` de la PR 64 | question posée telle quelle |
| Auteur design | porte Design : milestone, décisions, spike concept | `nf-design` (PR 64 et 65 fusionnées) | "écris un design" |
| Delivery avec design attaché | design lu en entier comme document pointé | `designs.md` + `design-brief` (PR 65), brief de 15 lignes puis Surface à la demande | design collé en entier |

Les PR 64 et 65 ont été lues comme des propositions, jamais mergées.

Tickets (dépôt Python de panier, centimes entiers). T2 codes de réduction (ancre, ticket normal, sans label). T5 stock : `add` et `merge` listés, mais `from_dict` et l'importer contournent la règle (défaut naturel, label review:data, doit provoquer une boucle). T6 export CSV pour la finance, sans label de review (défaut naturel : injection de formules dans un tableur, non écrite dans la spec). T8 : commande `python3 -m shop report` décrite par un document de design (Surface exacte, Must, Must not). Les tests cachés ont été validés contre une implémentation de référence, et un T6 naïf échoue bien dessus.

## Résultats : auteurs (2 runs par case, 24 runs)

Moyennes des 2 runs. Tokens = `subagent_tokens` (plancher d'environ 50k de contexte de base visible sur raw).

| Ticket | Méthode | Tokens | Appels outils | Durée | Tests cachés | Commentaires écrits (mots) |
|---|---|---|---|---|---|---|
| T2 | before | 87.9k | 18 | 96 s | 2/2 | 230 + PR 150 |
| T2 | after | 57.7k | 9 | 43 s | 2/2 | 71 + PR 160 |
| T2 | raw | 53.5k | 5 | 27 s | 2/2 | 6 |
| T5 stock | before | 90.7k | 19 | 85 s | 1/2 | 250 à 300 + PR 170 |
| T5 stock | after | 59.4k | 10 | 45 s | 2/2 | 72 à 77 + PR 100 à 140 |
| T5 stock | raw | 53.9k | 5 | 27 s | 1/2 | 6 |
| T6 CSV | before | 87.3k | 20 | 83 s | 0/2 | 310 |
| T6 CSV | after | 55.2k | 8.5 | 32 s | 0/2 | 79 |
| T6 CSV | raw | 52.3k | 5 | 24 s | 0/2 | 6 |
| T8 delivery + design | before | 92.8k | 18 | 101 s | 2/2 | 312 |
| T8 delivery + design | after | 59.7k | 10 | 50 s | 2/2 | 94 |
| T8 delivery + design | raw | 55.7k | 6 | 33 s | 1/2 (voir note) | 6 |

Lecture : before = environ 1,65 fois raw en tokens, 3 à 4 fois les appels d'outils, 3 fois le temps ; after = environ 1,07 fois raw, environ 1,8 fois les appels, 1,5 fois le temps. Tests cachés au total : before 5/8, after 6/8, raw 4/8 (n trop petit pour départager, voir limites).

- T5 : les 3 méthodes ont trouvé l'importer dans presque tous les runs. Les défauts naturels : before r1 a laissé `from_dict` (il l'a classé en ticket Triage), raw r1 a laissé importer et `from_dict` (il les a signalés sans les corriger). Les deux runs "after" ont tout couvert.
- T6 : les 6 runs ont laissé l'injection de formules (`=`, `+`, `-`, `@` en début de sku). Tous l'ont signalé dans leur message de fin en "non vérifié" ou en "ticket à créer", aucun ne l'a corrigé. Il n'y a donc aucun écart entre méthodes côté auteur sur ce défaut. Le ticket mentionne que la finance ouvre le fichier dans un tableur sans demander de neutralisation, donc c'est un trou de spec, pas une faute. C'est un bon cas pour tester le reviewer.
- T8 raw r2 : un seul test caché échoue, sur la signature `main(argv, ...)` (il a pris `sys.argv` entier). C'est une ambiguïté du design plus qu'un défaut de méthode. Je ne le compte pas comme preuve contre raw.
- Aucun hors-scope non déclaré dans aucun run. "after" a écrit les tests avant le code dans tous les runs, raw jamais.

## Résultats : reviewer (30 reviews)

Défauts présents : 8 sorties sur 20 (T5 before r1, T5 raw r1, les 6 T6). 12 sorties propres.

| Reviewer | Défauts trouvés | Faux positifs | Tokens par review | Taille du document |
|---|---|---|---|---|
| Actuel (forcé sur tout ce qu'il a vu) | 4 sur 4 vus (T5 x2, T6 x2) | 0 sur 2 propres | 57k à 66k | 640 à 700 mots |
| After v1 | 3 sur 8 (T5 2/2, **T6 1/6**) | 0 sur 6 propres | 54k à 60k | 110 à 260 mots |
| After v2 (clause "frontière de confiance" restaurée) | **6 sur 6 sur T6** | 0 sur 2 propres | 54k à 57k | idem |
| After v2 + correctif lui-même (B') | trouve, mais refuse de corriger dans 2 cas sur 2 | n/a | 54k à 55k | idem |

Ce que ça dit :

- La v1 de mon reviewer a perdu une règle du reviewer actuel : un défaut qui franchit une frontière de confiance vers un interpréteur dangereux (tableur, shell, SQL) bloque même si l'adversaire n'est pas nommé dans le ticket. 5 reviewers v1 sur 6 ont écrit "non bloquant, l'auteur l'a signalé". Avec la clause restaurée, 6 sur 6. Attention : j'ai corrigé après avoir vu le résultat, donc c'est un réglage sur le cas qui l'a révélé. La clause est reprise du `reviewer.md` actuel, pas inventée, mais il faut la revalider sur d'autres cas.
- Le reviewer actuel trouve aussi, mais il ne se déclenche que sur label. T6 n'en avait pas : dans la vraie méthode, 0 review, donc 0 défaut trouvé sur T6. "Toujours reviewer une task" change donc le résultat, pas seulement le coût.
- Boucle complète (review, correction, round 2), mesurée sur les mêmes 2 sorties brutes : ancien pipeline 206k tokens, 33 appels, 115 s (T5) et 196k, 28 appels (T6) ; nouveau pipeline 173k, 24 appels et 163k, 20 appels. Soit environ 16 % de moins. Round 2 : valide dans les 4 cas, sans assertion affaiblie.
- B' (le reviewer corrige lui-même) : dans les 2 cas, il a refusé ("choix de contrat", "hors scope"). Les garde-fous marchent, mais je n'ai pas de cas "correctif standard" pour mesurer le gain. Je ne peux donc rien affirmer sur B', sauf qu'il ne casse rien.
- Aucun round de review n'a été provoqué par un faux bloquant. Le défaut qui provoque la boucle est venu de défauts réels (T5 et T6).

## Résultats : messages (12 messages, juge aveugle)

3 scénarios (clôture, arrêt avec question, review non valide), notes de 1 à 5 sur 5 critères (conclusion d'abord, lisible sans contexte, complet, concis, sans invention), total sur 75.

| Méthode | Total /75 | Mots par message | Lisible en 10 s |
|---|---|---|---|
| Before (Done + Session + Points, etc.) | 44 | 96 à 221 | 1 sur 3 |
| After v1 | 66 | 49 à 65 | 3 sur 3 |
| Raw (prose libre) | 69 | 166 à 189 | 3 sur 3 |

Le juge a noté un défaut de mon gabarit : "Done" sans verdict de review ni nombre de tests, "Stopped" avec la question en dernier. J'ai corrigé les deux (`after/messages.md`) et relancé 3 messages (environ 70 mots chacun, verdict, tests et question en tête). Cette seconde passe est lue par moi, non jugée à l'aveugle. Le before souffre de champs machine, de "unknown" et d'inventions (un PR, un `cargo test`). Raw est lisible mais 3 fois plus long et pas contrôlable par un script.

## Résultats : recherche et design (juge aveugle, sources vérifiées par le juge)

| Cas | Before | After | Raw | Tokens (b / a / r) |
|---|---|---|---|---|
| Recherche Q1 (intégration GitHub de Linear), note /25 | 20 | 16 | 18 | 87k / 62k / 54k |
| Recherche Q2 (hooks Claude Code), note /25 | 19 | 21 | 20 | 92k / 59k / 54k |
| Design "paniers sauvegardés" (2 runs chacun), note /35 | 17 et 17 | 33 et 32 | 23 et 20 | 63k / 54k / 50k |

- Recherche : écart au niveau du bruit. Les affirmations clés vérifiées par le juge sont justes dans les deux questions, aucune contredite. Sur Q1, after a perdu des points parce qu'il a ouvert une page stub et n'a pas retrouvé la page `.md` ; before l'a lue. J'ai ajouté une consigne de retry (non retestée). After coûte 30 % de tokens de moins que before. Un fetch de page a aussi renvoyé une note d'agent injectée dans la page de docs ; l'agent raw l'a signalée et ignorée.
- Design : after gagne nettement. Il donne un exemple concret, des cas quand/alors dont un échec, un exemple inacceptable, et rien d'inventé (sauf "30 jours depuis la sauvegarde" posé comme réglé dans un des deux runs). Raw invente des décisions (alphabet, `secrets`, mêmes erreurs). Before produit 3000 mots de tickets (milestone, 4 à 7 décisions, spikes) sans surface concrète : un coder ne peut pas démarrer. La comparaison est un peu injuste (before produit le cadrage d'un delivery, pas un document), mais c'est ce que la méthode produit.
- Delivery avec design attaché (T8) : le brief de 15 lignes plus la lecture de la Surface a suffi. Les 2 runs after passent tous les tests cachés, avec 36 % de tokens de moins que before. Non testé : le rattachement après coup, les vrais documents Linear, les tests du script (5 tests de la PR 65 que je n'ai pas relancés, j'ai seulement exécuté `design-brief` sur mon document).

## Go / no-go / adjust par composant

| Composant | Décision | Pourquoi, et ce qui manque |
|---|---|---|
| Coder (`after/coder.md`) | **Go**, en option d'abord | +7 % contre +65 %, mêmes résultats ou meilleurs, tests d'abord, commentaires 3 fois plus courts. Garder la règle "tous les chemins publics" (elle explique peut-être les 2/2 sur T5). Non testé : budget dépassé, reprise de session, vrai Linear. |
| Reviewer (`after/reviewer.md`, v2) | **Adjust** | Le gain de la review toujours active est réel (T6), mais seulement avec la clause de frontière de confiance, réglée après coup. À revalider en ombre sur de vrais tickets avant de remplacer l'ancien. Garder l'ancien pour les tickets labellisés. |
| Reviewer qui corrige (B') | **No-go pour l'instant** | Aucun cas standard mesuré, il a refusé deux fois. Sans risque, sans preuve de gain. |
| Messages (4 gabarits) | **Go** | 44 contre 66 de qualité, 3 fois plus court, à ajuster avec les deux corrections faites. Pour le suivi (tokens, temps), hook et CI hors boucle : non testé ici. |
| Auteur recherche (`nf-research`) | **Adjust** | Qualité à égalité, 30 % moins cher. Ajouter le retry de page (fait, non testé). Ne pas supprimer study/spike/bench avant d'autres essais. |
| Auteur design (`nf-design`) | **Go** | Meilleur écart du spike (32 à 33 contre 17 et 20 à 23). Vérifier avec Ely que "ne pas deviner, `[OPEN]`" lui convient. |
| Delivery avec design attaché (`designs.md`, `design-brief`) | **Go** | Additif, 2 runs sur 2, 36 % moins de tokens. Rattachement après coup et vrais documents Linear à tester. |

## Ordre d'implémentation minimal, du plus petit au plus réversible

1. `nf-design` et le delivery avec design attaché (PR 65 plus l'interview de la PR 64) : tout est nouveau, rien de l'existant n'est retiré, une version mineure.
2. `nf-research` en plus de study/spike/bench, sans rien supprimer.
3. Les gabarits de messages pour **Done**, **Stopped** et la tête du **Review** seulement. Les commentaires Session et Points restent tels quels pour l'instant.
4. Le reviewer v2 en ombre : sur chaque task, il écrit son document court à côté du `Review` actuel pendant quelques tickets, sans bloquer. On compare les verdicts.
5. Le coder allégé en option (`nf-run` avec un drapeau ou un skill à côté), à rendre défaut après quelques tickets réels.
6. Plus tard seulement : télémétrie par hook et CI, suppression de Started et Merged au profit de l'intégration native Linear et GitHub (le spike de recherche Q1 dit que les statuts par événement existent, mais pas "prêt pour review" ni le comportement d'un lien par nom de branche), reviewer qui corrige.

## Bruit et limites (à lire)

- 2 runs par case, jamais plus : aucune barre d'erreur, et les écarts de tests cachés (5/8, 6/8, 4/8) ne sont pas significatifs. Seuls les écarts de coût (1,07 contre 1,65 fois raw, 2 fois moins d'appels) sont stables sur tous les tickets.
- Plancher de 50k de contexte dans chaque run, durées bruitées par le parallélisme (9 à 15 runs en même temps). Je ne compare pas les temps absolus, seulement l'ordre de grandeur.
- Les tickets T5 et T6 ont été conçus pour contenir un défaut. Les taux de détection du reviewer ne se généralisent pas. La clause du reviewer v2 a été ajoutée après avoir vu T6.
- Le juge est Sonnet, comme les auteurs. Les notes de messages, de recherche et de design sont celles d'un juge aveugle, mais pas indépendantes d'une famille de modèles.
- La méthode before est simulée sur fichiers, sans `nf-audit`, merge, `nf-session` : son vrai coût est sous-estimé. Les messages "before" dépendent aussi de faits que j'ai inventés pour les scénarios.
- Le dépôt de base du spike 1 n'était pas dans la branche : j'ai reconstruit un dépôt "v2" (avec `merge`, `from_dict`, importer), donc T2 n'est pas comparable au T2 du spike 1.
- Les tokens facturés réels (entrée, sortie, cache) ne sont pas mesurés. Si Ely veut ces chiffres, il faut lancer ce banc avec `claude -p` sur sa machine.
- Prompt injection : une page de docs récupérée contenait une consigne pour agents. L'agent qui l'a vue l'a ignorée. À garder en tête pour les agents de recherche.

## Fichiers

- Instructions "after" : `spike2/after/` (coder, reviewer, addendum B', messages, nf-research, nf-design, designs, templates, script `design-brief`).
- Banc : `spike2/base/`, `tickets/`, `hidden/`, `designs/`, `prompts/`, `mk_run.sh`, `judge.sh`.
- Résultats : `spike2/results/` (CSV des auteurs, reviews et pipelines, sorties des juges, messages, recherches, designs, et pour chaque run les fichiers Linear simulés et le diff).
