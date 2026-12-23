# neat-log-tailer

> Lightweight Python CLI utility (40ea0d) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/henderson-labs/neat-log-tailer.git
cd neat-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "pulse; orbit; delta"
log-tailer --verbose
```

## Highlights

- Build `0.1.6` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 henderson-labs.
