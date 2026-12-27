#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
name=$1
test -d "$name"/csrc
mkdir -p "$name"/out
libs=$(realpath ../../../../night21/new/bin/cudart-*)
command=(/usr/bin/bwrap --die-with-parent --new-session --unshare-all --clearenv --setenv PATH /cuda/bin:/usr/bin --setenv HOME /tmp --setenv LD_LIBRARY_PATH /cuda/lib:/cudalibs --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64 --ro-bind /etc/ld.so.cache /etc/ld.so.cache --proc /proc --dev /dev --tmpfs /tmp --ro-bind "$PWD/cuda" /cuda --ro-bind "$PWD/../official/csrc" /official/csrc --ro-bind "$PWD/$name/csrc" /csrc --ro-bind "$libs" /cudalibs --bind "$PWD/$name/out" /out --chdir /out -- nvcc -O3 -std=c++17 -I/csrc -I/cuda/include --use_fast_math -gencode arch=compute_89,code=sm_89 -Xptxas=-v /csrc/engine_iq.cu -L/cuda/lib -L/cudalibs -l:libcublas.so.12 -l:libz.so.1 -o /out/run-iq )
date -Iseconds
nice -n14 "${command[@]}" > "$name"/compile.log 2>&1 || { tail -25 "$name"/compile.log; exit 1; }
date -Iseconds
sha256sum "$name"/out/run-iq > "$name"/digest
cat "$name"/digest
readelf -d "$name"/out/run-iq|grep NEEDED
