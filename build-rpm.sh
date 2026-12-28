#!/bin/sh
set -eu

if [ "$#" -lt 1 ]; then
    echo "usage: $0 <path/to/spec> [extra rpmbuild args...]" >&2
    exit 2
fi

repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
spec=$1
shift

case "$spec" in
    /*) ;;
    *) spec=$(CDPATH= cd -- "$(dirname -- "$spec")" && pwd)/$(basename -- "$spec") ;;
esac

if [ ! -f "$spec" ]; then
    echo "spec not found: $spec" >&2
    exit 1
fi

spec_dir=$(dirname -- "$spec")
topdir=${RPMBUILD_TOPDIR:-"$repo_dir/.rpmbuild"}

mkdir -p "$topdir/BUILD" "$topdir/BUILDROOT" "$topdir/RPMS" "$topdir/SOURCES" "$topdir/SPECS" "$topdir/SRPMS"

for f in "$spec_dir"/*; do
    [ -f "$f" ] || continue
    case "$f" in
        *.spec) ;;
        *) cp -f "$f" "$topdir/SOURCES/" ;;
    esac
done

cp -f "$spec" "$topdir/SPECS/"

exec rpmbuild --define "_topdir $topdir" -ba --nocheck \
    "$topdir/SPECS/$(basename -- "$spec")" "$@"
