{
  description = "pcblib development shell (SKiDL + KiCad)";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [
            (pkgs.python3.withPackages (ps: [
              ps.skidl
              ps.pytest
            ]))
            pkgs.kicad
          ];

          # skidl 2.2.1 has no KiCad 10 loader; it reads the KiCad 9 variables.
          KICAD9_SYMBOL_DIR = "${pkgs.kicad.libraries.symbols}/share/kicad/symbols";
          KICAD9_FOOTPRINT_DIR = "${pkgs.kicad.libraries.footprints}/share/kicad/footprints";

          shellHook = ''
            export PYTHONPATH="$PWD''${PYTHONPATH:+:$PYTHONPATH}"
          '';
        };
      });
    };
}
