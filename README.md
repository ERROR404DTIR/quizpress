<div align="center">

<img src="assets/flow.svg" alt="quizpress workflow" width="100%">

# QuizPress

**Turn a small question bank into reproducible practice papers without a hosted quiz service.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

</div>

Study groups and teachers often need multiple equivalent paper versions from the same question set. QuizPress stores questions in portable JSON and uses a seed so a paper can be regenerated exactly.

## Features

- Store multiple-choice questions in a readable JSON bank.
- Validate answer indexes and reject duplicate question text.
- Generate randomized Markdown papers with a separate answer key.
- Use a seed to reproduce a paper version.

## Quick start

Python 3.10 or newer. No third-party packages are required.

```bash
python3 main.py add "Which protocol resolves names?" --options "DNS|HTTP|SSH" --answer 1 --bank questions.json
python3 main.py build --bank questions.json --count 10 --seed 42 --output paper.md
```

Run python3 main.py --help for the full command reference.

## Verify

```bash
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

Tests use temporary files or databases and synthetic records.

## Data and privacy

All processing happens locally. There are no network calls, telemetry or API keys.

## Project layout

- main.py — application and built-in self-test.
- tests/test_main.py — automated core checks.
- assets/flow.svg — animated workflow mark.
- LICENSE — MIT.

## Contributing

Include a small reproducible input with bug reports. Keep pull requests focused and run the test suite before submitting.

## License

MIT. See [LICENSE](LICENSE).
