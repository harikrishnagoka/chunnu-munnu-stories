#!/bin/bash
# look.sh <run id> <tag>: wait for a run, fetch its sheets, print errors
R=$1; S="C:/Users/pc/AppData/Local/Temp/claude/s/187266301156/scratchpad/$2"
until [ "$(gh run view $R -R harikrishnagoka/chunnu-munnu-stories --json status --jq .status 2>/dev/null)" = completed ]; do sleep 10; done
gh run view $R -R harikrishnagoka/chunnu-munnu-stories --json conclusion,jobs --jq '.conclusion, (.jobs[]|select(.conclusion=="failure")|.name)'
gh run view $R -R harikrishnagoka/chunnu-munnu-stories --log 2>/dev/null | grep -E "stills|s/frame|Traceback|Error:" | grep -vE "Run python|\[36|shell" | sed -E 's/^([^\t]*)\t[^\t]*\t[^ ]* /\1 /' | cut -c1-260
rm -rf "$S"; mkdir -p "$S"; gh run download $R -R harikrishnagoka/chunnu-munnu-stories -D "$S/raw" >/dev/null 2>&1; find "$S/raw" -type f -exec mv {} "$S/" \; ; rm -rf "$S/raw"; ls "$S"
