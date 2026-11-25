"""Passe les profils LONGS (profils_longs.json) dans le découpage et le choix final.

Profils de développement : servent à ajuster le prototype. Ne jamais les utiliser
pour l'évaluation finale.

Même parcours que rejouer.py (il réutilise ses fonctions), sans le cache de
l'application. 2 appels par profil (découpage, choix final), plus 1 appel si le choix
final doit être refait. Un compteur bloque tout appel au-delà de PLAFOND_APPELS.

Utilisation, dans le dossier du projet :
    python profils_dev/rejouer_longs.py
"""

import datetime
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parent))

import llm  # noqa: E402
import recherche  # noqa: E402
import rejouer  # noqa: E402

PLAFOND_APPELS = 4

appels = {"n": 0}
_vrai_demander = llm.demander


def demander_plafonne(*args, **kwargs):
    if appels["n"] >= PLAFOND_APPELS:
        raise RuntimeError(f"plafond de {PLAFOND_APPELS} appels atteint : appel NON fait")
    appels["n"] += 1
    return _vrai_demander(*args, **kwargs)


def principal():
    profils = json.loads((ICI / "profils_longs.json").read_text(encoding="utf-8"))["profils"]
    llm.demander = demander_plafonne
    recherche.charger_modele()
    resultats = []
    for p in profils:
        r = rejouer.rejouer_un(p)
        r["repetition"] = 1
        resultats.append(r)
        d, ch = r["decoupage"], r["choix"]
        print(f"profil {p['numero']} : interets {len(p['interets'])} caractères ; "
              f"{len(d['pistes'])} pistes ; plan B du découpage : {'oui' if d['plan_b'] else 'non'} "
              f"(fin : {(d['brut'] or {}).get('fin')}) ; rejetées : {len(d['rejetees'])} ; "
              f"choix final : {'RÈGLES' if ch['plan_b'] else 'modèle'} en {ch.get('essais')} essai(s)")
    jour = datetime.date.today().isoformat()
    base = ICI / f"rejeu_{jour}_longs"
    base.with_suffix(".md").write_text(rejouer.rapport(resultats, f"Rejeu du {jour} : 2 profils longs"), encoding="utf-8")
    brut = [{"numero": r["profil"]["numero"], "methode": r["decoupage"]["methode"], "plan_b": r["decoupage"]["plan_b"],
             "fin": (r["decoupage"]["brut"] or {}).get("fin"), "pistes": r["decoupage"]["pistes"],
             "rejetees": r["decoupage"]["rejetees"], "choix_plan_b": r["choix"]["plan_b"],
             "choix_essais": r["choix"].get("essais"), "choix": r["choix"]["choix"],
             "etiquettes_changees": r["choix"].get("etiquettes_changees", 0),
             "cartes": [c["code"] for c, _ in r["choisies"]]} for r in resultats]
    base.with_suffix(".json").write_text(json.dumps(brut, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Appels réellement faits : {appels['n']}")
    print(f"Rapport : {base.with_suffix('.md').name}")


if __name__ == "__main__":
    principal()
