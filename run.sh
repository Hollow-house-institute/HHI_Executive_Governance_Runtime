#!/data/data/com.termux/files/usr/bin/bash

echo "[HHI] Execution-Time Governance Entry"

# STOP AUTHORITY (GLOBAL)
if [ -f STOP ]; then
  echo "STOP AUTHORITY TRIGGERED"
  exit 1
fi

# ENFORCE PYTHON EXECUTION ONLY THROUGH THIS ENTRY
python runtime/build_and_export.py

