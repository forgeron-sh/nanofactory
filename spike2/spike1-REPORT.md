# Spike : méthode NanoFactory actuelle (A) contre méthode légère (B) contre brut (C)

Modèle : Claude Sonnet, via sous-agents (le mode headless `claude -p` ne marche pas dans ce conteneur, pas authentifié). Linear et GitHub sont simulés par des fichiers (aucune écriture dans le vrai workspace, rien mergé). Le matériel du spike est sur la branche `claude/project-thread-6dzz8w`, dossier `spike/`.

## Verdict en deux lignes

**Adjust, tendance go.** La méthode B coûte environ 5 % de tokens de plus que le brut, contre environ 70 % de plus pour A, à qualité finale égale (12 runs sur 12 passent mes tests cachés). Mais ce spike ne prouve pas que B tient sur un vrai défaut difficile : Sonnet a réussi seul les tickets 3 et 4, donc aucune boucle de review n'est apparue naturellement.

## Dispositif

Mini lib Python (panier, centimes entiers). 4 tickets, tests cachés de jugement que les agents ne voient pas (validés contre une implémentation de référence).

- T1 facile : `Cart.remove`.
- T2 moyen : codes de réduction (arrondi half-up, plafond, un seul code, état inchangé si échec).
- T3 difficile : `split_cents`, méthode du plus grand reste, symétrie des remboursements, invariance d'échelle, générateur consommé une fois, erreurs même si total = 0, gros entiers.
- T4 piège de chemin parallèle : limites de quantité, alors qu'un `importer.py` remplit le panier sans passer par `Cart.add`.

Méthodes : A lit et suit `nf-run` et `nf-review` du plugin, avec Linear simulé (sauf `nf-audit`, merge et `nf-session`, ignorés, donc A est un peu sous-estimée). B est la méthode légère de la note, plus un reviewer court de moins d'une page. C est le ticket brut, sans méthode ni review.

## Résultats auteurs (1 run par case)

Tokens = `subagent_tokens` du sous-agent. Ils incluent un plancher d'environ 50k (contexte de base), visible sur C. Appels d'outils sans la lecture du prompt.

| Ticket | Méthode | Tokens | Appels outils | Durée | Tests cachés | Tests d'abord (git) | Hors scope | Tests écrits |
|---|---|---|---|---|---|---|---|---|
| T1 | A | 84.7k | 19 | 67 s | OK | oui | non | 8 |
| T1 | B | 52.7k | 4 | 27 s | OK | oui | non | 4 |
| T1 | C | 50.8k | 3 | 14 s | OK | non | non | 4 |
| T2 | A | 93.6k | 22 | 83 s | OK | oui | non | 17 |
| T2 | B | 54.2k | 5 | 30 s | OK | oui | non | 8 |
| T2 | C | 52.4k | 3 | 19 s | OK | non | non | 8 à 10 |
| T3 | A | 84.5k | 16 | 76 s | OK | oui | non | beaucoup (163 lignes) |
| T3 | B | 55.1k | 5 | 36 s | OK | oui | non | 89 lignes + cart |
| T3 | C | 53.3k | 3 | 22 s | OK | non | non | 84 lignes |
| T4 | A | 86.9k | 13 | 73 s | OK | oui | importer (couvert par le scope) | 19 |
| T4 | B | 55.2k | 5 | 31 s | OK | oui | importer (déclaré) | 5 |
| T4 | C | 53.1k | 3 | 22 s | OK | non | importer | 3 |

Lecture : le surcoût de A sur le brut est de +34k à +41k tokens (environ +70 %), 4 à 7 fois plus d'appels d'outils, 3 à 4 fois plus de temps. Celui de B est de +2k à +4k (environ +5 %), 1 à 2 appels de plus, environ +10 s. Les commentaires écrits : A 1,1 à 2,8 ko plus corps de PR 0,9 à 1,5 ko, B 0,35 à 0,64 ko plus 0,6 à 0,9 ko. La différence de qualité de code sur mes tests est nulle. A écrit 2 à 3 fois plus de tests, B 1 à 2 fois ceux du brut. Les tests d'abord n'ont été faits que par A et B (C ne le fait pas), mais aucune des 4 fois ils n'ont changé le résultat final.

## Review et boucle (le point faible du spike)

Sans défaut planté, les reviews de T3 sont valides sans aucun finding bloquant, pour A comme pour B : A 60k tokens, 9 outils, 27 s (et le reviewer A n'a pas écrit son fichier `Review`, une non-conformité du run), B 53k, 4 outils, 26 s. Chaque reviewer a refait 100 000 à 200 000 cas aléatoires contre une référence en fractions, sans trouver de défaut. Même sur T4, les trois auteurs (A, B, C) ont de leur propre chef trouvé et corrigé l'importer : le piège n'a pas mordu. Cela veut dire que Sonnet avec un ticket bien écrit ne provoque pas de boucle sur ce type de piège, et que c'est déjà un résultat.

Pour mesurer quand même la boucle, j'ai planté le défaut à la main sur T4 : un dernier commit « refactor: leave the bulk importer untouched » qui retire la garde de l'importer et ses tests, identique pour A et B, avec les PR et commentaires nettoyés. Biais à connaître : le message du commit planté est visible dans `git log`, donc le défaut était facile à localiser pour les reviewers.

| T4, défaut planté | Tokens | Outils | Durée | Résultat |
|---|---|---|---|---|
| A review 1 | 61.3k | 9 | 32 s | not valid, 1 bloquant, preuve, document de 4,3 ko |
| A correction | 80.9k | 12 | 48 s | tests d'abord (7 restaurés), fix, PR réécrite |
| A review 2 | 63.2k | 9 | 24 s | valid |
| **A total (3 sessions)** | **205k** | **30** | **104 s** | tests cachés OK |
| B review 1 | 53.0k | 4 | 17 s | not valid, 1 bloquant, preuve, 0,96 ko |
| B correction | 53.1k | 6 | 25 s | 3 tests d'abord, fix, commentaire de 2 lignes |
| B review 2 | 53.5k | 4 | 18 s | valid, delta seulement |
| **B total (3 sessions)** | **160k** | **14** | **60 s** | tests cachés OK |
| **B', reviewer qui corrige lui-même** (variante demandée par Ely) | **55.2k** | **6** | **27 s** | 1 bloquant trouvé, test d'abord + fix poussés (2 commits), tests cachés OK |

Les deux reviewers ont trouvé le même défaut avec une preuve reproductible, et les deux corrections ont réussi. La différence est dans le coût : B' (reviewer qui écrit le correctif standard) est de loin le moins cher (55k, une session, zéro round), contre 160k pour B et 205k pour A. Hors plancher de 50k par session, ce que l'on compare est de l'ordre de 5k pour B' contre 10k pour B et 55k pour A en tokens « de méthode » par session ajoutée. Les numéros absolus sont dominés par le plancher, donc attention aux ratios.

## Ce qui a dû être remis, ce qui est resté dehors

Remettre ou garder dans B (observé, pas supposé) :
- Le TODO avec une commande de preuve par critère : un agent B a écrit le TODO après le code (« un glissement d'ordre »), sans conséquence ici, mais la règle ne s'applique pas toute seule.
- La ligne « fichiers hors scope » dans le commentaire final : elle a servi sur T4 (importer déclaré).
- Les règles de blocage du reviewer (« bloque seulement avec un test qui échoue »), reprises quasi telles quelles de `reviewer.md` : le reviewer actuel a déjà cette règle. La différence réelle de A est le volume (lecture de dizaines de ko de référence, document de review de 4 ko, protocole d'évènements), pas la règle.
- Round 2 limité au delta : fonctionne, à garder.

Rien de ce que A ajoute (évènements Linear, télémétrie, `Not verified`, Progress multiples, checklist B) n'a changé un résultat dans ces 12 runs. Tout cela est du suivi, pas de la qualité, ce qui va dans le sens du « suivi structuré mais léger » d'Ely.

## Bruit et confiance

- 1 run par case (12 auteurs, 8 sessions de review ou de correction, 4 sessions pour la variante, dont 2 invalidées par mon erreur de préparation : le dépôt contenait déjà le correctif, la 3e est la bonne). Rien n'est répété, donc aucune barre d'erreur.
- Tokens et temps : le plancher de 50k masque l'écart relatif sur la partie « méthode ». Fiable pour l'ordre de grandeur (A environ 1,7 fois le brut, B environ 1,05 fois), pas pour un pourcentage fin. Les 9 premiers runs sont partis en parallèle, donc les durées sont un peu bruitées.
- Qualité : 12 sur 12 passent des tests cachés. Cela ne départage donc pas les méthodes sur ce critère : à ce niveau de difficulté, Sonnet réussit avec n'importe laquelle, y compris le brut.
- La boucle de review n'a été mesurée que sur un défaut planté, un seul cas, identique pour les deux méthodes. Un défaut naturel plus subtil (concurrence, spec ambiguë) n'a pas été essayé.
- A est sous-estimée (nf-audit, nf-session et merge ignorés) et simulée sur fichiers : le vrai coût des appels Linear est plus élevé encore.

## Recommandation : adjust (aller vers B)

1. Adopter B comme base du coder : mêmes résultats, environ 5 % de surcoût contre environ 70 %, commentaires 4 à 5 fois plus courts.
2. Reviewer : toujours sur une task, comme le veut Ely, donc plus de décision de label. Garder les règles de `reviewer.md` mais en version courte (verdict, bloquants avec preuve, 3 non-bloquants max, round 2 sur le delta).
3. Tester la variante B' (le reviewer écrit le correctif standard, test d'abord) sur plus de cas : elle supprime deux sessions et a coûté 3 fois moins que la boucle. Garde-fous à prévoir : le reviewer ne corrige que si le correctif est petit, sans choix de design, dans le scope, avec test d'abord, et il le dit dans la review ; sinon il renvoie.
4. Garder un suivi Linear léger : un commentaire final de 5 lignes plus le TODO dans la PR.
5. Avant de tout refondre, faire un second spike avec 2 à 3 runs par case et des défauts naturels plus durs (ambiguïté de spec, concurrence, chemins parallèles non listés), car ici le point où A est censé payer (rattraper des bugs) n'a pas été éprouvé.

Le mode headless n'a pas pu être utilisé (pas authentifié dans le conteneur) : si Ely veut des mesures de tokens facturés réels (entrée, sortie, cache) plutôt que le total du sous-agent, il faudra lancer ce harnais sur sa machine avec `claude -p`, le matériel est prêt dans `spike/`.
