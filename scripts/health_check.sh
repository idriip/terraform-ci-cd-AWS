#!/usr/bin/env bash
set -euo pipefail

URL="${1:-http://localhost:8000/health}"

echo "Checking health endpoint at: $URL"
status_code=$(curl -s -o /dev/null -w "%{http_code}" "$URL")

if [ "$status_code" -eq 200 ]; then
  echo "Health check OK"
  exit 0
else
  echo "Health check FAILED with HTTP status $status_code"
  exit 1
fi
