import re
import math

# Mots de passe trop communs (mini dictionnaire)
COMMON_PASSWORDS = [
    "123456", "password", "123456789", "azerty", "qwerty",
    "111111", "000000", "iloveyou", "admin", "letmein",
    "welcome", "monkey", "dragon", "master", "sunshine",
    "abc123", "football", "shadow", "superman", "michael"
]

def analyser_mot_de_passe(mdp):
    """Analyse un mot de passe et retourne un score + des conseils."""
    
    score = 0
    conseils = []
    details = {}

    # --- 1. Vérification dans le dictionnaire commun ---
    if mdp.lower() in COMMON_PASSWORDS:
        return {
            "score": 0,
            "niveau": "💀 Catastrophique",
            "couleur": "rouge",
            "details": {"commun": True},
            "conseils": ["Ce mot de passe est dans la liste des plus utilisés au monde. Change-le IMMÉDIATEMENT."],
            "temps_crack": "moins d'1 seconde"
        }

    # --- 2. Longueur ---
    longueur = len(mdp)
    details["longueur"] = longueur

    if longueur >= 16:
        score += 30
    elif longueur >= 12:
        score += 20
    elif longueur >= 8:
        score += 10
    else:
        score += 0
        conseils.append(f"Trop court ({longueur} caractères). Vise minimum 12 caractères.")

    # --- 3. Minuscules ---
    a_minuscules = bool(re.search(r'[a-z]', mdp))
    details["minuscules"] = a_minuscules
    if a_minuscules:
        score += 10
    else:
        conseils.append("Ajoute des lettres minuscules (a-z).")

    # --- 4. Majuscules ---
    a_majuscules = bool(re.search(r'[A-Z]', mdp))
    details["majuscules"] = a_majuscules
    if a_majuscules:
        score += 15
    else:
        conseils.append("Ajoute des lettres majuscules (A-Z).")

    # --- 5. Chiffres ---
    a_chiffres = bool(re.search(r'\d', mdp))
    details["chiffres"] = a_chiffres
    if a_chiffres:
        score += 15
    else:
        conseils.append("Ajoute des chiffres (0-9).")

    # --- 6. Symboles ---
    a_symboles = bool(re.search(r'[!@#$%^&*(),.?":{}|<>_\-+=\[\]\\;\'`~]', mdp))
    details["symboles"] = a_symboles
    if a_symboles:
        score += 20
    else:
        conseils.append("Ajoute des symboles (!@#$%^&* etc.).")

    # --- 7. Pas de répétitions (ex: "aaaa", "1111") ---
    pas_de_repetition = not bool(re.search(r'(.)\1{2,}', mdp))
    details["pas_repetition"] = pas_de_repetition
    if pas_de_repetition:
        score += 10
    else:
        conseils.append("Évite les répétitions de caractères (ex: 'aaa', '111').")

    # --- 8. Calcul de l'entropie (force réelle) ---
    alphabet = 0
    if a_minuscules: alphabet += 26
    if a_majuscules: alphabet += 26
    if a_chiffres: alphabet += 10
    if a_symboles: alphabet += 32

    if alphabet > 0:
        entropie = longueur * math.log2(alphabet)
    else:
        entropie = 0

    details["entropie_bits"] = round(entropie, 1)

    # --- 9. Temps estimé pour cracker (brute-force simple) ---
    # On suppose 10 milliards de tentatives par seconde (GPU puissant)
    tentatives_par_seconde = 10_000_000_000
    combinaisons = alphabet ** longueur if alphabet > 0 else 1
    secondes = combinaisons / tentatives_par_seconde

    if secondes < 1:
        temps_crack = "moins d'1 seconde"
    elif secondes < 60:
        temps_crack = f"{int(secondes)} secondes"
    elif secondes < 3600:
        temps_crack = f"{int(secondes // 60)} minutes"
    elif secondes < 86400:
        temps_crack = f"{int(secondes // 3600)} heures"
    elif secondes < 365 * 86400:
        temps_crack = f"{int(secondes // 86400)} jours"
    elif secondes < 100 * 365 * 86400:
        temps_crack = f"{int(secondes // (365 * 86400))} ans"
    else:
        temps_crack = "plusieurs siècles ✅"

    # --- 10. Niveau final ---
    if score >= 85:
        niveau = "🟢 Très fort"
        couleur = "vert"
    elif score >= 65:
        niveau = "🟡 Fort"
        couleur = "jaune"
    elif score >= 40:
        niveau = "🟠 Moyen"
        couleur = "orange"
    else:
        niveau = "🔴 Faible"
        couleur = "rouge"

    return {
        "score": score,
        "niveau": niveau,
        "couleur": couleur,
        "details": details,
        "conseils": conseils,
        "temps_crack": temps_crack
    }


def afficher_resultat(mdp):
    """Affiche le résultat de manière lisible dans le terminal."""
    resultat = analyser_mot_de_passe(mdp)
    
    print("\n" + "="*50)
    print(f"  Mot de passe : {'*' * len(mdp)}  ({len(mdp)} caractères)")
    print("="*50)
    print(f"  Score        : {resultat['score']} / 100")
    print(f"  Niveau       : {resultat['niveau']}")
    print(f"  Temps crack  : {resultat['temps_crack']}")
    print(f"  Entropie     : {resultat['details'].get('entropie_bits', 0)} bits")
    print("-"*50)
    
    d = resultat["details"]
    print(f"  Minuscules   : {'✅' if d.get('minuscules') else '❌'}")
    print(f"  Majuscules   : {'✅' if d.get('majuscules') else '❌'}")
    print(f"  Chiffres     : {'✅' if d.get('chiffres') else '❌'}")
    print(f"  Symboles     : {'✅' if d.get('symboles') else '❌'}")
    print(f"  Pas répété   : {'✅' if d.get('pas_repetition') else '❌'}")
    print("-"*50)
    
    if resultat["conseils"]:
        print("  💡 Conseils :")
        for conseil in resultat["conseils"]:
            print(f"     → {conseil}")
    else:
        print("  💡 Excellent ! Aucune amélioration nécessaire.")
    
    print("="*50 + "\n")


# --- Programme principal ---
if __name__ == "__main__":
    print("\n🔐 Analyseur de mots de passe")
    print("Tape 'quitter' pour arrêter.\n")
    
    while True:
        mdp = input("Entre un mot de passe à analyser : ")
        if mdp.lower() == "quitter":
            print("À bientôt !")
            break
        if not mdp:
            print("⚠️  Entre un mot de passe valide.")
            continue
        afficher_resultat(mdp)
