#!/bin/sh
# Start this project's factory workers: an opencode session that builds tasks from mjengo's queue until you close it.
# You run this yourself; the factory never does.
#
#   .factory/workers/start.sh PATH-OF-THE-MJENGO-PLUGIN
#
# To keep it running when the terminal closes: tmux new -s pilot-workers '.factory/workers/start.sh PATH-OF-THE-MJENGO-PLUGIN'
set -eu
plugin=$(cd "${1:?give the folder of the mjengo plugin}" && pwd)
cd "$(dirname "$0")/../.."
FACTORY_REPO=$PWD
FACTORY_TASK=$plugin/bin/factory-task
OPENCODE_DISABLE_CLAUDE_CODE=1
OPENCODE_CONFIG_CONTENT=$(cat .factory/workers/opencode.json)
export FACTORY_REPO FACTORY_TASK OPENCODE_DISABLE_CLAUDE_CODE OPENCODE_CONFIG_CONTENT
"$FACTORY_TASK" models >/dev/null   # stops here, and says why, when the queue is off
# --standalone: a background opencode server would not see the config above
exec opencode --standalone --auto --prompt "$(cat "$plugin/workers/opencode-prompt.md")"
