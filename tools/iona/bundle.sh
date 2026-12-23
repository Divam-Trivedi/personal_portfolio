#!/bin/sh
# Bundle the IONA viewer (three.js + urdf-loader) into assets/js/iona.js.
# Needs: npm i three urdf-loader esbuild   (run in the directory given as $1)
set -e
B="${1:?usage: bundle.sh <dir with node_modules>}"
cd "$(dirname "$0")"
cp iona.src.js "$B/iona.src.js"
(cd "$B" && npx esbuild iona.src.js --bundle --minify --format=iife --outfile="$OLDPWD/../../assets/js/iona.js")
