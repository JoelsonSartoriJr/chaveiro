#!/bin/bash
# Executor do keychan: roda o solidcraft-cli nos scripts deixados em cad/jobs/.
#   jobs/NOME.json -> solidcraft-cli run  -> out/NOME.sc, out/NOME.stl, out/NOME.log
#   jobs/NOME.ids  -> uma linha por id: solidcraft-cli describe <id> -> out/NOME.log
# Pare com Ctrl+C.
cd "$(dirname "$0")" || exit 1
mkdir -p jobs out
CLI="$(command -v solidcraft-cli)"
for c in "/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli" "$HOME/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"; do
  [ -z "$CLI" ] && [ -x "$c" ] && CLI="$c"
done
[ -z "$CLI" ] && CLI="$(mdfind 'kMDItemFSName == solidcraft-cli' 2>/dev/null | head -1)"
if [ -z "$CLI" ]; then echo "solidcraft-cli não encontrado" | tee out/_runner.log; exit 1; fi
{ echo "CLI=$CLI"; "$CLI" --version; echo; "$CLI" --help; echo; "$CLI" run --help; echo; "$CLI" commands; } > out/_runner.log 2>&1
echo "keychan: executor rodando ($CLI). Deixe esta janela aberta; Ctrl+C para parar."
while true; do
  for f in jobs/*.json jobs/*.ids; do
    [ -e "$f" ] || continue
    n="$(basename "${f%.*}")"; ext="${f##*.}"
    mv "$f" "out/$n.$ext.running"
    if [ "$ext" = json ]; then
      { "$CLI" run "out/$n.$ext.running" --out "out/$n.sc" && "$CLI" run "out/$n.$ext.running" --out "out/$n.stl"; echo "EXIT=$?"; } > "out/$n.log" 2>&1
    else
      while read -r id; do [ -n "$id" ] && { echo "### $id"; "$CLI" describe "$id" 2>&1 || "$CLI" exec "$id" --help 2>&1; }; done < "out/$n.$ext.running" > "out/$n.log"
      echo "EXIT=0" >> "out/$n.log"
    fi
    rm -f "out/$n.$ext.running"
    echo "$(date +%T) $n pronto"
  done
  sleep 1
done
