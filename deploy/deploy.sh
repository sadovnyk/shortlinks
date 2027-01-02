#!/usr/bin/env bash

set -euo pipefail
cd "$(dirname "$0")"

IMAGE="${1:?usage: deploy.sh IMAGE}"
export IMAGE
dc() { docker compose --env-file .env "$@"; }

echo "==> Pull $IMAGE"
dc pull api

if [ "${MIGRATE:-1}" = "1" ]; then
  echo "==> Migrations"
  dc run --rm -T api alembic upgrade head </dev/null
fi

echo "==> Start"
if ! dc up -d --wait --wait-timeout 60; then
  dc logs --tail 50 api
  exit 1
fi

echo "==> Cleanup"
docker images --filter "label=app=shortlinks" --format '{{.Repository}}:{{.Tag}}' | tail -n +6 | xargs -r docker rmi || true

echo "IMAGE=$IMAGE" > .release
echo "==> Done"
