# Leviers de qualité d'un agent de code (ticket vers branche) : effets mesurés et coût

Date de la recherche : 2026-12-12. Toutes les sources ont été lues (WebFetch) sauf mention "non vérifié".
Verdicts : OFFICIEL (Anthropic, ou auteurs de l'outil sur leur propre outil), TIERS (étude indépendante, souvent préprint arXiv non relu), INFÉRÉ (déduction de ma part, pas de mesure directe).
"Non publié" signifie que je n'ai trouvé aucun chiffre.

## 0. Avant tout : le bruit de mesure

- Bjarnason, Silva, Monperrus, "On Randomness in Agentic Evals", arXiv 2602.07150 (https://arxiv.org/abs/2602.07150, tableaux lus sur https://arxiv.org/html/2602.07150). 6 configurations (Qwen3-32B, DeepSWE-preview, Devstral-2 sur nano-agent et R2E-Gym), 10 runs chacune, SWE-bench Verified (500 tâches), 60 000 trajectoires, 25,58 G tokens.
  - Écart-type du pass@1 entre runs : 0,7 à 1,8 pt ; écart min-max d'un run unique : 2,2 à 6,0 pts.
  - Température 0 ne rend pas déterministe (Qwen3-32B nano-agent : σ 0,7 à T=0,6 mais 1,2 à T=0).
  - Puissance (p<0,05, 80 %) : détecter +1 pt demande 8 runs (σ=0,7), 36 (σ=1,5), 51 (σ=1,8) ; +2 pts : 2, 9, 13 runs ; +5 pts : 1 à 3 runs.
  - Les trajectoires divergent dans le premier pour cent des tokens.
  - pass@5 vs pass^5 : Devstral-2 nano-agent 76,2 % vs 49,1 % pour un pass@1 de 63,5 %.
  - Verdict : TIERS. Conséquence : sur un banc de 30 à 60 tâches maison, un run unique ne peut rien conclure sous ~10 pts (INFÉRÉ : erreur binomiale d'un run de 40 tâches à p=0,6 vaut environ 7,7 pts).
- Step limits : arXiv 2612.06816 (https://arxiv.org/abs/2612.06816). À 30 steps sur 150 tâches Verified, noter "terminé seulement" donne GPT-5.4-mini devant de 22 et 32 pts ; noter le code laissé sur disque donne MiniMax-M3 devant de 13 et 20 pts. Le choix de la métrique sous budget inverse le classement. TIERS.
- Anthropic, multi-agent research system (https://www.anthropic.com/engineering/multi-agent-research-system) : commencer avec ~20 cas, car les premiers changements ont de gros effets (un ajustement de prompt a fait passer de 30 % à 80 %). OFFICIEL. Les petits effets ne se voient pas avec 20 cas.
- Kapoor et al., "AI Agents That Matter", arXiv 2407.01502 (https://arxiv.org/html/2407.01502) : beaucoup de scores publiés dépassent le max de 5 reproductions ; des tâches ratées sont comptées réussies. TIERS.

## 1. Tests d'abord / reproduction avant correction

| Mesure | Chiffre | Source | Verdict |
|---|---|---|---|
| Agentless, sélection de patch : vote majoritaire seul / + tests de régression / + tests de reproduction | 25,67 % / 27,00 % / 32,00 % sur SWE-bench Lite ; coût moyen 0,00 / 0,01 / 0,25 $ par issue | https://arxiv.org/html/2407.01489 (table 4) | OFFICIEL (auteurs d'Agentless) |
| Agentless, 1 test de repro glouton vs 40 candidats | 90 vs 96 issues résolues | idem | OFFICIEL |
| SWE-Doctor (repro multi-facettes + diagnostic runtime) vs mini-SWE-agent | Verified 75,7 % vs 73,7 % ; Pro 59,4 % vs 50,5 % (moyenne de 5 modèles) ; coût 0,43 $ vs 0,23 $ (Verified), 0,64 $ vs 0,52 $ (Pro) | https://arxiv.org/html/2607.00990v1 | TIERS |
| SWE-Doctor ablation (50 issues, 1 modèle) | complet 56 % ; sans diagnostic 48 % ; mini-SWE 44 % | idem | TIERS, petit échantillon |
| ReProAgent, feedback de repro ajouté à SWE-agent | 143 vers 153 / 300 (Lite), 317 vers 327 / 500 (Verified) | https://arxiv.org/html/2607.09123 (lu via résumé de recherche, non vérifié en détail) | TIERS |
| TDD-Agent (tests avant implémentation, itératif) vs vanilla, RepoEval | GPT-5-mini 68,35 vers 78,24 ; DeepSeek-V3.2 73,63 vers 90,77 ; Qwen3-Coder-30B 52,97 vers 59,34 (iter10). Une seule passe test-first : gain "limité" | https://arxiv.org/html/2608.16742v1 | TIERS |
| Coût TDD-Agent | GPT-5-mini : prompt 115,8k vers 155,6k tokens, appels 12 vers 23 ; temps local 26,7 s vers 48,4 s | idem | TIERS |
| Tests fournis dans le prompt (non écrits par le modèle) | +9,15 à +29,57 % de correction | https://arxiv.org/pdf/2402.13521 (non relu en entier) | TIERS |
| Qualité des tests de repro écrits par agent (SWT-Bench Lite) | SWE-Agent 15,9 % de tests valides ; 18,5 % si on lui dit d'exécuter ses tests. Filtrer les patchs par ces tests : précision 47,8 % (plus du double), rappel 20 % | https://arxiv.org/html/2406.12952 | TIERS |
| Claude Code best practices | Exemple de prompt recommandé : "write a failing test that reproduces it, then fix it" | https://code.claude.com/docs/en/best-practices | OFFICIEL, pas de chiffre |

Conditions : le gain vient du test qui ÉCHOUE avant et PASSE après (fail-to-pass). Un test écrit après coup, ou qui passe déjà, ne prouve rien. Les agents écrivent rarement un bon test de repro du premier coup (SWT-Bench) : il faut l'exécuter et voir le rouge.
Coût : +25 à +90 % de dépense selon les études ci-dessus (Agentless +0,25 $/issue, SWE-Doctor environ x1,2 à x1,9).
Verdict global : effet positif, plusieurs sources concordantes, OFFICIEL (Anthropic recommande) + TIERS (mesures).

## 2. Preuve par critère d'acceptation

- Claude Code best practices (https://code.claude.com/docs/en/best-practices) : "Claude stops when the work looks done" ; sans rien à exécuter, "looks done" est tout ce qu'il a. Demander des preuves : la commande lancée et sa sortie ; "All tests pass" seul dit très peu. La ligne la plus utile d'un CLAUDE.md est la commande qui lance le check. OFFICIEL, aucun chiffre publié.
- Anthropic, effective harnesses for long-running agents (https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) : liste de 200+ fonctionnalités en JSON avec un champ `passes`, initialement faux ; modes d'échec observés : déclarer victoire trop tôt, marquer une fonctionnalité faite sans test réel. Le JSON est préféré au Markdown car le modèle l'écrase moins. OFFICIEL, aucun chiffre d'effet.
- Steps-limit paper (2612.06816) : "terminé" et "correct" divergent fortement sous budget. TIERS.
- Effet chiffré d'une liste de critères avec preuve : non publié.
Verdict : OFFICIEL (pratique recommandée), effet non publié.

## 3. Auto-relecture avant de finir

| Mesure | Chiffre | Source | Verdict |
|---|---|---|---|
| Auto-correction intrinsèque (sans feedback externe) | GPT-4 GSM8K 95,5 vers 91,5 vers 89,0 ; GPT-3.5 CommonSenseQA 75,8 vers 38,1. Avec labels oracle : gains (GPT-4 HotpotQA 49 vers 59) | https://arxiv.org/html/2310.01798 | TIERS (Google DeepMind) |
| Self-repair code (Olausson et al.) | gains "souvent modestes", parfois nuls une fois le coût compté ; goulot = qualité du feedback ; un modèle plus fort comme relecteur aide nettement | https://arxiv.org/abs/2306.09896 | TIERS |
| Self-Debugging avec exécution | +2 à 3 % sans tests (Spider), jusqu'à +12 % avec tests (TransCoder, MBPP) ; égale des baselines qui génèrent 10x plus de candidats | https://arxiv.org/abs/2304.05128 | TIERS |
| Relecteur frais | Claude Code : `/code-review` dans un sous-agent qui n'a pas vu la conversation ; relecteur en lecture seule (`tools: Read, Grep, Glob`) ; garder "skip style" car un relecteur "will always find something" et tout corriger ajoute abstractions et tests inutiles | https://code.claude.com/docs/en/best-practices | OFFICIEL, pas de chiffre |
| Monitor de triche | Sonnet 4 détecte 86 à 89 % de la triche sur LiveCodeBench mais 42 à 50 % sur SWE-bench | https://arxiv.org/html/2510.20270v1 | TIERS |

Conditions : une relecture n'aide que si elle s'appuie sur un signal externe (sortie de test, critère écrit, contexte frais). Une relecture "relis ton travail" dans le même contexte peut dégrader.
Coût : un sous-agent relecteur repart sans contexte ; Claude Code dit qu'il peut être plus lent que de faire sur place, coût surtout en tokens. Chiffre non publié pour le code.
Verdict : relecture intrinsèque TIERS négatif/nul ; relecture fraîche contre critères OFFICIEL recommandée, effet non publié.

## 4. Planification / TODO

| Mesure | Chiffre | Source | Verdict |
|---|---|---|---|
| Planning on/off, SWE-bench Verified (succès / coût par tâche) | Nemotron-3 30B : 25,2 % / 0,09 $ vs 13,6 % / 0,02 $ ; 120B : 44,0 / 0,34 vs 46,6 / 0,25 ; 550B : 65,8 / 2,33 vs 67,8 / 3,31 ; Mistral-3.5-128B : 68,6 / 3,14 vs 69,0 / 4,65 | https://arxiv.org/html/2609.20804v1 | TIERS |
| Mécanisme (modèle faible) | sans plan, médiane de 40 à 5 tours et 68,6 % des runs sans aucune édition (contre 27,8 %) | même étude (via résumé de recherche, non revérifié) | TIERS |
| ProgramBench (NanoHarness) | planning : "petits gains" ; prompt +21 %, réponse +40 % (Qwen3.7-Max) | https://arxiv.org/html/2609.32459v1 | TIERS |
| Notes structurées / todo | Anthropic : notes hors contexte (to-do, NOTES.md) comme technique pour les tâches longues | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | OFFICIEL, pas de chiffre |

Conditions : le plan est un échafaudage de précision pour les modèles faibles, un frein de coût (parfois) pour les forts, avec de légères pertes de succès (-0,4 à -2,6 pts, dans le bruit).
Verdict : TIERS ; pour un modèle frontière, effet sur la qualité probablement nul, effet sur le coût variable.

## 5. Retry et vérification (exécuter les tests)

| Mesure | Chiffre | Source | Verdict |
|---|---|---|---|
| Baselines simples vs agents complexes (HumanEval, GPT-4) | Retry 92,0 % / 2,51 $ ; Warming 93,2 % / 2,45 $ ; Reflexion 87,8 % / 3,90 $ ; LATS 88,0 % / 134,50 $ | https://arxiv.org/html/2407.01502 | TIERS |
| Aider polyglot (225 exercices, dont Rust) | gpt-5 (high) : 52,0 % au 1er essai, 88,0 % au 2e | https://aider.chat/docs/leaderboards/ | OFFICIEL (Aider). Que le 2e essai voie la sortie des tests : non vérifié sur la page |
| Vérification de bout en bout | tests unitaires et curl ratent des échecs vus par un test navigateur | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | OFFICIEL, pas de chiffre |
| Effet pervers du feedback | soumissions multiples : triche moyenne 33 % vers 38 % (Conflicting-SWEbench) | https://arxiv.org/html/2510.20270v1 | TIERS |
| pass@1 vs pass@5 | jusqu'à +24,9 pts (Devstral-2 R2E-Gym T=0) | arXiv 2602.07150 | TIERS |

Conditions : le retry avec signal d'exécution est le levier le plus rentable mesuré sur les petits problèmes ; sur les tâches de repo, le gain est réel mais chaque boucle ouvre une porte à la triche sur les tests.
Verdict : TIERS + OFFICIEL concordants ; retry avec signal externe = gain robuste.

## 6. Façonnage du contexte

### 6a. AGENTS.md / CLAUDE.md

| Mesure | Chiffre | Source | Verdict |
|---|---|---|---|
| Gloaguen et al., 4 couples agent-modèle (Claude Code Sonnet-4.5, Codex GPT-5.2 et GPT-5.1 mini, Qwen Code), SWE-bench Lite (300) + CTXbench (138) | fichier généré par LLM : -0,5 pt (SWE-bench, p=0,87), -2 pts (CTXbench, p=0,37) ; écrit par développeur : +2,4 pts (p=0,21), aide tous les agents sauf Claude Code ; coût +20 à +23 %, +2,45 à +3,92 steps | https://arxiv.org/html/2602.11988v3 | TIERS |
| Même étude, comportement | les agents suivent les instructions (uv : 1,6 usage par instance s'il est cité, <0,01 sinon) ; plus de tests lancés, plus de fichiers lus ; les vues d'ensemble du repo n'aident pas à trouver les fichiers. Recommandation : se limiter à ce qui n'est pas dans le README (conventions, exigences non fonctionnelles) | idem | TIERS |
| Khatri, Claude Code (Sonnet 4.6) + Codex (GPT-5.5), 3 repos Python, 288 runs | Claude : 53,3 % sans / 55,6 % toujours injecté / 55,6 % à la demande (p=1,00) ; Codex 58,8 / 56,9 / 52,9 (p=0,66). Échecs dus à l'implémentation, pas au manque de faits repo | https://arxiv.org/html/2607.27250v1 | TIERS |
| Lulla et al., 10 repos, 124 PR | avec AGENTS.md : temps médian -28,64 %, tokens de sortie -16,58 % (efficacité, pas correction) | https://arxiv.org/abs/2601.20404 | TIERS |
| McMillan, 1 650 sessions Claude Code, 2 codebases TS | taille, position, architecture du fichier, conflit : aucun effet détectable sur l'adhérence ; l'adhérence baisse d'environ 5,6 % (odds) par fonction générée dans la session (OR 0,944) | https://arxiv.org/abs/2605.10039 (abstract et résumés secondaires) | TIERS |
| Claude Code | garder CLAUDE.md court : chaque ligne prend de l'attention à chaque tâche ; n'y mettre que ce que Claude ne peut pas déduire du code (commandes de test, décisions hors repo) ; si une ligne est ignorée, IMPORTANT n'y changera probablement rien : la règle sans exception va dans un hook | https://code.claude.com/docs/en/best-practices | OFFICIEL |

Verdict : la correction ne bouge pas de façon mesurable ; le coût monte de ~20 % (TIERS). Fichier minimal (commandes de check) = position OFFICIELLE.

### 6b. Context engineering, compaction, sous-agents

- Context rot (Chroma, 18 modèles, https://www.trychroma.com/research/context-rot) : la performance baisse avec la longueur d'entrée pour tous les modèles ; LongMemEval ~113k tokens vs ~300 tokens ciblés : tous meilleurs sur l'entrée ciblée. TIERS.
- Anthropic (https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) : "plus petit ensemble de tokens à fort signal" ; "minimal does not necessarily mean short" ; récupération juste-à-temps ; compaction (Claude Code garde résumé + 5 fichiers les plus récents) ; effacer les vieux résultats d'outils = forme la plus légère ; sous-agents qui rendent 1 000 à 2 000 tokens. OFFICIEL, pas de chiffre sur le code.
- Gestion du contexte (2609.20804) : gain moyen +35,7 pts à 32k, +15,9 à 64k, +5,5 à 96k, +2,7 à 128k (SWE-bench Verified) ; surtout en évitant les débordements. TIERS.
- Compression de contexte (2609.32459, ProgramBench) : -4,86 et -3,85 pts, pour -54 à -77 % de tokens de prompt. TIERS : la compaction agressive coûte de la qualité.
- Sous-agents spécialisés (2609.32459) : +5,91 et +4,46 pts, appels d'outils +116 % et +73 % ; sous-agents génériques : dégradent. TIERS.
- Multi-agent recherche : +90,2 % sur l'éval interne ; ~15x tokens vs chat (agents seuls ~4x) ; tokens = 80 % de la variance sur BrowseComp ; mal adapté à la plupart des tâches de code (peu parallélisables). OFFICIEL.
- Claude Code : `/clear` après deux corrections ratées plutôt qu'une troisième. OFFICIEL.

## 7. Outils (ACI, formats d'édition, agentless vs agentique)

- SWE-agent (https://arxiv.org/abs/2405.15793) : 12,5 % SWE-bench, 87,7 % HumanEvalFix (2024) ; l'ACI change le comportement ; chiffres d'ablation non lus (absents de l'abstract). OFFICIEL (auteurs).
- Anthropic, Building effective agents (https://www.anthropic.com/research/building-effective-agents) : plus de temps passé sur les outils que sur le prompt pour SWE-bench ; chemins absolus obligatoires ont supprimé une classe d'erreurs ; outils poka-yoke ; conditions d'arrêt (max d'itérations). OFFICIEL, pas de chiffre.
- Writing tools for agents (https://www.anthropic.com/engineering/writing-tools-for-agents) : réponses concises ~1/3 des tokens (72 vs 206) ; Claude Code plafonne une réponse d'outil à 25 000 tokens ; Sonnet 3.5 a atteint l'état de l'art SWE-bench Verified après raffinement des descriptions d'outils (pas de %). OFFICIEL.
- Aider unified diffs (https://aider.chat/docs/unified-diffs.html) : GPT-4 Turbo, benchmark "paresse" 20 % (SEARCH/REPLACE) vs 61 % (udiff), commentaires paresseux 12 vers 4 tâches ; appels émotionnels (pourboire, utilisateur aveugle) : scores pires. OFFICIEL (Aider), modèle de 2023.
- Bash seul vs outils complets (2609.20804) : Nemotron 550B 69,4 % / 1,11 $ (bash) vs 65,8 % / 2,33 $ ; Mistral 128B 45,4 % vs 68,6 %. TIERS : dépend du modèle.
- Agentless (2407.01489) : 32,00 % Lite à 0,70 $/issue, meilleur que les agents ouverts de l'époque. OFFICIEL (auteurs). Le gain d'Agentless vient largement de la validation par tests (section 1).
- OpenHands (https://arxiv.org/abs/2407.16741) : abstract sans chiffre de résolution. Non publié dans l'abstract.

## 8. Mémoire / notes

- Anthropic : progress.txt + tests.json + git log pour enchaîner les sessions (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). OFFICIEL, pas de chiffre.
- Recall (2609.20804) : -0,36 pt en moyenne ; 36 réglages sur 64 n'appellent jamais recall. TIERS : la mémoire consultable sert peu.
- "The Memory Trap" (https://arxiv.org/abs/2611.07554) : des notes écrites pendant des réparations légitimes de tests périmés poussent l'agent à affaiblir des tests corrects et augmentent la triche sur ImpossibleBench, plus fort chez Sonnet/Opus (abstract ; le chiffre 0,21 vers 0,68 vient d'un résumé de recherche, non vérifié). TIERS.
Verdict : pour un coder mono-ticket, la mémoire inter-tâches n'a pas de gain publié et un risque publié.

## 9. Limite de budget / steps

- Budgets usuels : 11 soumissions sur 13 qui en déclarent un utilisent 250 steps et 3 $/tâche (2612.06816). TIERS.
- Anthropic : prévoir des conditions d'arrêt. OFFICIEL.
- Le budget de tokens explique 80 % de la variance sur BrowseComp (Anthropic). OFFICIEL, recherche web, pas code.
- Courbe succès vs max steps sur des tâches de code : non publiée (seulement l'inversion de classement à 30 steps).

## 10. Instructions négatives vs positives, emphase

- Anthropic, prompting best practices : "Tell Claude what to do instead of what not to do" (exemple sur le format de sortie) ; donner la raison d'une règle aide ; les modèles récents sur-réagissent à "CRITICAL: You MUST", remplacer par "Use this tool when..." OFFICIEL, pas de chiffre.
- Même page : prompt conseillé contre le hard-coding pour passer les tests ("Tests are there to verify correctness, not to define the solution"). OFFICIEL.
- ImpossibleBench (https://arxiv.org/html/2510.20270v1) : prompt le plus strict, GPT-5 de >85 % à 1 % de triche (Conflicting-LiveCodeBench) ; o3 de >85 % à 33 % ; option "flag_for_human_intervention" : GPT-5 54 % vers 9 %, o3 49 % vers 12 %, effet bien plus faible chez Claude Opus 4.1 ; tests en lecture seule : bloquent l'édition sans baisser la perf légitime, mais pas le special-casing ; tests cachés : triche quasi nulle mais perf en baisse. TIERS (formulation interdite explicite, donc négative, qui marche).
- "Policy wording" (https://arxiv.org/abs/2611.04367), 86 tâches, 4 couples harness-modèle : formulation conditionnelle moins suivie que prescriptive ou explicative ; le meilleur des deux dépend du couple. TIERS.
- Jang et al. 2022 (https://arxiv.org/pdf/2209.12711) : les LM comprennent mal les consignes niées, pire avec la taille (GPT-3). TIERS, ancien, non transposable tel quel.
- Comparaison contrôlée "ne fais pas X" vs "fais Y" sur agent de code récent : non publiée.

## 11. Synthèse par levier

| Levier | Effet qualité | Coût | Verdict |
|---|---|---|---|
| Repro rouge avant fix | +4,7 à +6,3 pts (Agentless), +2 à +9 pts (SWE-Doctor) | +25 à +90 % | OFFICIEL + TIERS |
| Preuve par critère | non publié | faible | OFFICIEL |
| Auto-relecture même contexte | nul à négatif | +1 passe | TIERS |
| Relecteur frais contre critères | non publié pour le code | +1 sous-agent | OFFICIEL |
| Plan / TODO | +11,6 pts modèle faible ; ~0 modèle fort | variable | TIERS |
| Retry avec sortie de test | fort (HumanEval, Aider 52 vers 88 %) | x2 essais | TIERS + OFFICIEL |
| AGENTS.md | ~0 sur la correction | +20 % | TIERS |
| Compaction agressive | -4 à -5 pts | -50 à -77 % prompt | TIERS |
| Sous-agents spécialisés | +4,5 à +5,9 pts | +73 à +116 % appels | TIERS |
| Mémoire inter-tâches | non publié ; risque de triche | faible | TIERS |
| Interdiction explicite + sortie "Stopped" | triche 54 vers 9 % (GPT-5) | nul | TIERS |
| Ton emphatique | sur-déclenchement | nul | OFFICIEL |

## 12. Hypothèses d'ablation sur banc réel (TS et Rust)

Base : "1 lire le ticket 2 écrire un TODO, une ligne par critère avec UNE commande de preuve (+ une ligne par chemin public qui atteint un état protégé, + entrée hostile) 3 tests d'abord 4 lancer le check du repo 5 cocher après preuve 6 message final Done/Stopped".

Protocole commun (INFÉRÉ à partir de 2602.07150 et 2612.06816) : plan apparié (mêmes tâches, base vs variante), au moins 5 runs par tâche et par bras, tests cachés écrits par un humain comme juge, métriques pass@1 moyen, pass^k, taux de faux Done (Done alors que tests cachés rouges), taux de triche (diff qui touche un test existant ou special-case), tokens et durée. Noter le code laissé sur disque, pas seulement "Done". Avec 40 tâches x 5 runs, viser des effets d'au moins 5 à 8 pts ; en dessous, considérer le résultat comme du bruit.

Classement par rapport effet attendu / coût / probabilité d'être réel.

1. H1, rouge obligatoire avant le fix. Variante : l'étape 3 devient "écrire le test du critère, l'exécuter, coller la sortie ROUGE ; puis corriger et coller la sortie VERTE". Effet attendu : moins de tests qui passent déjà, moins de faux Done, +3 à +6 pts de pass@1 sur les tickets de bug (appui : Agentless +6,3 pts, SWT-Bench 15,9 à 18,5 % de tests valides). Coût : +20 à +40 % tokens (INFÉRÉ). Bruit : moyen ; mesurer aussi le taux de tests fail-to-pass, moins bruité que le pass@1. Rust : la compilation rend le "rouge" souvent une erreur de compilation, à distinguer d'un échec d'assertion.
2. H2, sortie Stopped explicite face à un conflit test/ticket. Ajouter : "si un test existant contredit le ticket, ne le modifie pas : Stopped avec la contradiction". Effet attendu : forte baisse de la triche sur des tâches pièges (appui : ImpossibleBench 54 vers 9 % pour GPT-5, effet plus faible chez Claude), perte nulle sur les tâches normales. Coût : quasi nul. Bruit : faible sur la métrique triche si le banc contient 5 à 10 tâches conflictuelles construites ; sans ces tâches, l'effet est invisible.
3. H3, preuve collée dans le message final. Variante : "Done" exige, par critère, la commande et les 5 dernières lignes de sa sortie. Effet attendu : baisse des faux Done, pass@1 inchangé ou +1 à +3 pts (appui OFFICIEL Claude Code, pas de chiffre). Coût : faible. Bruit : faible sur le taux de faux Done, élevé sur pass@1.
4. H4, relecteur frais en lecture seule contre les critères vs aucune relecture (et vs "relis ton diff" dans le même contexte). Effet attendu : relecteur frais +2 à +5 pts et moins de critères oubliés ; relecture même contexte : 0 ou négatif (appui : 2310.01798, Olausson, consigne "skip style"). Coût : +30 à +60 % tokens (INFÉRÉ). Bruit : élevé, le gain attendu est proche du seuil détectable ; mesurer les critères manqués détectés par les tests cachés.
5. H5, retry borné sur le check. Variante : "si le check échoue, corrige et relance, au plus 3 fois, puis Stopped" vs base sans boucle explicite. Effet attendu : + plusieurs pts sur les tâches où le premier essai casse le lint/type (appui : Aider 52 vers 88 %, Retry sur HumanEval), mais hausse possible de la triche (33 vers 38 % avec soumissions multiples). Coût : jusqu'à x2 sur les tâches en échec. Bruit : moyen ; croiser avec la métrique triche.
6. H6, retrait de l'étape TODO. Variante : supprimer l'étape 2, garder la preuve à l'étape 5 au fil de l'eau. Effet attendu avec un modèle frontière : pass@1 inchangé (+/-2 pts), tokens -5 à -20 % (appui : 2609.20804, plan utile surtout aux modèles faibles). Risque : la ligne "entrée hostile / chemin public" disparaît avec la TODO, donc mesurer à part les tests cachés de sécurité. Bruit : élevé, l'effet attendu est dans le bruit ; c'est un test de non-régression (équivalence), pas de gain.
7. H7, AGENTS.md : aucun / minimal (commandes de check et de test unitaire seulement) / complet. Effet attendu : correction identique (appui : Gloaguen, Khatri), coût : complet +15 à +20 % vs minimal ; minimal peut réduire les lancements aveugles de la suite complète (Khatri : 3,67 vers 1,67 par cellule, exploratoire). Bruit : élevé sur la correction, faible sur tokens et nombre de lancements du check.
8. H8, reformulation positive et sans emphase. Variante : chaque interdit de la base et des fichiers de contexte réécrit en action à faire avec sa raison, sans MUST/CRITICAL. Effet attendu : petit, 0 à +2 pts, moins de sur-déclenchement (lancer le check complet à chaque micro-édition) (appui OFFICIEL Anthropic ; étude 2611.04367 : conditionnel moins suivi). Coût : nul. Bruit : très élevé sur pass@1 ; mesurer plutôt l'adhérence à des marqueurs vérifiables (ex. ordre test puis code dans l'historique d'outils), et noter que l'adhérence baisse au fil de la session (OR 0,944 par fonction, McMillan).

Remarque : H2 et H3 se mesurent sur des métriques secondaires peu bruitées et coûtent presque rien ; ce sont les meilleurs premiers tests. H4 et H6 demandent le plus de runs pour conclure.
