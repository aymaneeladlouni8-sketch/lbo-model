"""
MODELE LBO - LEVERAGED BUYOUT
Auteur : Aymane El Adlouni

Ce programme modelise le rachat d'une entreprise par effet de levier, c'est
a dire finance majoritairement par de la dette. C'est le modele emblematique
du private equity.

Principe : un investisseur achete une entreprise en mettant peu de fonds
propres et en empruntant le reste. Pendant la periode de detention, les
benefices de l'entreprise remboursent progressivement la dette. A la revente,
comme la mise de depart etait faible, le rendement est demultiplie. C'est
l'effet de levier, qui amplifie les gains mais aussi les pertes.

Etapes du modele :
    1. Valoriser l'entreprise a l'achat (multiple d'EBITDA)
    2. Structurer le financement entre dette et fonds propres
    3. Projeter l'EBITDA et rembourser la dette sur la periode de detention
    4. Valoriser l'entreprise a la revente
    5. Calculer le rendement de l'investisseur (TRI et multiple)
"""

import numpy as np
import numpy_financial as npf
import matplotlib.pyplot as plt


# Hypotheses de l'operation.
ebitda_initial = 50.0          # EBITDA de l'entreprise a l'achat (millions)
multiple_entree = 8.0          # Prix d'achat = 8 x EBITDA
multiple_sortie = 8.0          # Multiple de revente (prudent : identique a l'entree)
part_dette = 0.60              # 60% du prix finance par la dette
croissance_ebitda = 0.06       # Croissance annuelle de l'EBITDA (6%)
taux_interet_dette = 0.07      # Taux d'interet sur la dette (7%)
duree_detention = 5            # Duree avant revente (annees)
taux_imposition = 0.25         # Taux d'impot sur les societes


def structurer_operation():
    """
    Calcule le prix d'achat et la repartition entre dette et fonds propres.

    Le prix d'acquisition est un multiple de l'EBITDA, methode standard en
    private equity. On decide ensuite quelle part est financee par emprunt
    (la dette) et quelle part par l'argent de l'investisseur (les fonds
    propres). C'est ce dernier montant qui sert de reference pour le rendement.
    """
    prix_achat = ebitda_initial * multiple_entree
    dette_initiale = prix_achat * part_dette
    fonds_propres_initiaux = prix_achat - dette_initiale

    print("Structuration de l'operation")
    print(f"EBITDA initial : {ebitda_initial:.1f} M")
    print(f"Multiple d'entree : {multiple_entree:.1f}x")
    print(f"Prix d'achat : {prix_achat:.1f} M")
    print(f"Dette ({part_dette*100:.0f}%) : {dette_initiale:.1f} M")
    print(f"Fonds propres ({(1-part_dette)*100:.0f}%) : {fonds_propres_initiaux:.1f} M")
    print()

    return prix_achat, dette_initiale, fonds_propres_initiaux


def projeter_operation(dette_initiale):
    """
    Projette l'EBITDA et le remboursement de la dette annee par annee.

    Chaque annee, l'entreprise genere de l'EBITDA, paie les interets sur la
    dette et l'impot, et utilise le cash restant pour rembourser une partie
    de la dette. Le solde de dette diminue donc progressivement, ce qui
    augmente d'autant la valeur qui reviendra a l'investisseur.
    """
    ebitda = ebitda_initial
    dette = dette_initiale

    historique = {
        "annee": [],
        "ebitda": [],
        "interets": [],
        "remboursement": [],
        "dette_restante": [],
    }

    for annee in range(1, duree_detention + 1):
        ebitda = ebitda * (1 + croissance_ebitda)
        interets = dette * taux_interet_dette

        # Cash disponible pour rembourser la dette, apres interets et impot
        resultat_avant_impot = ebitda - interets
        impot = max(resultat_avant_impot, 0) * taux_imposition
        cash_pour_remboursement = ebitda - interets - impot

        remboursement = min(cash_pour_remboursement, dette)
        dette = dette - remboursement

        historique["annee"].append(annee)
        historique["ebitda"].append(ebitda)
        historique["interets"].append(interets)
        historique["remboursement"].append(remboursement)
        historique["dette_restante"].append(dette)

    print("Projection sur la periode de detention")
    print(f"{'Annee':<7}{'EBITDA':>10}{'Interets':>11}{'Rembours.':>12}{'Dette rest.':>13}")
    for i in range(duree_detention):
        print(f"{historique['annee'][i]:<7}"
              f"{historique['ebitda'][i]:>10.1f}"
              f"{historique['interets'][i]:>11.1f}"
              f"{historique['remboursement'][i]:>12.1f}"
              f"{historique['dette_restante'][i]:>13.1f}")
    print()

    return historique


def calculer_sortie(historique, fonds_propres_initiaux):
    """
    Valorise l'entreprise a la revente et calcule le rendement final.

    A la sortie, l'entreprise est revendue a un multiple de son EBITDA final.
    On rembourse la dette qui reste, et ce qui reste revient a l'investisseur.
    On compare cette somme a la mise de depart pour obtenir le multiple (MoM)
    et le taux de rendement interne (TRI).
    """
    ebitda_final = historique["ebitda"][-1]
    dette_restante = historique["dette_restante"][-1]

    valeur_entreprise_sortie = ebitda_final * multiple_sortie
    fonds_propres_sortie = valeur_entreprise_sortie - dette_restante

    multiple_investissement = fonds_propres_sortie / fonds_propres_initiaux

    # TRI : rendement annuel qui egalise la mise de depart et la valeur finale.
    # On construit les flux : investissement initial (negatif) puis revente.
    flux = [-fonds_propres_initiaux] + [0] * (duree_detention - 1) + [fonds_propres_sortie]
    tri = npf.irr(flux)

    print("Sortie et rendement")
    print(f"EBITDA a la sortie : {ebitda_final:.1f} M")
    print(f"Multiple de sortie : {multiple_sortie:.1f}x")
    print(f"Valeur d'entreprise a la revente : {valeur_entreprise_sortie:.1f} M")
    print(f"Dette restante a rembourser : {dette_restante:.1f} M")
    print(f"Fonds propres recuperes : {fonds_propres_sortie:.1f} M")
    print()
    print(f"Mise de depart : {fonds_propres_initiaux:.1f} M")
    print(f"Multiple (MoM) : {multiple_investissement:.2f}x")
    print(f"TRI : {tri*100:.1f}%")
    print()

    return fonds_propres_sortie, multiple_investissement, tri


def tracer_graphiques(historique, fonds_propres_initiaux, fonds_propres_sortie):
    """Trace l'evolution de la dette et la comparaison entree / sortie."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    # Graphique 1 : desendettement au fil du temps
    annees = [0] + historique["annee"]
    dette_depart = historique["dette_restante"][0] + historique["remboursement"][0]
    dette_evolution = [dette_depart] + historique["dette_restante"]

    ax1.plot(annees, dette_evolution, marker="o", color="#C44E52", linewidth=2)
    ax1.fill_between(annees, dette_evolution, alpha=0.15, color="#C44E52")
    ax1.set_xlabel("Annee")
    ax1.set_ylabel("Dette restante (M)")
    ax1.set_title("Desendettement au fil du temps")
    ax1.grid(alpha=0.3)

    # Graphique 2 : fonds propres a l'entree vs a la sortie
    ax2.bar(["Mise de depart", "Valeur a la sortie"],
            [fonds_propres_initiaux, fonds_propres_sortie],
            color=["#4C72B0", "#55A868"])
    ax2.set_ylabel("Fonds propres (M)")
    ax2.set_title("Creation de valeur pour l'investisseur")
    ax2.grid(axis="y", alpha=0.3)
    for i, v in enumerate([fonds_propres_initiaux, fonds_propres_sortie]):
        ax2.text(i, v, f"{v:.1f}", ha="center", va="bottom", fontweight="bold")

    plt.tight_layout()
    plt.savefig("lbo_resultats.png", dpi=120)
    print("Graphique enregistre : lbo_resultats.png")


if __name__ == "__main__":
    prix, dette_init, fp_init = structurer_operation()
    historique = projeter_operation(dette_init)
    fp_sortie, multiple, tri = calculer_sortie(historique, fp_init)
    tracer_graphiques(historique, fp_init, fp_sortie)
