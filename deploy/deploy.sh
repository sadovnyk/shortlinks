#!/usr/bin/env bash
# Запускається на сервері:  ./deploy.sh ghcr.io/user/shortlinks:<sha>
# Відкат без міграцій:      MIGRATE=0 ./deploy.sh ghcr.io/user/shortlinks:<старий sha>
set -euo pipefail
cd "$(dirname "$0")"

IMAGE="${1:?usage: deploy.sh IMAGE}"
export IMAGE
dc() { docker compose --env-file .env "$@"; }

echo "==> Pull $IMAGE"
dc pull api

if [ "${MIGRATE:-1}" = "1" ]; then
  echo "==> Migrations"
  # -T і </dev/null: без термінала, щоб не ковтати stdin SSH-сесії
  dc run --rm -T api alembic upgrade head </dev/null
fi

echo "==> Start"
# --wait чекає на healthcheck. Якщо /health не відповідає, скрипт і job у CI падають.
if ! dc up -d --wait --wait-timeout 60; then
  dc logs --tail 50 api
  exit 1
fi

echo "IMAGE=$IMAGE" > .release
echo "==> Done"
