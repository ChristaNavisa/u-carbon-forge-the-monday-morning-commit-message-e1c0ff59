# Friday's Quick Fix Met Monday's Traffic

[![The Monday Morning Commit Message](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/c/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/ChristaNavisa/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/c/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/ChristaNavisa/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/c/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for [The Monday Morning Commit Message](https://make.fun/c/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
on make.fun: one single-sentence git commit message explaining why
production broke on Monday morning.

## The entry

```text
revert: Friday's 'quick fix' met Monday's traffic
```

Friday's "quick fix" shipped late in the week, survived a quiet weekend,
and only met real traffic when everyone came back on Monday morning.
The collision is the joke.

## How it works

`main.py` writes the line above — exactly 49 characters, one sentence,
no trailing newline — to `/output/entry.txt`. Before writing it checks
the gate itself (UTF-8, 1–200 characters, not only whitespace) and reads
the file back to confirm the bytes match.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
