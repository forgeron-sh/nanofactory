# Choisir le modèle par type de tâche : procédure, score et plan d'expérience

Date de lecture des sources : 2026-12-12. Chaque affirmation porte une étiquette :

- **OFFICIEL** (URL) : lu sur une page Anthropic.
- **TIERS** (URL) : lu dans un article ou un site tiers.
- **INFÉRÉ** : déduction ou proposition de ce document, à valider par la mesure.

Les prix et les résultats Anthropic changent : la page d'optimisation le dit elle-même ("list prices at the time of measurement and will drift", résultats "directional, not guarantees"). OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))

---

## 1. Faits durs : prix, vitesse, recommandations officielles

### 1.1 Prix par million de tokens (API Claude, USD)

OFFICIEL ([pricing](https://platform.claude.com/docs/en/about-claude/pricing))

| Modèle (ID) | Entrée | Écriture cache 5 min | Écriture cache 1 h | Lecture cache | Sortie | Batch entrée / sortie |
|---|---|---|---|---|---|---|
| Claude Fable 5.2 (`claude-fable-5-2`) | 8 | 10 | 16 | 0,20 (0,025x) | 40 | 4 / 20 |
| Claude Opus 5.5 (`claude-opus-5-5`) | 4 | 5 | 8 | 0,20 (0,05x) | 20 | 2 / 10 |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 2 | 2,50 | 4 | 0,10 (0,05x) | 10 | 1 / 5 |
| Claude Haiku 5.5 (`claude-haiku-5-5`), prompt jusqu'à 100 000 tokens | 0,10 | 0,125 | 0,20 | 0,01 | 0,50 | 0,05 / 0,25 |
| Claude Haiku 5.5, prompt au-delà de 100 000 tokens | 0,50 | 0,625 | 1 | 0,05 | 2,50 | 0,25 / 1,25 |

Points qui changent le calcul du coût d'une tâche :

- Haiku 5.5 est facturé selon la longueur du prompt de chaque requête, lectures et écritures de cache comprises : une requête au-delà de 100 000 tokens paie le tarif haut, même si une partie est un hit de cache. OFFICIEL ([pricing, Long context](https://platform.claude.com/docs/en/about-claude/pricing#long-context-pricing)). Dans une boucle d'agent dont le contexte dépasse 100 000 tokens, Haiku coûte donc 5 fois son tarif d'affiche. INFÉRÉ
- Fast mode : jusqu'à 2,5 fois plus de tokens de sortie par seconde ; Opus 5.5 à 8 / 40, Fable 5.2 à 16 / 80 ; pas disponible en Batch. OFFICIEL ([pricing, Fast mode](https://platform.claude.com/docs/en/about-claude/pricing#fast-mode-pricing))
- `inference_geo: "us"` multiplie tous les tarifs par 1,1. OFFICIEL ([pricing](https://platform.claude.com/docs/en/about-claude/pricing#data-residency-pricing))
- Managed Agents : tokens au tarif modèle plus 0,08 USD par heure de session en état `running`. OFFICIEL ([pricing](https://platform.claude.com/docs/en/about-claude/pricing#claude-managed-agents-pricing))
- Le cache est propre à chaque modèle : une cascade entre modèles perd la réutilisation du cache, et changer l'effort en cours de session invalide aussi le cache. OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))

### 1.2 Vitesse relative et réglages par défaut

OFFICIEL ([models overview](https://platform.claude.com/docs/en/models/overview))

| | Fable 5.2 | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
|---|---|---|---|---|
| Latence comparée (officielle) | Moderate | Moderate | Fast | Fastest |
| Effort par défaut | `high` | `medium` | `high` | `medium` |
| Contexte / sortie max | 1M / 128K | 1M / 128K | 1M / 128K | 1M / 128K |
| Description officielle | "demanding reasoning and long-horizon agentic work" | "long-running agentic coding and knowledge work" | "best combination of speed and intelligence" | "high-volume, latency-sensitive tasks such as classification, extraction, and routing" |

Aucune page officielle lue ne donne de débit en tokens par seconde par modèle : seule l'échelle qualitative ci-dessus et le facteur 2,5 du fast mode sont officiels. Le temps doit donc être mesuré sur le banc. INFÉRÉ

### 1.3 Ce que recommande Anthropic pour choisir

- Matrice officielle : Sonnet 5.5 pour "Bug fixes, targeted code generation" ; Opus 5.5 pour "large-scale refactoring, complex systems engineering" ; Fable 5.2 pour la capacité maximale ; Haiku 5.5 pour "subagent tasks". "Most workloads start with Claude Opus 5.5." OFFICIEL ([choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))
- "Tuning effort is often a better lever than switching models." OFFICIEL (même page)
- Comparer sur le coût par tâche réussie, pas par token ; "Price the tail of your workload, not the median: compare models on the hardest tenth of your tasks". OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))
- Méthode officielle en quatre étapes : tâches tirées de la production avec des vérifications de résultat et le coût par tâche à côté du score ; balayer les tiers de modèles sur plusieurs efforts et tracer score contre dépense ; une configuration multi-modèle "must beat the single model's whole curve" ; faire tourner le gagnant en shadow avant bascule. OFFICIEL (même page)

### 1.4 Chiffres officiels de coût par tâche résolue (sous-ensemble SWE-bench Pro, 478 problèmes)

OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)). Banc interne Anthropic, non comparable au leaderboard public ; deux runs par réglage le plus souvent.

| Configuration | Résolu | Coût par tâche résolue |
|---|---|---|
| Sonnet 5.5, `high` (défaut) | 87,6 % | 0,11 USD |
| Opus 5.5, `low` | 87,4 % | 0,11 à 0,12 USD |
| Opus 5.5, `medium` (défaut) | 92,8 % | 0,21 à 0,22 USD |
| Opus 5.5, `high` | 95,3 % | 0,29 USD |
| Opus 5.5, `xhigh` (un run) | 96,7 % | 0,74 USD |
| Fable 5.2, `low` (463 problèmes) | 94,6 % | 0,39 USD |
| Haiku 5.5, `medium`, jeu de tâches Managed Agents | 93 % | environ 0,011 USD par tentative réussie |

Escalade mesurée, tâche par tâche, sur les runs Opus 5.5 : "`low` first, then `high` on its failures, solved 96.4% to 97.5% across run pairings for about $0.17 USD; `medium` first, 96.0% to 97.1% for about $0.24 USD; `high` re-run on its own failures, 96.9% for $0.31 USD; everything at `high`, 94.8% to 95.8% for $0.29 USD." OFFICIEL (même page). C'est la preuve la plus directe que "essayer moins cher, escalader sur échec de vérification" bat "tout au réglage fort", à la fois en taux et en coût, quand un vérificateur fiable existe.

Autres constats officiels utiles :

- Opus 5.5 `low` fait à peu près le même score que Sonnet 5.5 par défaut, "inside run-to-run noise, for about 7% more per solved task". OFFICIEL (même page)
- Advisor (un exécutant moins cher consulte un modèle plus fort) : meilleur cas sur le banc de code 90,1 %, 1,7 point au-dessus de l'exécutant seul, "at the edge of run-to-run noise, for about 2.1 times the cost" ; quand l'exécutant consulte rarement, pas de gain. Il faut mesurer le taux de consultation. OFFICIEL (même page)
- Orchestrateur avec sous-agents moins chers : gagnant seulement pour le travail routinier à longue traîne de coût et le travail plus grand qu'un contexte ; sinon le modèle orchestrateur seul à effort plus bas a gagné "in every case measured". Sous-agents Haiku 5.5 sur du code : "an alternative to lowering effort, not better". OFFICIEL (même page)
- Outil advisor : beta `advisor-tool-2026-03-01`, tokens de l'advisor facturés au tarif de l'advisor ; un exécutant Haiku 5.5 accepte Sonnet 5.5, Opus 5.5 ou Fable 5.2 comme advisor ; un exécutant Sonnet 5.5 accepte Opus 5.5 ou Fable 5.2. Sur exécutant Haiku, une incitation à consulter a gagné environ 7 points sur une éval interne ; "a Sonnet executor at medium effort with an Opus advisor reached intelligence comparable to Sonnet at default effort, at lower cost". OFFICIEL ([advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool))
- Opus 5.5 et Sonnet 5.5 ont des classifieurs de sécurité qui peuvent refuser (`stop_reason: "refusal"`, catégories dont `cyber`). Sur une tâche à invariant de sécurité, un refus est un échec à compter. OFFICIEL (skill Claude API, d'après la doc de migration ; [models overview](https://platform.claude.com/docs/en/models/overview) renvoie aux guides de migration) ; le traitement comme échec est INFÉRÉ.

---

## 2. Méthodes existantes de routage et cascade, et leurs preuves

| Méthode | Idée | Preuve publiée | Source |
|---|---|---|---|
| FrugalGPT (Chen, Zaharia, Zou, 2023) | Cascade apprise : appeler les LLM du moins cher au plus cher, s'arrêter quand un score de fiabilité accepte la réponse | Égale GPT-4 "with up to 98% cost reduction", ou +4 % de précision au même coût | TIERS ([arXiv 2305.05176](https://arxiv.org/abs/2305.05176)) |
| Cascade par cohérence (Yue et al., ICLR 2024) | Le modèle faible échantillonne plusieurs réponses ; s'il est cohérent on accepte, sinon on escalade | Performance comparable à GPT-4 pour environ 40 % de son coût, six bancs de raisonnement | TIERS ([arXiv 2310.03094](https://arxiv.org/abs/2310.03094)) |
| RouteLLM (Ong et al., 2024) | Routeur appris sur préférences humaines, choisit fort ou faible avant l'appel | Coût réduit "over 2 times in certain cases" sans perte de qualité | TIERS ([arXiv 2406.18665](https://arxiv.org/abs/2406.18665)) |
| AI Agents That Matter (Kapoor et al., 2024) | Optimiser conjointement coût et précision ; jeux de test tenus à l'écart ; standardiser l'éval | Argumentaire et démonstration d'une optimisation qui baisse le coût à précision égale | TIERS ([arXiv 2407.01502](https://arxiv.org/abs/2407.01502)) |
| HAL, Princeton | Leaderboard tiers "cost-aware", frontière de Pareto coût-précision, 9 bancs dont SWE-bench Verified Mini et TAU-bench Airline ; "Agents can be 100x more expensive while only being 1% better" | Mises à jour suspendues au profit d'un tableau de fiabilité | TIERS ([hal.cs.princeton.edu](https://hal.cs.princeton.edu/)) |
| Escalade d'effort sur échec (Anthropic) | Opus 5.5 `low`, puis `high` sur les échecs | 96,4 à 97,5 % pour 0,17 USD contre 94,8 à 95,8 % pour 0,29 USD tout en `high` | OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) |
| Advisor / executor (Anthropic) | L'exécutant moins cher appelle l'advisor quand il le juge utile | Gain faible et dépendant du taux de consultation (voir 1.4) | OFFICIEL ([advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool), [optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) |

Leçon pour l'usine : en génie logiciel, le signal d'escalade n'a pas besoin d'être appris (FrugalGPT, RouteLLM) ni approximé (cohérence) : il existe un vérificateur exécutable (build, tests, lints, invariants, revue). Une cascade "moins cher d'abord, escalade sur échec de vérification" est donc le cas le plus favorable aux cascades, à condition de mesurer le taux d'échappement du vérificateur (faux succès). INFÉRÉ

---

## 3. Statistique : comparer des modèles sur peu de tâches bruitées

### 3.1 Le bruit est grand

- Sur environ 60 000 trajectoires SWE-bench Verified, le pass@1 d'un seul run varie de 2,2 à 6,0 points selon le run choisi, même à température 0 ; des gains de 2 à 3 points peuvent être du bruit. Recommandations : pass@1 estimé sur plusieurs runs indépendants par tâche, analyse de puissance, rapporter pass@k et pass^k avec k > 1. TIERS ([arXiv 2602.07150](https://arxiv.org/abs/2602.07150), Bjarnason, Silva, Monperrus)
- "Each task has its own success rate" ; "20-50 simple tasks drawn from real failures is a great start" ; noter le résultat (état final), pas le chemin. OFFICIEL ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))

### 3.2 Formules (Evan Miller, Anthropic)

OFFICIEL ([A statistical approach to model evals](https://www.anthropic.com/research/statistical-approach-to-model-evals)) et TIERS pour les formules exactes ([arXiv 2411.00640](https://arxiv.org/html/2411.00640)) :

- Erreur standard, score binaire : SE = sqrt( p (1 - p) / n ), IC 95 % = p ± 1,96 SE.
- Regrouper (cluster) les erreurs standard sur l'unité tirée au hasard : ici la tâche, puisque les K runs d'une même tâche ne sont pas indépendants. Les SE regroupées peuvent dépasser trois fois les SE naïves.
- Rééchantillonnage : avec K runs par tâche, Var(estimateur) = ( Var(difficulté des tâches) + E[σ_i²] / K ) / n. Plus de runs ne réduit que le second terme.
- Différences appariées (mêmes tâches pour les deux modèles) : SE_apparié = sqrt( SE_A² + SE_B² - 2 SE_A SE_B Corr ). Les scores par question des modèles frontière sont souvent corrélés de 0,3 à 0,7.
- Puissance : effet minimal détectable δ = (z_{α/2} + z_β) sqrt( (ω² + σ_A²/K_A + σ_B²/K_B) / n ).

Anthropic applique cela à ses propres pages : "All intervals are 95% bootstrap intervals over tasks, and score changes are paired differences over tasks." OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))

### 3.3 Ce que 12 tâches permettent de détecter

Calcul INFÉRÉ avec la formule de puissance ci-dessus, α = 0,05, puissance 80 % (z_{α/2} + z_β ≈ 2,8), hypothèses ω² ≈ 0,1 et σ² ≈ 0,1 par modèle :

| Tâches n | Runs K | Écart minimal détectable |
|---|---|---|
| 12 | 3 | environ 33 points |
| 12 | 5 | environ 30 points |
| 30 | 3 | environ 21 points |
| 50 | 3 | environ 16 points |

Conséquences : sur 12 tâches, seuls les écarts grossiers sont visibles ; passer de 3 à 5 runs aide peu, ajouter des tâches aide beaucoup ; avec 2 ou 3 tâches par type, aucune décision statistique par type n'est possible sur le banc seul. La règle de décision doit donc (a) être conservatrice en cas d'indistinguabilité, (b) reposer sur des garde-fous absolus plutôt que sur la seule non-significativité, (c) continuer à apprendre en production. INFÉRÉ

### 3.4 pass@k et pass^k

Avec n runs par tâche dont c réussis (τ-bench, TIERS [arXiv 2406.12045](https://arxiv.org/html/2406.12045)) :

- pass@k = 1 - E_tâche[ C(n - c, k) / C(n, k) ] : au moins un succès sur k (découverte ; c'est ce que voit une boucle avec retries).
- pass^k = E_tâche[ C(c, k) / C(n, k) ] : les k essais réussissent tous (fiabilité). gpt-4o : pass^1 au-dessus de 60 %, pass^8 sous 25 % sur τ-retail.
- Exemple Anthropic : 75 % par essai donne environ 42 % en pass^3. OFFICIEL ([Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents))

---

## 4. Coût effectif par tâche résolue

### 4.1 Coût d'une tentative

C_a = ( in × P_in + w5 × 1,25 P_in + w1h × 2 P_in + r × P_cache + out × P_out ) / 10^6, plus le temps de session Managed Agents s'il y a lieu. Cinq compteurs d'usage, chacun à son tarif, sommés sur toutes les requêtes de la tentative. OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), code de calcul de la page). Pour Haiku 5.5, choisir le tarif requête par requête selon le seuil de 100 000 tokens. OFFICIEL ([pricing](https://platform.claude.com/docs/en/about-claude/pricing#long-context-pricing))

### 4.2 Coût attendu avec retries, par tâche

Pour la tâche i, p_i = c_i / K (taux de succès empirique du modèle m), R tentatives au plus, essais supposés indépendants à p_i fixé : INFÉRÉ

- Tentatives attendues : A_i = ( 1 - (1 - p_i)^R ) / p_i (et A_i = R si p_i = 0).
- Probabilité de résolution : S_i = 1 - (1 - p_i)^R.
- Coût par tâche résolue sur un type t : CPR(m, t) = Σ_i A_i C_a,i / Σ_i S_i.

Remarques : si tous les p_i étaient égaux, CPR = C_a / p, indépendant de R ; c'est l'hétérogénéité entre tâches (des p_i à 0) qui rend les retries coûteux, d'où l'importance de pass^k et de la "queue" que demande Anthropic. Calculer par tâche puis agréger, jamais à partir du pass@1 moyen. INFÉRÉ

### 4.3 Coût d'une cascade

Chaîne m1 → m2 → m3 (modèles ou efforts), vérification V à chaque étage, humain H en dernier recours : INFÉRÉ

E[C_i] = C1 + V + (1 - p1_i) [ C2 + V + (1 - p2_i | échec1) ( C3 + V + (1 - p3_i | échecs) H ) ]

Les probabilités conditionnelles se lisent directement dans les logs du banc tâche par tâche (même méthode que les chiffres d'escalade Anthropic, calculés "task by task" sur des runs existants), sans nouveau run. OFFICIEL pour la méthode ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) ; la formule est INFÉRÉ.

### 4.4 Équivalent "dollars gagnés" (SWE-Lancer)

SWE-Lancer : plus de 1 400 tâches Upwork, environ 1 million USD de paiements réels ; une tâche ne paie que si tous les tests de bout en bout (triple-vérifiés) passent ; gains = somme des paiements des tâches résolues, en pass@1 ; meilleur modèle de l'article environ 403 000 USD sur 1 million. TIERS ([arXiv 2502.12115](https://arxiv.org/abs/2502.12115), [HTML](https://arxiv.org/html/2502.12115v4))

Transposition : donner à chaque tâche une valeur V_i en dollars (coût d'un ingénieur pour la faire, ou estimation en points convertis) et calculer le gain net. INFÉRÉ

---

## 5. Proposition : score et règle de décision

### 5.1 Unité de mesure

Une cellule = (rôle, modèle, effort, type de tâche). Un run est réussi (y = 1) seulement si le vérificateur complet passe : build, tests cachés écrits avant les runs, lints, invariants de sécurité, et pas de refus. Les refus et les coupures de `max_tokens` comptent comme échecs (Anthropic compte aussi les tentatives coupées comme échecs). OFFICIEL pour la convention ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)) ; le reste INFÉRÉ.

### 5.2 Mesures par cellule

Pour le modèle m et le type t, sur les tâches i du type et K runs par tâche : INFÉRÉ

- p̂ = pass@1 = moyenne des c_i / K ; IC à 95 % par bootstrap sur les tâches (on tire des tâches avec tous leurs runs), borne basse notée p_low.
- ρ̂ = pass^k avec k = K (stabilité).
- CPR = coût attendu par tâche résolue (4.2), avec R = 2 retries du même modèle.
- T = temps mural médian par tentative ; T90 = 90e centile.
- ê = taux d'échappement : runs acceptés par le vérificateur automatique mais rejetés par la revue humaine d'un échantillon.

### 5.3 Score scalaire (pour classer et tracer la frontière)

**score(m, t) = V_t × p_low(m, t) - CPR(m, t) × p̂(m, t) - λ × T(m, t) - L_t × ê(m, t)**

- V_t : valeur en dollars d'une tâche du type t (équivalent SWE-Lancer).
- p_low : borne basse de l'IC, pas la moyenne : pessimisme voulu avec peu de tâches.
- CPR × p̂ : coût attendu engagé par tâche tentée.
- λ : prix d'une heure d'attente (latence du pipeline).
- L_t : coût d'un défaut qui passe en production (très élevé pour le type sécurité).

Ce score sert à tracer la frontière de Pareto (dépense contre réussite) demandée par Anthropic et HAL ; il ne décide pas seul, car ses poids sont des choix. INFÉRÉ

### 5.4 Règle de décision conservatrice (lexicographique)

Pour chaque (rôle, type), dans cet ordre : INFÉRÉ

1. **Garde-fous absolus.** Écarter toute cellule qui viole un invariant de sécurité sur un seul run (type sécurité : exiger pass^K = 1 sur les tâches de ce type), ou dont ρ̂ < 0,5, ou dont p_low < plancher du type (par exemple 0,6 pour bugfix, 0,5 pour feature).
2. **Référence.** b = cellule de plus haut p̂ parmi les survivantes.
3. **Non-infériorité.** Retenir les cellules m telles que la borne haute de l'IC apparié (p_b - p_m) ≤ Δ_t (marge, par exemple 10 points ; 0 pour sécurité, donc la référence). Avec 12 tâches cet IC est large (section 3.3) : la condition échoue souvent, et dans le doute on garde le modèle plus fort. C'est voulu.
4. **Choix.** Parmi les retenues, la cellule au plus faible CPR ; à 10 % près, la plus rapide (T90).
5. **Déploiement en cascade.** Le choix devient le premier étage ; sur échec de vérification : relancer une fois au même modèle avec effort supérieur (moins cher qu'un changement de modèle, cache conservé dans la même famille de réglage), puis l'étage supérieur (Haiku → Sonnet → Opus → Fable), puis humain. Garder la cascade seulement si son coût calculé en 4.3 bat la meilleure cellule seule sur toute la courbe, comme l'exige Anthropic.
6. **Révision.** Recalculer chaque mois sur les tâches réelles (voir 6.4) ; un type dont l'étage 1 échoue plus de 30 % du temps monte d'un étage par défaut.

### 5.5 Hypothèses de départ par type (à confirmer ou réfuter par le banc)

Point de départ appuyé sur la matrice officielle et la section 1.4 ; rien ici n'est mesuré sur les tâches de l'usine. INFÉRÉ sauf mention.

| Type ou rôle | Premier étage proposé | Escalade | Base |
|---|---|---|---|
| Bugfix simple | Sonnet 5.5 `medium` ou Haiku 5.5 `medium` (à départager) | Sonnet `high`, puis Opus 5.5 `medium` | Matrice officielle : Sonnet pour "Bug fixes" ; Haiku 5.5 93 % à 0,011 USD sur tâches Managed Agents (OFFICIEL) |
| Feature moyenne | Sonnet 5.5 `high` | Opus 5.5 `medium` puis `high` | Sonnet par défaut au même score qu'Opus `low` (OFFICIEL) |
| Refactor | Opus 5.5 `medium` | Opus `high`, puis Fable 5.2 | "large-scale refactoring" listé pour Opus 5.5 (OFFICIEL) |
| Invariant de sécurité | Opus 5.5 `high` | Fable 5.2 `high` ; revue obligatoire par un modèle au moins aussi fort que le coder, plus humain | Coût d'échappement L élevé ; refus possibles des classifieurs |
| Rust contre TypeScript | Même règle, mais cellule séparée par langage | Selon données | Multi-SWE-bench : "TS and JS consistently yield the lowest resolved rates", Rust au milieu, résultats variables selon modèle (TIERS, [arXiv 2504.02605](https://arxiv.org/html/2504.02605)) ; aucune donnée lue pour les modèles Claude 5 |
| Auteur de ticket ou design | Opus 5.5 `medium` | Fable 5.2 si le design échoue en revue | Pas de vérificateur exécutable : noter par grille (juge modèle à l'aveugle, calibré sur un échantillon humain) |
| Reviewer | Opus 5.5 `medium` sur sécurité et refactor ; Sonnet 5.5 sinon | Fable 5.2 sur sécurité | Mesurer rappel sur défauts injectés et taux de faux positifs |

---

## 6. Plan d'expérience minimal sur un banc de 12 tâches réelles

### 6.1 Composition du banc

INFÉRÉ

- 12 tâches réelles de l'usine, postérieures à la date de coupure des données d'entraînement des modèles (juin 2026, OFFICIEL [models overview](https://platform.claude.com/docs/en/models/overview)) pour limiter la contamination.
- Répartition : 3 bugfix simples, 3 features moyennes, 2 refactors, 2 tâches à invariant de sécurité, 2 tâches "queue" (les plus dures du backlog, comme le demande Anthropic). Langage : 6 Rust, 6 TypeScript, équilibrés dans chaque type autant que possible.
- Pour chaque tâche, avant tout run : tests cachés de résultat, invariants exprimés en tests ou en vérifications statiques, valeur V_i estimée, et pour 3 tâches un défaut injecté connu pour mesurer le reviewer.

### 6.2 Protocole

INFÉRÉ sauf mention

1. **Pilote (1 tâche, 1 run par modèle).** Mesurer les cinq compteurs de tokens et le temps, fixer `max_tokens` et un `task_budget` réaliste. Ajuster le budget ci-dessous.
2. **Criblage.** 12 tâches × 3 cellules coder (Haiku 5.5 `medium`, Sonnet 5.5 `high`, Opus 5.5 `medium`, chacune à son effort par défaut) × K = 3 runs = 108 runs. Même harnais, même prompt, IDs de modèle épinglés, une session par effort (OFFICIEL : changer d'effort invalide le cache), ordre des runs aléatoire.
3. **Effort.** Sur les mêmes 12 tâches : Opus 5.5 `low` et Sonnet 5.5 `medium`, K = 2 (48 runs). Anthropic recommande de balayer l'effort avant d'ajouter un modèle. OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))
4. **Plafond.** Fable 5.2 `high`, K = 3, seulement sur les 2 tâches sécurité, les 2 tâches queue et toute tâche où Opus 5.5 échoue 3 fois sur 3 (12 à 18 runs).
5. **Adaptatif.** Si une décision de la section 5.4 bascule selon un seul run, passer ces cellules à K = 5 (2 runs de plus par tâche concernée).
6. **Rôles.** Reviewer : chaque modèle revoit les diffs produits (dont les 3 défauts injectés), K = 2. Auteur : 4 tickets réécrits par chaque modèle, notés à l'aveugle par grille.
7. **Cascades, sans nouveau run.** Calculer hors ligne, tâche par tâche, le coût et le taux de chaque cascade candidate à partir des logs (formule 4.3).
8. **Analyse.** pass@1, pass^3, CPR, T, IC bootstrap sur tâches, différences appariées ; tracer la courbe dépense contre réussite ; appliquer 5.4.

### 6.3 Budget en tokens (ordre de grandeur, à recaler après le pilote)

Hypothèse de profil d'une tentative de coder, purement INFÉRÉ : 2 M tokens lus en cache, 100 000 tokens écrits en cache 5 min, 50 000 tokens de sortie, peu d'entrée non cachée. Coût par tentative aux tarifs OFFICIELS de 1.1 :

| Modèle | Calcul | Par tentative | Runs prévus | Total |
|---|---|---|---|---|
| Haiku 5.5 (prompts sous 100 000) | 2 × 0,01 + 0,1 × 0,125 + 0,05 × 0,50 | environ 0,06 USD | 36 | environ 2 USD (environ 10 USD si les prompts dépassent 100 000) |
| Sonnet 5.5 | 2 × 0,10 + 0,1 × 2,50 + 0,05 × 10 | environ 0,95 USD | 36 + 24 | environ 57 USD |
| Opus 5.5 | 2 × 0,20 + 0,1 × 5 + 0,05 × 20 | environ 1,90 USD | 36 + 24 | environ 114 USD |
| Fable 5.2 | 2 × 0,20 + 0,1 × 10 + 0,05 × 40 | environ 3,40 USD | 18 | environ 61 USD |

Total coder : environ 230 à 240 USD, soit environ 400 M tokens lus en cache, 20 M écrits, 10 M en sortie. Ajouter environ 30 % pour reviewer, auteur et runs adaptatifs : budget plafond proposé d'environ 300 USD. Les chiffres officiels SWE-bench Pro (0,11 à 0,74 USD par tâche résolue) suggèrent que ce profil est prudent pour des tâches de cette taille ; des tâches réelles plus longues peuvent le dépasser, d'où le pilote. INFÉRÉ

### 6.4 Suite en production

INFÉRÉ

- Faire tourner la règle choisie en shadow sur une tranche du trafic avant bascule (OFFICIEL, étape 4 de la méthode Anthropic).
- Journaliser pour chaque ticket : type, langage, modèle, effort, étage de cascade atteint, coût, temps, verdict du vérificateur et de la revue. Chaque ticket réel ajoute une observation : au bout de 30 à 50 tâches par type, l'écart détectable descend vers 16 à 21 points (section 3.3), et la décision par type devient défendable.
- Mettre à jour mensuellement p_low par (modèle, type) avec un modèle bêta-binomial dont l'a priori vient du banc groupé ; réviser la règle quand une nouvelle version de modèle ou un changement de prix arrive.

---

## 7. Limites

- Les chiffres officiels de coût par tâche viennent de bancs internes Anthropic ("directional, not guarantees") et d'un harnais différent : ils orientent les hypothèses, ils ne remplacent pas le banc de l'usine. OFFICIEL ([optimizing](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence))
- 12 tâches ne permettent pas de décider par type ni par langage avec rigueur ; la règle compense par des garde-fous et un biais vers le modèle fort, et la décision fine vient des données de production. INFÉRÉ
- Aucune source lue ne donne de mesure Claude 5 séparée Rust contre TypeScript ; la seule donnée multilingue lue (Multi-SWE-bench) porte sur des modèles plus anciens. TIERS ([arXiv 2504.02605](https://arxiv.org/html/2504.02605))
- Le vérificateur automatique peut accepter une solution fausse : ê doit être mesuré par revue humaine d'un échantillon, sinon la cascade "moins cher d'abord" sous-estime son risque. INFÉRÉ
