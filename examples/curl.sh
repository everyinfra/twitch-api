#!/usr/bin/env bash
# Twitch API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Twitch API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search minecraft
#   bash examples/curl.sh profile shroud          # 频道短名 / a channel login name
#   bash examples/curl.sh clips shroud
#   bash examples/curl.sh streams "Just Chatting" # 分类名 / a category name
#   bash examples/curl.sh top_games
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|clips|streams|top_games> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a keyword, a channel name or a category" >&2; exit 2; }; }

case "$action" in
  search)          need; params="{\"keyword\":\"$value\"}" ;;
  profile | clips) need; params="{\"username\":\"$value\"}" ;;
  streams)         need; params="{\"game\":\"$value\"}" ;;
  top_games)       params="{}" ;;
  *) echo "unknown action: $action (use search, profile, clips, streams or top_games)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"twitch\",\"action\":\"$action\",\"params\":$params}"
echo
