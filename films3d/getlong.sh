#!/bin/bash
# fetch every long film and small copy as they appear, until all 15 of both are here
cd "$(dirname "$0")/final"
declare -A R; for s in kunda venuvu ganta deepam; do R[$s]=51706939712; done; for s in addam vittanam duppati gadiyaram; do R[$s]=51706944900; done
for s in chettu garite petti padava; do R[$s]=51706950003; done; for s in cheppulu sudda gaalipatam; do R[$s]=51706955196; done
for t in $(seq 1 90); do
  left=0
  for s in "${!R[@]}"; do
    [ -f $s-long.mp4 ] && [ -f $s-thumb.jpg ] || { gh run download ${R[$s]} -R harikrishnagoka/chunnu-munnu-stories -n film-$s-long -D _l$s >/dev/null 2>&1 && mv -f _l$s/* . ; rm -rf _l$s; }
    [ -f $s-small.mp4 ] || { gh run download ${R[$s]} -R harikrishnagoka/chunnu-munnu-stories -n small-$s -D _s$s >/dev/null 2>&1 && mv -f _s$s/* . ; rm -rf _s$s; }
    [ -f $s-long.mp4 ] && [ -f $s-small.mp4 ] || left=$((left+1))
  done
  [ $left = 0 ] && { echo ALL HERE; ls -la | awk '{print $5,$9}'; exit; }
  [ "$1" = longs ] && [ $(ls *-long.mp4 2>/dev/null | wc -l) = 15 ] && { echo LONGS HERE; exit; }
  sleep 40
done
echo "still missing $left"; ls
