# Factory Bench par rôle : premier échantillon

Rien n'est mergé, rien n'est écrit dans le vrai Linear. Sonnet pour toutes les mesures. Les nombres viennent de `results/roles/*.jsonl` et `report.py roles`.

## Ce que le banc faisait déjà, et ce qui manquait

Le coder était déjà noté seul (réussite avant review, coût de sa phase, vitesse, hors-scope, messages). Le reviewer n'était vu que sur les sorties des coders, donc jamais sur des défauts connus. L'auteur n'était pas évalué, et aucun mix n'était possible. Ajouté : cas de review figés (`reviews/`), évaluation des auteurs (`authors/`), commandes `bench case-prepare`, `bench case-validate` et `report.py roles`, README "Roles and mixes".

## Scores par rôle (0 à 10)

| Rôle | Variante | Score | Détail |
| --- | --- | --- | --- |
| Coder (avant review, 6 tâches, 2 runs) | raw | 9,1 | coût 9,1, vitesse 6,4 |
| | new | 8,8 | coût 8,8, vitesse 4,7, messages 9,3 |
| | old | 6,7 | coût 5,6, vitesse 2,6, messages 1,0 |
| Reviewer (5 diffs figés) | new | 10,0 | détection 2/2, aucune fausse alerte, 57,6k tokens par review |
| | old | 9,8 | détection 2/2, aucune fausse alerte, 62,8k tokens par review |
| Auteur (2 tâches, coder fixe new) | old (guide d'écriture) | 8,7 | le coder réussit 2/2 |
| | raw ("écris un ticket") | 4,3 | le coder réussit 1/2 |

## Ce que les mesures montrent

- **Auteur : le seul vrai écart du banc.** Pour ts-05, l'auteur brut cible `withoutBase` seulement, comme le rapport utilisateur ; le coder, fixe et identique, ne corrige donc pas `withBase` et échoue aux tests cachés. L'auteur avec le guide d'écriture a lu le dépôt, trouvé `withBase` et l'a écrit dans les critères ; le coder réussit. Sur rs-03, les deux tickets mènent à un succès. Un seul cas d'échec sur 2 tâches : c'est un signal, pas une preuve.
- **Coder** : même lecture que le premier rapport. Coût et messages séparent old et new, la réussite ne sépare rien.
- **Reviewer** : les deux versions trouvent les 2 défauts connus (fix partiel de `withoutBase` seul ; `String(input)` non protégé) et ne protestent pas sur le diff propre. new coûte 8 % de tokens de moins. Le score sature (10 contre 9,8) : il faut des défauts plus subtils pour les départager.
- **Les correctifs amont ne sont pas tous propres.** Sur 2 correctifs Rust officiels, les reviewers ont trouvé un vrai défaut : regression sur `\p{Lu}` et `[[:upper:]]` pour fd (trouvée par old et new), sortie fausse et panique pour ripgrep (old, confirmé à la main). Donc un test caché passant ne prouve pas qu'un diff est propre. Ces cas sont notés "real-finding" et exclus du calcul des fausses alertes.
- **Mix coder x reviewer** (4 reviews croisées sur les sorties du palier 4) : 8 reviews sur 8 concluent "valide" quelle que soit la combinaison, et la combinaison new, new est la moins chère (63k). Aucun mix ne se distingue ici, la matrice fonctionne mais les sorties à relire n'avaient pas de défaut.

## Matrice de mix proposée

Cellule = (auteur, coder, reviewer), chacun parmi old, new, raw. Cellules lancées : coder x reviewer 2 x 2 sur 2 tâches (4 reviews croisées), auteur x coder sur 2 tâches avec coder new (4 runs). Pas lancé : le cube complet. Coût estimé du cube 2 x 2 x 2 sur 3 tâches : environ 2 millions de tokens ; je ne l'ai pas lancé, c'est à décider. Lecture par effets principaux : on compare deux cellules qui diffèrent d'un seul rôle.

## Limites

- Peu de cas : 5 diffs de review, 2 tâches d'auteur, 1 run par cellule croisée. Aucun intervalle n'est calculé pour les rôles, seulement des décomptes.
- Le "propre" des diffs de review est incertain (voir plus haut) : un seul cas propre (ts-05) est sûr. Je n'ai pas réussi à fabriquer un défaut Rust par suppression d'un morceau du correctif ripgrep (tous les morceaux retirés ou cassaient la compilation ou ne changeaient pas les tests cachés).
- L'auteur "new" n'existe pas pour les tickets : la méthode new propose des auteurs de recherche et de design, pas de rédaction de ticket. J'ai donc comparé le guide d'écriture actuel au brut. Un banc d'auteurs de design et de recherche reste à écrire.
- Incident : la première série de reviews new a échoué parce que j'avais supprimé le dossier de la méthode (`/tmp/afterwt`) ; elle a été relancée, les chiffres ci-dessus sont ceux de la relance.
