#!/bin/bash
set -e

# Change to the crate directory
cd "$(dirname "$0")"

# Build for the web target
# This generates a 'pkg' folder containing the .wasm and .js glue code
wasm-pack build --target web --out-dir vueport/src/pkg

echo "Build complete. Output in facehasm/pkg/"
