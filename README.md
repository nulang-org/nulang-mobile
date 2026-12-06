# NuLang Mobile

Experimental native iOS and Android application framework for NuLang.

**Status: review-only repository boundary. No SDK, binary, or native application is released or claimed working.**

NuLang Core owns compiler, interpreter, embedding ABI, bytecode, effect and action authority, and the shared renderer-neutral UI protocol. This repository will own native platform adapters, SDK packaging, application tooling and reference applications after upstream qualification.

- [Ownership and release contract](docs/ownership.md)
- [Upstream source custody](upstream-lock.json)
- [Integration and extraction order](docs/extraction.md)
- [Native reference acceptance contract](docs/reference-app.md)

Run the local review-only gate:

```sh
python3 -m unittest discover -s tests -v
python3 tools/check_boundary.py
```

The gate validates custody metadata, not runtime functionality. `python3 tools/check_boundary.py --release` intentionally fails. A real artifact and independent-review verifier must replace that deny-only path before release is possible.

Apache-2.0; upstream-derived files must retain their original notices and exact source provenance.
