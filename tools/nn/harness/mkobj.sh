#!/bin/bash
# mkobj.sh objdir src/rel/path.cpp ... : compiles sources of the MSHV tree ($MSHV_SRC) into objdir with
# $MSHV_CXXFLAGS $EXTRA, object names as in the full build (src/a/b.cpp -> src__a__b.cpp.o).
# Test builds: EXTRA=-DNN_EXPERIMENT (feature log through nnxlog.cpp, threshold overrides).
set -e
D=$1; shift; mkdir -p $D
for f in "$@"; do
  n=$(echo src/${f#src/} | sed 's#/#__#g').o
  g++ $MSHV_CXXFLAGS $EXTRA -c $MSHV_SRC/${f} -o $D/$n &
done
wait
