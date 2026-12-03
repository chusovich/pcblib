# pcblib

Reusable [SKiDL](https://github.com/devbisme/skidl) components for building PCB
netlists, using KiCad's standard symbol and footprint libraries.

## Development

The Nix dev shell provides Python, SKiDL, pytest, and the KiCad libraries:

```sh
nix develop
pytest
python examples/decoupling_example.py
```

## Using pcblib from another project

Add it as a flake input:

```nix
{
  inputs.pcblib.url = "github:chusovich/pcblib";

  outputs = { self, nixpkgs, pcblib }: {
    # pcblib.packages.<system>.default is a Python package
    # that can be added to a Python environment.
  };
}
```

Or install it with pip from a checkout:

```sh
pip install -e .
```

## Layout

```
pcblib/
  power/        power-related circuits (decoupling, ...)
examples/       complete example circuits
tests/          pytest checks that components build correctly
```

## License

MIT. See [LICENSE](LICENSE).
