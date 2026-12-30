{
  description = "Static web app that finds ping spikes in WoWs replays";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
    rust-overlay = {
      url = "github:oxalica/rust-overlay";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = { self, nixpkgs, flake-utils, rust-overlay }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs {
          inherit system;
          overlays = [ rust-overlay.overlays.default ];
        };

        # minimal (rustc + cargo + rust-std) keeps CI lean — the default profile
        # pulls rust-docs (~140 MiB) on every fresh runner. clippy and rustfmt
        # are tiny extensions that the dev shell still wants.
        rustToolchain = pkgs.rust-bin.stable.latest.minimal.override {
          targets = [ "wasm32-unknown-unknown" ];
          extensions = [ "clippy" "rustfmt" ];
        };

        # Need Tailwind v4 syntax. tailwindcss_4 if available, else fall through.
        tailwind = pkgs.tailwindcss_4 or pkgs.tailwindcss;

        commonTools = [
            rustToolchain
            pkgs.wasm-pack
            pkgs.wasm-bindgen-cli
            pkgs.binaryen
            tailwind
            pkgs.nodejs
            pkgs.pnpm
        ];
      in
      {
        devShells.default = pkgs.mkShell {
          packages = commonTools ++ [
            pkgs.git
            pkgs.python3
          ];

          shellHook = ''
            echo " dev shell"
            echo "  nix run .#build  - build facehasm/web/"
            echo "  nix run .#serve  - serve facehasm/web/ at http://localhost:8080"
          '';
        };

        # nix run .#build runs ./build-dep.sh with the right PATH. Output lands in
        # ./web rather than the nix store so cargo can pull from crates.io.
        apps.build = {
          type = "app";
          program = toString (pkgs.writeShellScript "build" ''
            export PATH=${pkgs.lib.makeBinPath commonTools}:$PATH

            # Build Rust/WASM
            bash ./facehasm/build-dep.sh

            # Build Vue
            cd facehasm/vueport
            pnpm install --frozen-lockfile
            pnpm build
          '');
        };
        # nix run .#serve [port]  - serve ./web locally after a build.
        apps.serve = {
          type = "app";
          program = toString (pkgs.writeShellScript "serve" ''
            PORT=''${1:-8080}
            if [ ! -f facehasm/vueport/dist/index.html ]; then
              echo "facehasm/vueport/dist not built yet. Run ./build-dep.sh or nix run .#build first." >&2
              exit 1
            fi
            echo "Serving facehasm/vueport/dist at http://localhost:$PORT"
            exec ${pkgs.python3}/bin/python3 -m http.server "$PORT" -d facehasm/vueport/dist
          '');
        };
        apps.default = self.apps.${system}.serve;

        formatter = pkgs.nixpkgs-fmt;
      });
}
