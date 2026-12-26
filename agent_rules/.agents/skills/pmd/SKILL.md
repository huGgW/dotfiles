---
name: pmd
description: >
  Run PMD static analysis (`pmd check`) and copy/paste detection (`pmd cpd`)
  from the CLI, then summarize the findings. Use when the user asks to run PMD,
  lint or statically analyze Java/Kotlin/Apex/JavaScript/XML code with PMD,
  check a PMD ruleset, find duplicated code with CPD, or mentions "pmd",
  "pmd check", "pmd cpd", "PMD 돌려줘", "정적 분석 해줘 (PMD)", "중복 코드 찾아줘".
  Do not use it for writing custom PMD rules or for configuring PMD inside a
  Maven/Gradle build unless the user asks.
---

# PMD CLI

Run PMD read-only against the requested scope and report findings. Do not edit
source files or ruleset files unless the user asks for fixes.

## 1. Preflight

```bash
pmd --version          # requires a Java runtime; installed via `brew install pmd`
```

- If `pmd` is missing, report it and suggest `brew install pmd`. Do not install
  without approval.
- PMD has no default ruleset: `pmd check` fails with exit 2 without `-R`.
  Choose the ruleset in this order:
  1. The ruleset the user named.
  2. An existing project ruleset: `pmd-ruleset.xml`, `ruleset.xml`,
     `config/pmd/*.xml`, `.pmd/*.xml`, or one referenced by `pom.xml` /
     `build.gradle(.kts)`.
  3. The built-in quickstart: `rulesets/java/quickstart.xml` or
     `rulesets/apex/quickstart.xml`. Only Java and Apex ship one.
  4. Other languages: `category/<lang>/errorprone.xml,category/<lang>/bestpractices.xml`.
  State which ruleset was used in the report.
- Pick the narrowest input scope that answers the request (changed files,
  a module, or `src/main/java`), not the whole repository by default.

## 2. Analyze with `pmd check`

Base command:

```bash
pmd check \
  -d <path>[,<path>...] \
  -R <ruleset>[,<ruleset>...] \
  -f text \
  --no-progress \
  -z "$PWD"                 # print paths relative to the project root
```

Ruleset references (`-R`), comma-separated or repeated:

| Reference | Meaning |
| --- | --- |
| `path/to/ruleset.xml` | Project ruleset (preferred when present) |
| `rulesets/java/quickstart.xml` | Curated Java default; good first run |
| `category/java/bestpractices.xml` | Whole category (`bestpractices`, `codestyle`, `design`, `documentation`, `errorprone`, `multithreading`, `performance`, `security`) |
| `category/java/errorprone.xml/EmptyCatchBlock` | Single rule |

Replace `java` with `kotlin`, `apex`, `ecmascript`, `xml`, `pom`, etc. for
other languages. Rule docs: `https://docs.pmd-code.org/latest/pmd_rules_<lang>.html`.

Useful options:

| Option | Use |
| --- | --- |
| `-f json -r <file>` | Machine-readable report to parse; also `sarif`, `xml`, `csv`, `html`, `codeclimate` (full list in `pmd check --help`) |
| `--minimum-priority <1-5 \| High \| Medium ...>` | Drop low-priority rules (1 = High) |
| `--cache <file>` | Incremental analysis; use a file outside the repo or an ignored path |
| `--file-list <file>` | Analyze only listed files (e.g. changed files) |
| `--exclude <path>...` | Exclude generated or vendored code |
| `--aux-classpath <cp>` | Java type resolution; improves accuracy of type-aware rules |
| `--use-version java-21` | Pin language version |
| `--no-fail-on-violation` | Exit 0 even when violations exist |
| `PMD_JAVA_OPTS="--enable-preview"` | Env var for preview language features |

Analyze only changed Java files:

```bash
git diff --name-only --diff-filter=d origin/main...HEAD -- '*.java' > "$TMPDIR/pmd-files.txt"
pmd check --file-list "$TMPDIR/pmd-files.txt" -R rulesets/java/quickstart.xml -f text --no-progress -z "$PWD"
```

Type resolution for a Gradle/Maven project (only when the user wants higher
accuracy and building the classpath is cheap):

```bash
# Maven
mvn -q dependency:build-classpath -Dmdep.outputFile="$TMPDIR/cp.txt"
pmd check -d src/main/java -R <ruleset> --aux-classpath "target/classes:$(cat "$TMPDIR/cp.txt")" -f text --no-progress
```

Without `--aux-classpath`, PMD warns about incomplete type resolution; mention
this as a possible source of false negatives/positives rather than failing.

## 3. Detect duplicates with `pmd cpd`

```bash
pmd cpd -d <path> -l <language> --minimum-tokens 100 -f text -z "$PWD"
```

- `--minimum-tokens` is required; 100 is a reasonable default, lower it (50)
  for stricter checks.
- Optional: `--ignore-literals`, `--ignore-identifiers`, `--ignore-annotations`
  to catch renamed copies; `-f markdown|xml|csv` for other outputs.
- CPD supports more languages than `pmd check` (e.g. `go`, `python`, `ruby`,
  `cpp`, `cs`, `php`, `swift`, `dart`); see `pmd cpd --help`.

## 4. Exit codes

Do not treat non-zero exit as a tool failure without checking which one:

| Code | Meaning |
| --- | --- |
| 0 | No violations, no recoverable errors |
| 1 | PMD crashed with an exception |
| 2 | Invalid CLI usage |
| 4 | Violations found (normal result) |
| 5 | Recoverable errors (parse failure, rule exception); results may be incomplete |

For exit 5, report which files or rules failed (they appear in the report and
on stderr) because they are false negatives. Logs go to stderr; use `-r` when
the report must stay clean.

## 5. Report

Lead with the totals, then group findings:

1. Command, ruleset, scope, and exit code.
2. Violation count by rule and by priority; mention processing errors.
3. The most important findings with `file:line`, rule name, and message. Prefer
   high-priority and `errorprone` / `security` / `multithreading` findings over
   style noise.
4. Note likely false positives (e.g. missing aux classpath, generated code) and
   suggest an exclusion or ruleset tweak only if useful.

For large reports, write JSON with `-f json -r <file>` and summarize from it
instead of pasting raw output. Keep report files out of the repository unless
the user asks for them.
