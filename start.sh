#!/usr/bin/env bash
# Start the Narowal project on Ubuntu. Downloads public data on first use. No uploads.
set -euo pipefail
cd -- "$(dirname -- "$0")"
export LC_ALL=C
editor=$(command -v code || true)
if [[ -z "$editor" && -x /snap/bin/code ]]; then editor=/snap/bin/code; fi
{
    echo "Rescue 1122 | Local system check"
    grep '^PRETTY_NAME=' /etc/os-release || uname -s
    lscpu | awk -F: '/^Architecture:|^Model name:|^CPU\(s\):/ {print $0}'
    echo "Available logical processors: $(nproc)"
    free -h | awk '/^Mem:/ {print "RAM total:",$2," Available:",$7} /^Swap:/ {print "Swap total:",$2}'
    df -h . | awk 'NR==2 {print "Project disk free:",$4}'
    for resource in cpu.max memory.max; do
        path=/sys/fs/cgroup/$resource
        if [[ -r "$path" ]]; then
            case $(cat "$path") in
                max*) ;;
                *) echo "Linux cgroup $resource: $(cat "$path")" ;;
            esac
        fi
    done
    python3 --version || echo "Python 3 missing"
    if [[ -n "$editor" ]]; then
        version=$("$editor" --version 2>/dev/null | sed -n '1p') || version=unknown
        echo "VS Code: $version"
    else
        echo "VS Code command unavailable"
    fi
    for tool in osmium ogrinfo; do
        if command -v "$tool" >/dev/null; then echo "$tool installed"; else echo "$tool missing (optional for map work)"; fi
    done
} | tee system-specs.txt
if [[ ${1:-} == --specs ]]; then exit 0; fi
if command -v python3 >/dev/null; then
    python3 analyze.py
else
    echo 'Install Python first with sudo apt install python3'
fi
if [[ -n "$editor" ]]; then
    "$editor" --new-window "$PWD" "$PWD/system-specs.txt" "$PWD/analyze.py"
else
    echo "Open this folder in VS Code via File > Open Folder. Install VS Code if needed from https://code.visualstudio.com/download"
fi
