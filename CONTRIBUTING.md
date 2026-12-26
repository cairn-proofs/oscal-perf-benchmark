# Contribute

Reports from people who run the benchmark with their own tool are the most useful contribution now. Open an issue when
a rule is unclear, when it does not fit your tool, or when it favors one tool.

The [Code of Conduct](.github/CODE_OF_CONDUCT.md) applies to each contribution. Report a security problem as the
[security policy](.github/SECURITY.md) states, not in a public issue.

## Rules for a change

1. State the reason in an issue or in the pull request.
2. A change that helps one tool only is not accepted.
3. A change that can move a result raises the benchmark version.

## Change a requirement

The specs in [openspec/specs/](openspec/specs/) are the normative text. A change to them is an
[OpenSpec](https://github.com/Fission-AI/OpenSpec) change in `openspec/changes/`. For a large change, open an issue first.

One pull request carries the change from proposal to archive. The commit that changes the main specs also updates the
identifier ledger, [openspec/spec-ids.yaml](openspec/spec-ids.yaml). An identifier is never used again.

## Run the checks

[mise](https://mise.jdx.dev/) installs the tools of [mise.toml](mise.toml):

```sh
mise install
openspec validate --all --strict
python3 -m unittest discover tests
python3 scripts/inputs.py
```

CI runs the same checks. A pull request needs them to pass, and each commit needs a
[verified signature](https://docs.github.com/en/authentication/managing-commit-signature-verification).

## License

Contributions are under the [Apache License 2.0](LICENSE), the license of this repository.
