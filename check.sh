#!/usr/bin/env bash
set -euo pipefail
map=${1:?Pass the path to your map}
test -f "$map" || { echo "File missing"; exit 1; }
grep '^PRETTY_NAME=' /etc/os-release
lscpu | grep -E 'Architecture|Model name|^CPU\(s\)' || true
free -h
df -h . | awk 'NR==2 {print "Workspace free:",$4}'
stat -c 'Map bytes %s' "$map"
file -b "$map"
case "${map,,}" in
*.pbf|*.osm|*.osm.bz2)
 osmium fileinfo -e "$map"
 echo 'Named Narowal features (a name match alone cannot establish district coverage)'
 osmium tags-filter -R "$map" 'name=Narowal' 'name:en=Narowal' -f opl | cut -c1-240 | sed -n '1,10p'
 ;;
*.tif|*.tiff) gdalinfo "$map";;
*) ogrinfo -ro -al -so "$map";;
esac
