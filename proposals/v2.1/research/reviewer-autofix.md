# Correction automatique par le reviewer : ce que disent et mesurent les outils

Date de collecte : 2026-12-12. Toutes les pages ont été lues ce jour (WebFetch) sauf mention "via recherche" (chiffre relayé par un résultat de recherche ou un article secondaire, page primaire non lue).

Légende : **OFFICIEL** = page, doc, blog ou changelog de l'éditeur. **TIERS** = étude indépendante ou article académique. **INFÉRÉ** = raisonnement de l'auteur de ce document, pas une source.

Trois modes d'action sont distingués partout :

- **Flag** : commentaire seul, aucun code proposé.
- **Suggestion** : patch proposé (bloc "suggested change", bouton "Apply/Commit"), un humain l'applique.
- **Commit** : l'outil pousse lui-même un commit sur la branche, ou ouvre une branche/PR empilée.

---

## 1. Cursor Bugbot (Autofix)

**Ce qu'il fait (OFFICIEL)**
- Bugbot commente le PR ; Autofix lance des Cloud Agents "on their own machines to test changes and propose fixes directly on your PR". Par défaut, un commentaire avec aperçu du patch, à fusionner par une commande `@cursor` ; option pour pousser directement sur la branche. https://cursor.com/changelog/02-26-26
- Trois modes : Off, "Create New Branch" (marqué recommandé), "Commit to Existing Branch". Une check séparée "Cursor Bugbot Autofix" ne rend que `success` ou `neutral`. https://cursor.com/docs/bugbot (redirige vers https://docs.grok.com/build/agents-window/bugbot)

**Chiffres (OFFICIEL)**
- "over 35% of Bugbot Autofix changes are merged into the base PR". https://cursor.com/changelog/02-26-26 et https://cursor.com/blog/bugbot-autofix
- Taux de résolution (bugs signalés résolus avant merge) : 52 % vers 76 %. https://cursor.com/blog/bugbot-autofix ; puis 78 % (changelog du 8 avril 2026, via recherche : https://cursor.com/changelog/04-08-26).
- Définition du taux de résolution : "an AI-powered judge that checks, at merge time, which Bugbot-reported issues actually got fixed in the final diff" ; environ 40 expériences ; plus de deux millions de PR revus par mois. https://forum.cursor.com/t/building-a-better-bugbot/149040
- Taux de faux positifs : non publié (seulement "fewer false positives").

**Garde-fou de boucle (OFFICIEL)**
- Mode "Commit to Existing Branch" : "max 3 attempts per PR to prevent loops". https://docs.grok.com/build/agents-window/bugbot
- Re-revue par Bugbot de ses propres commits Autofix : non documentée. "Verify its own findings" figure dans les plans futurs, pas dans l'existant. https://cursor.com/blog/bugbot-autofix

**INFÉRÉ** : la résolution de 76 % est mesurée par un juge LLM, pas par des humains ; et 35 % de merge des patchs Autofix veut dire qu'environ deux patchs sur trois ne sont pas pris tels quels.

---

## 2. GitHub Copilot Autofix (code scanning) et Copilot code review

### 2a. Copilot Autofix (CodeQL)

**Ce qu'il fait (OFFICIEL)** : suggestion inline sur le PR ou l'alerte, jamais committée automatiquement ; le développeur doit "dismiss, edit, or commit". Pour une alerte existante : "Generate fix" puis "Create PR with fix". https://docs.github.com/en/code-security/code-scanning/managing-code-scanning-alerts/responsible-use-autofix-code-scanning ; https://github.blog/news-insights/product-news/secure-code-more-than-three-times-faster-with-copilot-autofix/

**Chiffres (OFFICIEL)**
- Bêta mai à juillet 2024 : médiane 28 min pour committer un fix Autofix contre 1,5 h à la main ; XSS 22 min contre près de 3 h ; injection SQL 18 min contre 3,7 h. https://github.blog/news-insights/product-news/secure-code-more-than-three-times-faster-with-copilot-autofix/
- Lancement mars 2024 : couvre "more than 90% of alert types" en JS, TS, Java, Python ; remédie "more than two-thirds" des vulnérabilités trouvées "with little or no editing" (via recherche). https://github.blog/security/vulnerability-research/found-means-fixed-introducing-code-scanning-autofix-powered-by-github-copilot-and-codeql/
- Juin 2025 : alertes avec autofix fermées en 15,6 h contre 17,4 h sans (via recherche ; populations différentes, pas comparable). https://github.blog/changelog/2025-06-17-mean-time-to-remediate-metric-for-codeql-pull-request-alerts-now-included-on-the-security-overview-dashboard
- Taux d'acceptation des suggestions : non publié. Banc de test interne : "over 2,300 alerts", résultats qualitatifs seulement.

**Risques documentés (OFFICIEL)** : non déterministe ; erreurs de syntaxe, mauvais emplacement, changement sémantique, fix partiel, nouvelle vulnérabilité ; noms de paquets inventés ; fichiers tronqués. Mitigations : acceptation humaine explicite, suggestions qui échouent aux tests internes non affichées, CI recommandée sur le PR. https://docs.github.com/en/code-security/code-scanning/managing-code-scanning-alerts/responsible-use-autofix-code-scanning

### 2b. Copilot code review

**Ce qu'il fait (OFFICIEL)**
- Suggestions applicables une par une ou groupées en un commit, jamais committées automatiquement. https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review
- Bouton "Fix with Copilot" (ex "Implement suggestion") : passe la main au Copilot cloud agent, qui applique sur le PR ou ouvre un nouveau PR vers la branche ; "Fix batch with Copilot" pour plusieurs commentaires. https://github.blog/changelog/2026-05-19-easily-apply-copilot-code-review-feedback-with-copilot-cloud-agent/

**Chiffres (OFFICIEL)** : feedback actionnable dans 71 % des revues, rien dans les 29 % restants ; environ 5,1 commentaires par revue ; modèle de raisonnement plus fort : +6 % de feedback positif pour +16 % de latence ; refonte agentique : +8,1 % de feedback positif. https://github.blog/ai-and-ml/github-copilot/60-million-copilot-code-reviews-and-counting/
- Taux d'application des suggestions : non publié. Garde-fou de boucle : non documenté.

**INFÉRÉ** : chez GitHub, le reviewer ne commit jamais ; le commit passe par un clic humain ou par un autre agent (cloud agent) déclenché par un humain.

---

## 3. CodeRabbit (Fix comments, Autofix, suggestions committables)

**Ce qu'il fait (OFFICIEL)**
- `@coderabbitai fix comments` : un agent de code applique les fils non résolus et commit sur la branche ; variante `stacked pr` qui ouvre un PR séparé. Entrée : les blocs "Prompt for AI Agents" des fils non résolus ; fils sans instruction ignorés. Autofix (`@coderabbitai autofix`) continue de corriger le PR automatiquement. https://docs.coderabbit.ai/finishing-touches/autofix
- Vérification : "repository setup and build verification" ; les tests ne sont pas mentionnés ; "even if verification fails, Autofix still delivers the generated changes" ; "nothing merges automatically". https://www.coderabbit.ai/blog/you-don-t-need-to-implement-that-autofix-will
- Limites : pas sur les PR de forks (GitHub), sortie sans changement si conflit, limité en débit. https://docs.coderabbit.ai/finishing-touches/autofix
- Historique : fixes faciles en commit en un clic, plus difficiles via "Fix with AI" (page partenaire, via recherche). https://tailwindcss.com/partners/coderabbit

**Chiffres** : non publié par l'éditeur. **TIERS** : l'action open source `coderabbitai/ai-pr-reviewer` (niveau hunk) a 19,2 % de commentaires suivis d'un changement, le meilleur des 4 outils étudiés (voir §12). https://arxiv.org/html/2508.18771v2

**Garde-fou de boucle** : non documenté (ni nombre max de rounds, ni règle sur la re-revue de ses propres commits). Seul contrôle : résoudre un fil l'exclut.

---

## 4. Qodo (Merge, PR-Agent)

**Ce qu'il fait (OFFICIEL)** : "Small, single-file fixes get a one-click 'Apply Suggestion' button; larger fixes come with an Agent prompt you can hand to an AI coding tool" ; "let Qodo apply the fix directly" ; re-revue par commit possible, Qodo met à jour le même commentaire. https://docs.qodo.ai/code-review
- Ancien mécanisme d'auto-réflexion : le modèle notait et reclassait ses propres suggestions ; depuis 0.51, `/improve` lance `/review` et ces réglages sont retirés. https://github.com/qodo-ai/pr-agent/blob/main/docs/docs/core-abilities/self_reflection.md
- Chiffres éditeur : non publié.

**TIERS** : "Automated Code Review In Practice" (ICSE-SEIP 2025, Beko), outil basé sur Qodo PR-Agent, 4 335 PR dont 1 568 revus automatiquement : 73,8 % des commentaires marqués résolus ; durée moyenne de fermeture des PR de 5 h 52 à 8 h 20 ; amélioration de qualité jugée mineure par les praticiens. https://arxiv.org/abs/2412.18531

**INFÉRÉ** : Qodo explicite une règle de taille de patch (mono-fichier petit = un clic ; sinon prompt délégué).

---

## 5. Sourcery

**OFFICIEL** : IDE : action "Apply fix" ou résolution sans appliquer. https://docs.sourcery.ai/ide/reviews-in-the-ide/ ; PR GitHub : commentaires de type suggestion "where applicable". https://www.sourcery.ai/changelog/2024-05-11 ; CLI `--fix` pour appliquer automatiquement (règles déterministes, via recherche). https://pypi.org/project/sourcery/1.24.0
- Chiffres : non publié. Garde-fous de boucle : non publié.

---

## 6. Graphite (Diamond, devenu Graphite Agent)

**OFFICIEL**
- Chaque commentaire : problème, pourquoi c'est important, "concrete fix suggestion" que l'on peut committer ; tableau de bord du % de suggestions acceptées, issues acceptées (ayant mené à un changement), taux de downvote ; PR non analysé au-delà de 200 000 caractères. https://graphite.com/docs/ai-review-comments
- Étude de cas Anthropic : 67 % des suggestions ont mené à un changement de code ; 96 % de feedback positif ; feedback actionnable sur environ un PR sur cinq ; feedback de 1 h à 90 s. https://claude.com/customers/graphite
- Autres chiffres éditeur, via recherche : environ 52 % d'acceptation des commentaires Diamond (contre 45 à 50 % pour les humains selon l'orateur), transcript non daté https://lawwu.github.io/transcripts/transcript_H6MrR5NbTZA.html ; faux positifs "under 3%" (lancement Product Hunt, sans méthode) https://www.producthunt.com/p/graphite/graphite-reviewer
- Commit autonome : non (suggestion committable par un humain). Garde-fou de boucle : non publié.

---

## 7. Claude Code (Code Review managé, /code-review --fix, PR Steward, GitHub Action)

**Code Review managé (OFFICIEL)**
- Flag seul : accès lecture seule au dépôt, "a review doesn't push commits" ; ne construit ni n'exécute le code ; pipeline trouver, vérifier (filtre des faux positifs), classer, poster ; sévérités Important, Nit, Pre-existing. https://code.claude.com/docs/en/code-review
- Chiffres internes Anthropic : PR avec commentaires substantiels de 16 % à 54 % ; PR de plus de 1 000 lignes : 84 % avec findings, 7,5 en moyenne ; moins de 50 lignes : 31 %, 0,5 en moyenne ; "less than 1% of findings are marked incorrect" ; environ 20 min par revue ; 15 à 25 $ en moyenne. https://claude.com/blog/code-review
- Re-revue bornée : une revue déclenchée par un push se concentre sur ce qui a changé et poste moins de nits ; résout ses propres fils quand le problème est jugé corrigé ; lit les réponses et "can resolve the thread or post one follow-up reply" ; garde le résultat antérieur ("Code review not repeated, earlier findings still open" ou "skipped, no new changes") si le diff ajoute et retire les mêmes lignes ; une seule relance automatique après interruption ; les bots ne peuvent pas déclencher de revue par commentaire. https://code.claude.com/docs/en/code-review-pull-requests

**PR Steward (OFFICIEL)** : agent distinct du reviewer qui pousse des commits : sur les findings Code Review marqués **Important** seulement ; pour les findings optionnels "Replies and resolves the thread. Doesn't push for these alone" ; petites demandes de revue humaine = commit et résolution ; demandes larges ou de design = réponse sans push ; checks en échec corrigés seulement si la cause est dans le code touché par le PR ; job flaky relancé une fois ; n'approuve ni ne merge. Arrêt par label ou `@claude stop` ; après un revert, "PR Steward can make the same fix again", donc l'arrêter d'abord. Nombre max de tentatives : non publié. https://code.claude.com/docs/en/pr-steward ; https://code.claude.com/docs/en/pr-steward-pull-requests

**/code-review local (OFFICIEL)** : rapport seul par défaut ; `--fix` applique les findings au working tree après la revue, sous le mode de permission ; à effort `low`, moins de findings et moins de faux positifs ; l'ancienne commande `/simplify` "applied fixes by default" avant v2.1.147, la recherche de bugs est passée à rapport par défaut avec `--fix` en option ; après correction, chaque finding est marqué fixed, skipped ou no change needed. https://code.claude.com/docs/en/code-review-local

**GitHub Action** : exécution de Claude dans sa propre CI, comportement de fix et de push à construire soi-même. https://code.claude.com/docs/en/code-review

**INFÉRÉ** : Anthropic sépare nettement les rôles : le reviewer ne pousse jamais, un agent distinct corrige, et seulement la classe "Important".

---

## 8. Devin Review (Cognition)

**OFFICIEL**
- Sans Auto-Fix : commentaires inline. Avec Auto-Fix : "Devin proposes code changes and can push fix commits directly to the PR branch", seulement sur les PR issus de sessions Devin. https://docs.devin.ai/use-cases/gallery/devin-review-autofix
- Blog : boucle "The agent writes. The reviewer catches. Bot triggers fire. Fixes get applied automatically. CI runs clean." ; "No human in the loop for mechanical fixes" ; humains pour architecture, produit, cas limites ; titre : "massively increased our internal token spend". Pas de chiffres, pas de condition d'arrêt explicite. https://cognition.com/blog/closing-the-agent-loop-devin-autofixes-review-comments
- Garde-fou de boucle : par défaut Devin ignore les commentaires de bots "to prevent infinite feedback loops" ; le mode "tous les bots" "may cause infinite loops" ; liste blanche de bots recommandée (via recherche, page primaire listée). https://docs.devin.ai/product-guides/bot-comment-settings
- Devin Review 2.0 : coût par PR -82 %, 0,25 à 0,75 $, 1,32 bug par PR (article secondaire relayant Cognition, non vérifié). https://hermes-ai.net/news/cognition-slashes-devin-review-2-0-costs-by-82-per-pull-request/

---

## 9. Greptile

**OFFICIEL** (v3 vers v4, A/B test d'environ un mois, "hundreds of thousands of PRs", "addressed" jugé par LLM-as-judge) : commentaires traités par PR 0,92 vers 1,60 ; % de commentaires traités par l'auteur 30 % vers 43 % ; réponses positives 0,31 vers 0,52 ; upvotes 0,05 vers 0,08. Aucune fonction d'autofix décrite sur cette page. https://www.greptile.com/blog/greptile-v4
- Suggestions de fix sur demande via `@greptileai` (TIERS, article PullFlow, via recherche). https://dev.to/pullflow/greptile-smarter-code-reviews-through-codebase-aware-ai-258a
- Garde-fou de boucle : non publié.

---

## 10. Ellipsis

**OFFICIEL** : "posts one comment-only review per run" ; ne pousse pas de commit ; chaque push ne relit que les commits non revus ; un agent de "recheck" résout les commentaires corrigés ou répondus ; un push sans rien de nouveau ne lance rien ; bloque seulement si le commentaire est classé high ou critical et tracé ou reproduit ; budget de session configurable. https://www.ellipsis.dev/docs/code-review
- Chiffres : non publié.

---

## 11. Amazon Q Developer (GitHub)

**OFFICIEL** : revue automatique à l'ouverture ou réouverture du PR seulement, "not triggered by subsequent commits" ; chaque finding avec un fix suggéré à committer par l'humain ("Commit suggestion") ; un commentaire `/q <demande>` fait committer l'agent sur la branche ; `/q review` relance une revue complète ; quota de lignes par mois. Fin de support le 30 janvier 2027, plus d'installation depuis le 18 novembre 2026 (remplacé par Kiro). https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/github-code-reviews.html
- Chiffres : non publié.

**INFÉRÉ** : l'absence de re-revue automatique sur les commits suivants est en soi une borne de boucle (une revue auto par PR).

---

## 12. Littérature académique et industrielle

| Étude | Résultat clé | Source |
|---|---|---|
| Google, "Resolving Code Review Comments with ML" (ICSE-SEIP 2024) | Les auteurs traitent 7,5 % de tous les commentaires de revue en appliquant une édition ML (version initiale : près de 5 %). Hors ligne : 52 % des commentaires traités à précision cible de 50 %. 40 à 50 % des éditions prévisualisées sont appliquées. C'est **l'auteur** qui prévisualise et applique, pas le reviewer. | TIERS (industriel) https://research.google/blog/resolving-code-review-comments-with-ml/ ; https://research.google/pubs/resolving-code-review-comments-with-machine-learning/ |
| Meta, "AI-Assisted Fixes to Code Review Comments at Scale" (MetaMateCR, FSE 2026 industry) | Patchs montrés aux reviewers : TimeInReview +5,5 % (p=.029), "reviewers were checking the AI patches". Patchs montrés aux auteurs et repliés pour les reviewers : régression disparue (+0,42 %, non significatif), acceptation stable (10,53 % contre 10,71 %). Modèle final : ActionableToApplied 19,75 % (GPT-4o 10,53 %). Exact match hors ligne 68 %. Conclusion : les reviewers ne devraient sans doute pas porter la correction. | TIERS (industriel) https://arxiv.org/html/2507.13499v1 |
| Sun et al., "Does AI Code Review Lead to Code Changes? A Case Study of GitHub Actions" (2025) | 16 actions, plus de 22 000 commentaires, 178 dépôts. Commentaires humains suivis d'effet : 60 % ; IA : 0,9 % à 19,2 %. Niveau hunk 6,5 à 19,2 %, niveau fichier 0,9 à 4,2 %. Plus la part de code dans le commentaire est forte, plus il est suivi (23,2 % si plus de la moitié est du code, 4,2 % sans code). Déclenchement manuel 14,4 % contre automatique 9,0 % (non significatif globalement). | TIERS https://arxiv.org/html/2508.18771v2 |
| Cihan et al., "Automated Code Review In Practice" (ICSE-SEIP 2025) | 73,8 % des commentaires résolus ; fermeture des PR de 5 h 52 à 8 h 20. | TIERS https://arxiv.org/abs/2412.18531 |
| Li et al., CodeReviewer (2022) | Raffinement de code : exact match 30,32 % (CodeT5 24,41 %). | TIERS https://arxiv.org/abs/2203.09095 |
| Olausson et al., "Is Self-Repair a Silver Bullet for Code Generation?" (ICLR 2024) | Gains de l'auto-réparation modestes et inégaux une fois le coût compté ; goulot = qualité du feedback du modèle sur son propre code ; feedback humain expert : 1,58 fois plus de programmes réparés ; mieux vaut diversifier les essais initiaux que multiplier les rounds de réparation. | TIERS https://arxiv.org/abs/2306.09896 |

---

## 13. Synthèse

### Politique vers laquelle les acteurs convergent

1. **Le reviewer signale, il ne commit pas lui-même.** Code Review d'Anthropic (lecture seule), Copilot code review, Ellipsis, Greptile, Graphite et Amazon Q ne poussent pas de commit depuis le reviewer (OFFICIEL, §2, 6, 7, 9 à 11). Le commit autonome existe, mais il est confié à un **agent distinct** (PR Steward, Copilot cloud agent, Cloud Agent Cursor, coding agent CodeRabbit, Devin) et déclenché par opt-in ou par un humain. Meta en donne une raison mesurée : montrer le patch au reviewer allonge la revue de 5,5 % parce qu'il se sent tenu de le vérifier (TIERS, §12).
2. **La suggestion est le mode par défaut ; un humain applique.** Copilot Autofix, Copilot code review, Graphite, Qodo, Amazon Q et Sourcery proposent un patch applicable en un clic, jamais auto-committé (OFFICIEL). Bugbot propose par défaut une branche séparée ou un aperçu, et le commit direct est une option (OFFICIEL, §1). Claude Code a fait passer sa commande de recherche de bugs de "fix par défaut" à "rapport par défaut, `--fix` en option" (OFFICIEL, §7).
3. **Conditions documentées pour aller jusqu'au commit :**
   - *Classe de défaut* : seulement les findings "Important" ; pas de push pour les nits seuls (PR Steward) ; correctifs "mécaniques" (lint, CI, bug local) oui, architecture ou design renvoyés à l'humain (PR Steward, Devin) (OFFICIEL).
   - *Taille du patch* : petit et mono-fichier = un clic ; plus gros = prompt délégué à un agent (Qodo) ; petites demandes = push, demandes larges = réponse sans push (PR Steward) (OFFICIEL).
   - *Vérification* : build (CodeRabbit), tests en VM (Bugbot), suggestions qui échouent aux tests internes masquées (Copilot Autofix) (OFFICIEL). Mais CodeRabbit livre même si la vérification échoue, et aucun éditeur ne publie le taux de fixes qui passent la CI. "Tests verts obligatoires avant commit" n'est donc **pas** une norme établie (INFÉRÉ).
   - *Périmètre* : seulement le code touché par le PR (PR Steward) ; seulement les PR issus de ses propres sessions (Devin Auto-Fix) (OFFICIEL).
4. **Chiffres d'efficacité disponibles (tous éditeur sauf mention)** : patchs Bugbot Autofix mergés à plus de 35 % ; suggestions Graphite suivies d'un changement à 67 % ; commentaires Greptile traités à 43 % ; commentaires Qodo résolus à 73,8 % (TIERS) ; éditions ML Google appliquées à 40 à 50 % des aperçus (TIERS) ; patchs Meta appliqués à 19,75 % des cas actionnables (TIERS) ; commentaires d'actions IA open source suivis d'effet entre 0,9 % et 19,2 %, contre 60 % pour les humains (TIERS). Ces métriques ne sont pas comparables entre elles : juge LLM ou humain, dénominateurs différents (INFÉRÉ).

### Règle de boucle bornée qui ressort

Garde-fous publiés : Bugbot "max 3 attempts per PR to prevent loops" (OFFICIEL) ; Devin ignore les commentaires de bots par défaut "to prevent infinite feedback loops" (OFFICIEL) ; Claude Code Review : re-revue incrémentale du seul diff nouveau, une réponse de suivi au plus par fil, pas de nouvelle revue si le diff est identique, bots exclus des déclencheurs, une relance automatique au plus (OFFICIEL) ; Ellipsis et Amazon Q : jamais deux revues du même commit (OFFICIEL). Olausson et al. montrent que des rounds supplémentaires d'auto-réparation rapportent peu (TIERS).

Règle composite (INFÉRÉ) : **au plus 3 tentatives de correction par PR ; la re-revue ne porte que sur le diff du fix ; un finding non résolu après la borne remonte à un humain ; le reviewer et le correcteur sont des agents distincts, et le correcteur n'obéit pas aux commentaires de bots non listés ; aucune nouvelle revue sur un diff identique.**

### Trois hypothèses testables (banc : diff à défauts connus, reviewer en flag seul puis variantes qui corrigent)

**H1 (classe x mode).** Sur les défauts locaux et mécaniques (null check, off-by-one, ressource non fermée), la variante "reviewer qui corrige" obtient un taux de défauts corrigés au moins égal à "flag + correction par l'auteur-agent", sans plus de régressions. Sur les défauts de design ou multi-fichiers, elle introduit plus de régressions (tests cachés en échec). Mesures : rappel des défauts connus, % de fixes qui passent les tests cachés, régressions nouvelles par classe. Ancrage : PR Steward et Devin limitent le push aux corrections mécaniques ou Important ; Qodo à la taille du patch.

**H2 (taille de patch et tests).** Le taux de fixes corrects (tests cachés verts, aucune régression) baisse de façon monotone avec la taille du patch du reviewer ; un portail "tests verts avant commit" relève la précision des fixes committés au prix d'une couverture plus faible. Seuil prédit : sous environ 10 lignes mono-fichier, précision au moins égale à celle de l'auteur-agent. Mesures : précision et couverture par tranche de taille, avec et sans portail. Ancrage : Qodo (mono-fichier = un clic), CodeRabbit (livre même si la vérification échoue), Copilot Autofix (masque les fixes qui échouent).

**H3 (boucle bornée).** Dans une boucle revue, fix, re-revue, le gain marginal de défauts résolus au-delà du 2e ou 3e round est proche de zéro tandis que les régressions et le coût en tokens augmentent ; un reviewer qui re-revoit ses propres fixes valide plus souvent un fix faux qu'un reviewer frais (instance ou modèle différent). Mesures : défauts résolus, régressions et tokens par round (1 à 5) ; taux d'acceptation de fixes volontairement faux selon que le re-revieweur est l'auteur du fix ou non. Ancrage : borne de 3 de Bugbot, Olausson et al. (goulot du feedback sur son propre code), séparation reviewer/correcteur chez Anthropic, Meta (le reviewer qui vérifie des patchs ralentit).
