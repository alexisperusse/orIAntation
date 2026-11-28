"""Lot 8f : lecture du CSV humain (cp1252 ou UTF-8) sans toucher au fichier. Hors ligne."""
import sys, tempfile
from pathlib import Path
RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import preparer_jugement_humain as ph

echecs = 0
def verifier(nom, ok):
    global echecs
    echecs += not ok
    print(("OK   " if ok else "ECHEC ") + nom)

with tempfile.TemporaryDirectory() as d:
    ligne = 'N°,Profil,Code,Profil de l\'étudiant,Profession,Description,Note,Commentaire\n'
    corps = '1,12b,12103.00,"a\nb",Titre,Desc,Pertinente,Très « bon »\n'
    for enc in ("cp1252", "utf-8"):
        f = Path(d) / f"{enc}.csv"
        avant = (ligne + corps.replace("« bon »", "bon")).encode(enc)
        f.write_bytes(avant)
        verifier(f"{enc} : note lue", ph.lire_notes(f) == {("12b", "12103.00"): "pertinente"})
        verifier(f"{enc} : commentaire accentué", ph.lire_commentaires(f)[("12b", "12103.00")] == "Très bon")
        verifier(f"{enc} : fichier intact", f.read_bytes() == avant)
reel = RACINE / "evaluation" / "jugement_humain_complete.csv"
if reel.exists():
    verifier("fichier réel : 50 notes valides", len([v for v in ph.lire_notes(reel).values() if v]) == 50)
sys.exit(1 if echecs else 0)
