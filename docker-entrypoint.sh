#!/usr/bin/env bash
# Applique les migrations (et resynchronise le groupe Modérateurs) avant de démarrer.
set -euo pipefail

python manage.py migrate --noinput
exec "$@"
