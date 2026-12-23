#!/bin/sh

lumora_install() {
    target=$1
    shift
    if ! command -v python3 >/dev/null 2>&1; then
        printf '%s\n' 'Lumora installation requires python3 on the receiver.' >&2
        exit 1
    fi

    case "$0" in
        */install-*.sh) installer="${0%/*}/lumora-install.py" ;;
        install-*.sh) installer="./lumora-install.py" ;;
        *) installer="" ;;
    esac
    if [ -n "$installer" ] && [ -f "$installer" ]; then
        exec python3 "$installer" "$target" "$@"
    fi

    exec python3 -c '
import sys
from urllib.request import urlopen

url = "https://raw.githubusercontent.com/tud2007/Lumora/main/lumora-install.py"
try:
    with urlopen(url, timeout=30) as response:
        if response.geturl() != url:
            raise OSError("the installer URL redirected")
        program = response.read(65537)
        if not program or len(program) > 65536:
            raise OSError("unexpected installer size")
except (OSError, ValueError) as error:
    sys.exit("Could not load the Lumora installer: %s" % error)

exec(compile(program, url, "exec"), {"__name__": "__main__"})
' "$target" "$@"
}

lumora_install event "$@"
