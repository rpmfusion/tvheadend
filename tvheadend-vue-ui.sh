#!/bin/sh
# Fetch the Vue UI built by upstream CI for a snapshot tarball, and print the
# Provides and licenses for the npm modules it bundles
# Usage: tvheadend-vue-ui.sh TARBALL

set -eu

TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT
tar -xzf "$1" -C "$TMP_DIR" --strip-components=1

make -s -C "$TMP_DIR" -f Makefile.webui-vue libcacheget ROOTDIR=. BUILDDIR="$PWD" >&2

# Runtime dependencies, without the parts of Vue only used at build time
VUE_DIR=$TMP_DIR/src/webui/static-vue
jq -r --slurpfile manifest "$VUE_DIR/package.json" '
    .packages as $lock
    | {todo: ($manifest[0].dependencies | keys), seen: []}
    | until(.todo == [];
        .todo[0] as $name
        | .todo |= .[1:]
        | if any(.seen[]; . == $name) or ($name | IN("@vue/compiler-core",
                "@vue/compiler-dom", "@vue/compiler-sfc", "@vue/compiler-ssr",
                "@vue/server-renderer", "csstype"))
          then .
          else .seen += [$name]
              | .todo += ($lock["node_modules/" + $name].dependencies // {} | keys)
          end)
    | .seen | sort
    | (.[] | "Provides:       bundled(npm(\(.))) = \($lock["node_modules/" + .].version)"),
      "License of bundled npm modules: \(map($lock["node_modules/" + .].license) | unique | join(" AND "))"
' "$VUE_DIR/package-lock.json"
