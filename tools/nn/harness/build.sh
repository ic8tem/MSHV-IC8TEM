#!/bin/bash
# build.sh tool.cpp out [objdir_with_replacements]
# Links a test harness with the objects of a full MSHV build (every source compiled, main.cpp excluded).
# Environment: MSHV_OBJ = folder with the objects of the full build, MSHV_CXXFLAGS = compile flags of that
# build (Qt include paths, defines), QT_LIB = Qt library folder, EXTRA = more flags (e.g. -DNN_EXPERIMENT).
# Objects in the optional folder replace those with the same name (test builds of the decoders).
set -e
SRC=$1; OUT=$2; REP=$3
g++ $MSHV_CXXFLAGS $EXTRA -c $SRC -o ${OUT}.o
OBJS=""
for o in $(ls $MSHV_OBJ/*.o | grep -v -E 'moc__moc_(MessageClient|pskreporterudptcp|qextserialenumerator|qextserialport)\.cpp\.o|src__main\.cpp\.o'); do
  b=$(basename $o)
  if [ -n "$REP" ] && [ -f $REP/$b ]; then OBJS="$OBJS $REP/$b"; else OBJS="$OBJS $o"; fi
done
if [ -n "$REP" ]; then for o in $REP/*.o; do b=$(basename $o); [ -f $MSHV_OBJ/$b ] || OBJS="$OBJS $o"; done; fi
g++ -o $OUT ${OUT}.o $OBJS -Wl,-rpath,$QT_LIB -L$QT_LIB -lQt5Widgets -lQt5Gui -lQt5Network -lQt5WebSockets -lQt5Core \
    -lasound -lfftw3 -lpulse-simple -lpulse -lpthread -ldl
echo built $OUT
