# nelis

nelis checks SQL migration files for DROP statements without IF EXISTS; this checker is one Python file with no dependencies.

Reports DROP TABLE, INDEX, VIEW, SEQUENCE and SCHEMA statements in SQL migrations that lack IF EXISTS.

## Install

```sh
git clone https://github.com/gomyx/nelis
cd nelis
```

It needs Python 3.10 or newer and nothing else: the whole tool is `main.py`.

## Usage

```sh
python3 main.py sample.sql
```

Pass several files at once, or `-` to read standard input. From your own code:

```python
from main import check

with open("sample.sql", encoding="utf-8") as f:
    for line, message in check(f.read()):
        print(line, message)
```

## What it checks

- `DROP TABLE`, `DROP INDEX`, `DROP VIEW`, `DROP SEQUENCE` or `DROP SCHEMA` with no `IF EXISTS`.
- Text after `--` on a line is treated as a comment and skipped.
- Several statements on one line are each reported.

## Options

| Option | Effect |
|---|---|
| `--json` | print one JSON object per finding |
| `--quiet` | print nothing; only set the exit status |
| `--max N` | stop after N findings |

## Example

Running it on the `sample.sql` file in this repository prints:

```text
sample.sql:3: DROP TABLE without IF EXISTS
sample.sql:4: DROP INDEX without IF EXISTS
sample.sql:4: DROP VIEW without IF EXISTS
```

## Exit status

`0` when nothing is found, `1` when there are findings, `2` when a file cannot be read.

## Use in CI

Run `python3 main.py <files>` as a build step. The job fails when nelis finds DROP statements without IF EXISTS in your SQL migration files, and the log shows each file and line. Add `--json` if another tool reads the output.

## Design

- Findings are sorted by line, so two runs over the same input print the same report.
- Findings go to standard output and errors to standard error.
- No network access, no configuration file and no dependencies; flags only.

## FAQ

**Does it change my files?**
No. nelis only reads its input and never writes to it.

**Can it check many files at once?**
Yes. Pass them all on the command line; the exit status covers the whole run.

## Background

A migration that drops an object without IF EXISTS fails when it is re-run after a partial apply. PostgreSQL, MySQL, SQLite and SQL Server all accept IF EXISTS on DROP TABLE. Down migrations are run far less often than up migrations, so their mistakes surface late. Comments can hide parts of a statement from tools that split on semicolons naively.

## Limitations

It does not parse block comments or string literals that contain the word DROP.

## License

MIT. See [LICENSE](LICENSE).
