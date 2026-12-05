#!/bin/bash
# Monta uma cópia do kit Viral Sem Aparecer com o pacote de ações do Trono Abissal (serie/acoes.py).
# Uso: bash serie/preparar_kit.sh  -> imprime a pasta scripts do kit com ações (use no lugar do kit original).
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
ORIG=$(find / -path '*viral-sem-aparecer/scripts/produzir_historia.py' 2>/dev/null | grep -v kit_trono | head -1)
[ -n "$ORIG" ] || { echo "kit não encontrado" >&2; exit 1; }
SRC=$(dirname "$(dirname "$ORIG")")
DEST=/home/claude/kit_trono
rm -rf "$DEST"; cp -r "$SRC" "$DEST"
printf '\n\n# --- Trono Abissal: pacote de ações\nexec(open(%s, encoding="utf-8").read())\n' "'$REPO/serie/acoes.py'" >> "$DEST/scripts/desenho.py"
# Cauda depois da última fala (Igor, 05/12/2026: terminar seco, sem 6 s parados no cartão). Campo "cauda" no historia.json.
sed -i 's/^    tail = (6.0 if rap else 4.0) if H.get("escolha") else 1.2$/    tail = float(H["cauda"]) if H.get("cauda") else ((6.0 if rap else 4.0) if H.get("escolha") else 1.2)/' "$DEST/scripts/montar_historia.py"
grep -q 'H\["cauda"\]' "$DEST/scripts/montar_historia.py" || echo "aviso: não consegui ligar a cauda curta (o kit mudou); o vídeo fica com a cauda padrão" >&2
echo "$DEST/scripts"
