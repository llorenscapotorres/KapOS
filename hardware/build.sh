#!/bin/sh
cd "$(dirname "$0")"
rm -rf build && mkdir build
find . -path ./build -prune -o \( -name '*.hdl' -o -name '*.tst' -o -name '*.cmp' \) -type f -exec cp {} build/ \;