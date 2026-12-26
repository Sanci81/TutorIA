#!/bin/bash
# előbb betöltés-ellenőrzés, csak utána kép: foto.sh script.py args…
cd /tmp/sz; k=$(python3 hiba.py 2>&1 | grep -v "agent-proxy\|accounts\|If a host\|Allowed\|Use the Read" | head -12); if ! echo "$k" | grep -q "KÉSZ"; then echo "$k"; exit 1; fi; [ $(echo "$k" | wc -l) -gt 1 ] && echo "$k"
python3 "$@" 2>&1 | grep -v "agent-proxy\|accounts\|If a host\|Allowed\|Use the Read"
