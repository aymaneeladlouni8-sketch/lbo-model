# lbo-model
Modèle LBO (Leveraged Buyout) - structuration de dette, projection de cash flows, calcul du TRI et du multiple

Un modèle Python qui simule le rachat d'une entreprise par effet de levier, c'est-à-dire financé majoritairement par de la dette. C'est le modèle emblématique du private equity et des opérations de fusion-acquisition.

 Objectif

Un LBO consiste à acheter une entreprise en apportant peu de fonds propres et en empruntant le reste. Pendant la période de détention, les bénéfices de l'entreprise remboursent progressivement la dette. À la revente, comme la mise de départ était faible, le rendement de l'investisseur est démultiplié. C'est l'effet de levier, qui amplifie les gains mais aussi les pertes, ce qui en fait une opération à la fois puissante et risquée.

 Ce que fait le modèle

Le programme valorise d'abord l'entreprise à l'achat à partir d'un multiple d'EBITDA, la méthode standard en private equity, puis structure le financement entre dette et fonds propres. Il projette ensuite l'EBITDA année par année et simule le remboursement de la dette grâce aux cash flows générés. À la sortie, il valorise l'entreprise à la revente, rembourse la dette restante et calcule le rendement de l'investisseur selon les deux mesures de référence du secteur : le multiple sur la mise initiale et le taux de rendement interne.

 Résultats

Sur l'opération de référence, l'entreprise est achetée 400 M (8 fois son EBITDA de 50 M), financée à 60% par la dette. Grâce à la croissance de l'EBITDA et au désendettement progressif, l'investisseur récupère 472.7 M à la sortie contre une mise de départ de 160 M, soit un multiple de 2.95 fois et un taux de rendement interne de 24.2%. Ces niveaux correspondent aux objectifs réels visés par les fonds de private equity.

![Résultats du LBO](lbo_resultats.png)

Le graphique de gauche montre le désendettement progressif au fil des années, et celui de droite la création de valeur entre la mise de départ et la valeur récupérée à la sortie.

 L'effet de levier et son risque

Le LBO ne crée de la valeur que si l'entreprise maintient ou améliore sa rentabilité. Si l'EBITDA se dégrade, l'entreprise peut ne plus parvenir à rembourser sa dette, et le levier qui amplifiait les gains amplifie alors les pertes. C'est pourquoi les fonds ciblent des entreprises aux cash flows stables et à fort potentiel d'amélioration, et exigent un rendement élevé en contrepartie du risque pris.

 Concepts appliqués

EBITDA, multiple de valorisation, structure de financement dette et fonds propres, effet de levier, projection de cash flows, désendettement, valeur de sortie, taux de rendement interne (TRI) et multiple sur investissement (MoM).

 Technologies

Python 3, avec NumPy et numpy-financial pour le calcul du TRI, et Matplotlib pour la visualisation.

 Comment lancer

```
pip install numpy numpy-financial matplotlib
python lbo_model.py
```

Le programme affiche les résultats en console et génère l'image lbo_resultats.png.

Projet réalisé dans le cadre de mon parcours en Finance (M2, ENCG Fès).
