# Security Policy

## Supported Versions

| Version | Supported | Python Compatibility |
| :--- | :--- | :--- |
| `1.0.x` | Yes | CPython `3.9` – `3.15+` |

## Threat Model & Guarantees

- **Zero Third-Party Dependencies**: `pure-relations` depends exclusively on the Python standard library, avoiding transitive supply-chain risk.
- **No Runtime Floating-Point Coercion**: Core interfaces reject IEEE `float` inputs (`TypeError`) so truncation and rounding drift cannot slip silently into exact verification paths.
- **Deterministic Local Computation**: Verification and audit commands operate purely in memory on local inputs without network calls, subprocess execution of user strings, `eval`/`exec`, or `pickle`.

## Reporting a Vulnerability

If you find an algorithmic complexity denial-of-service, parser bug, or verification bypass:

1. Please use **GitHub Private Vulnerability Reporting** on <https://github.com/TheCosmicPattern/axioms/security/advisories/new> instead of opening a public issue if downstream users could be affected.
2. Include a minimal standard-library Python reproduction snippet and your Python version (`python3 --version`).
3. Verified issues are patched with explicit failing-twin regression tests in `verification/`.
