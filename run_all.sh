#!/bin/bash
# corre toda la suite: t_*.py, pytest y ui_1570
cd /home/claude/work
fails=()
for f in tests/t_*.py; do
  n=$(basename $f .py)
  if [ "$n" = "t_html" ]; then a="/tmp/th$$"; mkdir -p $a; else a=""; fi
  [ "$n" = "t_etapa3" ] && continue   # descargas reales: se cuelga sin internet
  out=$(timeout 300 xvfb-run -a python3.12 $f $a 2>&1); rc=$?
  [ $rc -ne 0 ] && fails+=("$n") && echo "FAIL $n: $(echo "$out" | tail -3 | tr '\n' ' ' | cut -c1-300)"
done
timeout 900 xvfb-run -a python3.12 -m pytest -q -x tests/test_diagnostico.py 2>&1 | tail -3
timeout 120 xvfb-run -a python3.12 tests/ui_1570.py 2>&1 | tail -2; timeout 60 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1640.py 2>&1 | tail -1; timeout 60 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1644.py 2>&1 | tail -1; timeout 60 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1650.py 2>&1 | tail -1; timeout 90 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1664.py 2>&1 | tail -1; timeout 60 xvfb-run -a python3.12 tests/ui_1665.py 2>&1 | grep OK; timeout 60 xvfb-run -a python3.12 tests/ui_1668.py 2>&1 | grep OK; timeout 60 xvfb-run -a python3.12 tests/ui_1669.py 2>&1 | grep OK; timeout 90 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1670.py 2>&1 | grep OK; timeout 60 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1671.py 2>&1 | grep OK; timeout 60 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1674.py 2>&1 | grep OK; timeout 60 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1677.py 2>&1 | grep OK; timeout 90 xvfb-run -a python3.12 tests/ui_1680.py 2>&1 | grep OK; timeout 90 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1687.py 2>&1 | grep OK; timeout 120 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1692.py 2>&1 | grep OK; timeout 120 xvfb-run -a -s "-screen 0 1600x1000x24" python3.12 tests/ui_1694.py 2>&1 | grep OK; timeout 120 xvfb-run -a -s "-screen 0 1920x1080x24" python3.12 tests/ui_1700.py 2>&1 | grep OK; timeout 120 xvfb-run -a -s "-screen 0 1920x1080x24" python3.12 tests/ui_1710.py 2>&1 | grep OK; timeout 120 xvfb-run -a -s "-screen 0 1920x1080x24" python3.12 tests/ui_1720.py 2>&1 | grep OK; timeout 120 xvfb-run -a -s "-screen 0 1920x1080x24" python3.12 tests/ui_1730.py 2>&1 | grep OK; timeout 90 xvfb-run -a python3.12 tests/ui_1740.py 2>&1 | grep OK; timeout 60 xvfb-run -a python3.12 tests/ui_1741.py 2>&1 | grep "^OK"; timeout 90 xvfb-run -a -s "-screen 0 1920x1080x24" python3.12 tests/ui_1750.py 2>&1 | grep OK; timeout 90 xvfb-run -a -s "-screen 0 1920x1080x24" python3.12 tests/ui_1760.py 2>&1 | grep OK; timeout 110 xvfb-run -a -s "-screen 0 1280x800x24" python3.12 tests/ui_1770.py 2>&1 | grep OK
echo "FALLARON: ${fails[*]}"
