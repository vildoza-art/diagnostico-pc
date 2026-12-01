#!/bin/bash
# uso: perf_measure.sh programa.pyw etiqueta
SRC=$1; TAG=$2; OUT=/home/claude/work/tests/perf_$TAG.txt
xvfb-run -a /usr/bin/python3.12 /home/claude/work/tests/perf_app.py "$SRC" /home/claude/work/tests/perf_$TAG.extra &
sleep 9
PID=$(pgrep -f "^/usr/bin/python3.12 /home/claude/work/tests/perf_app.py $SRC" | head -1)
HZ=$(getconf CLK_TCK)
t0=$(awk '{print $14+$15}' /proc/$PID/stat); w0=$(date +%s.%N)
sleep 30
t1=$(awk '{print $14+$15}' /proc/$PID/stat); w1=$(date +%s.%N)
RSS=$(awk '/VmRSS/{print $2}' /proc/$PID/status)
CS=$(awk '/voluntary_ctxt_switches/ && !/non/{print $2}' /proc/$PID/status)
python3 -c "print('CPU en reposo: %.3f %% de un núcleo | memoria: %.1f MB' % (100.0*($t1-$t0)/$HZ/($w1-$w0), $RSS/1024.0))" > $OUT
kill $PID 2>/dev/null; wait 2>/dev/null
cat $OUT /home/claude/work/tests/perf_$TAG.extra
