#!/bin/bash
# Run the Ren'Py playthrough tests (game/tests/tests.rpy) on a throwaway copy of the game, so real saves are
# never touched.
#   tools/run_tests.sh                 every test
#   tools/run_tests.sh perfect         just one
# Results: tests/screenshots/, tests/traceback-<test>.txt
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SDK="${RENPY_SDK:-$ROOT/../renpy-8.6.2-sdk}"
WORK="$(mktemp -d -t layover-tests.XXXX)"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/proj" "$WORK/saves" "$ROOT/tests"
cp -r "$ROOT/game" "$WORK/proj/"
rm -rf "$WORK/proj/game/saves" "$WORK/proj/game/cache"
find "$WORK/proj/game" -name '*.rpyc' -delete
if [ $# -eq 0 ]; then set -- perfect ignore_klara secret ema_later together shops live_phone flight flight_phone guard random_1 random_2 random_3 random_4 screens map_screen shots phone_story; fi
# Without a screen (Linux server, CI): run inside a virtual one.
RUN=("$SDK/renpy.sh")
if [ "$(uname)" = "Linux" ] && [ -z "${DISPLAY:-}" ] && command -v xvfb-run >/dev/null; then
    RUN=(xvfb-run -a -s "-screen 0 1920x1080x24" "$SDK/renpy.sh")
    export SDL_AUDIODRIVER=${SDL_AUDIODRIVER:-dummy}
fi
failed=0
for t in "$@"; do
    rm -f "$WORK/proj/traceback.txt"
    if "${RUN[@]}" "$WORK/proj" --savedir "$WORK/saves" test "$t" > "$WORK/$t.log" 2>&1 \
        && grep -q "PASSED" "$WORK/$t.log"; then
        echo "PASSED  $t"
    else
        echo "FAILED  $t (see tests/traceback-$t.txt)"
        cp "$WORK/proj/traceback.txt" "$ROOT/tests/traceback-$t.txt" 2>/dev/null || cp "$WORK/$t.log" "$ROOT/tests/traceback-$t.txt"
        failed=1
    fi
    rm -rf "$WORK/saves"/*
done
mkdir -p "$ROOT/tests/screenshots"
cp -r "$WORK/proj/screenshots/." "$ROOT/tests/screenshots/" 2>/dev/null
cp -r "$WORK/proj/tests/screenshots/." "$ROOT/tests/screenshots/" 2>/dev/null
exit $failed
