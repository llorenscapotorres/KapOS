#!/bin/sh
# Ejecuta los tests (.tst) de hardware/ y resume el resultado.
# Uso: sh hardware/test_all.sh            -> todos
#      sh hardware/test_all.sh And8 Or8   -> solo esos
here="$(cd "$(dirname "$0")" && pwd)"
sim="$here/../tools/hdl/HardwareSimulator.sh"

sh "$here/build.sh" || exit 1
cd "$here/build" || exit 1

if [ $# -gt 0 ]; then
  tests=""
  for n in "$@"; do tests="$tests $n.tst"; done
else
  tests=$(ls *.tst)
fi

pass=0; fail=0
for t in $tests; do
  name="${t%.tst}"
  out=$("$sim" "$here/build/$t" 2>&1)
  if echo "$out" | grep -q "Comparison ended successfully"; then
    echo "  OK    $name"; pass=$((pass+1))
  else
    msg=$(echo "$out" | grep -v '^$' | tail -n 1)
    echo "  FAIL  $name  ($msg)"; fail=$((fail+1))
  fi
done
echo
echo "$pass OK, $fail FAIL"
[ "$fail" -eq 0 ]