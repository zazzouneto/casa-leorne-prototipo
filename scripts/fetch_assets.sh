#!/usr/bin/env bash
# Descarrega fotografias e logótipos listados em scripts/assets.txt para a pasta assets/.
set -euo pipefail
cd "$(dirname "$0")/.."
UA="Mozilla/5.0 (compatible; ImpactForce-prototipo/1.0; +https://github.com/zazzouneto/casa-leorne-prototipo)"
ok=0; fail=0
while read -r url path; do
  [ -z "${url:-}" ] && continue
  mkdir -p "$(dirname "$path")"
  if [ -s "$path" ]; then ok=$((ok+1)); continue; fi
  if curl -fsSL --retry 3 --retry-delay 2 -A "$UA" -e "https://www.casaleorne.com/" -o "$path" "$url"; then
    ok=$((ok+1))
  else
    echo "Falhou: $url"; rm -f "$path"; fail=$((fail+1))
  fi
done < scripts/assets.txt
echo "Descarregados: $ok · Falharam: $fail"
