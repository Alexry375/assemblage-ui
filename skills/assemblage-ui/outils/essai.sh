#!/usr/bin/env bash
# Vérifie que les trois outils tournent, sans réseau, sur les pages d'essai du dossier essai/.
#  1. verifier.py sur la bonne page : doit finir par OK (code 0).
#  2. verifier.py sur la page volontairement fautive : doit trouver les fautes (code 1).
#  3. capturer.py sur la bonne page : doit écrire deux PNG.
#  4. mesurer.py sur la bonne page : doit relever la police chargée.
set -u
cd "$(dirname "$0")"
SORTIE=essai/sorties
mkdir -p "$SORTIE"
echec=0

python3 verifier.py essai/ > "$SORTIE/verifier-bonne.txt"
if [ $? -eq 0 ]; then echo "1. vérifier, bonne page : OK"; else echo "1. vérifier, bonne page : ÉCHEC"; cat "$SORTIE/verifier-bonne.txt"; echec=1; fi

python3 verifier.py essai/mauvais/ --interdits "Serveur" > "$SORTIE/verifier-mauvaise.txt"
if [ $? -eq 1 ] && grep -q "police de repli" "$SORTIE/verifier-mauvaise.txt" && grep -q "débordement" "$SORTIE/verifier-mauvaise.txt" && grep -q "tiret long" "$SORTIE/verifier-mauvaise.txt" && grep -q "pilules" "$SORTIE/verifier-mauvaise.txt"; then
  echo "2. vérifier, page fautive : fautes trouvées, OK"
else
  echo "2. vérifier, page fautive : ÉCHEC"; cat "$SORTIE/verifier-mauvaise.txt"; echec=1
fi

python3 capturer.py essai/index.html --nom essai --sortie "$SORTIE" > /dev/null
if [ -s "$SORTIE/essai-1440.png" ] && [ -s "$SORTIE/essai-390.png" ]; then echo "3. capturer : OK ($SORTIE/essai-1440.png, essai-390.png)"; else echo "3. capturer : ÉCHEC"; echec=1; fi

if python3 mesurer.py essai/index.html -s h1 --max 1 | grep -q "Instrument Sans"; then echo "4. mesurer : OK"; else echo "4. mesurer : ÉCHEC"; echec=1; fi

exit $echec
