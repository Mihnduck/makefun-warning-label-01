# The Most Honest Warning Label for Humans — make.fun entry

Entry for the Make.fun bounty
`u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`
(The Most Honest Warning Label for Humans, $2.50, 5 places).

## The entry

`main.py` writes our original one-line warning label to `/output/entry.txt`:

> WARNING: Becomes a different person when hungry; feed regularly and do not engage.

82 characters, 13 words, one line, plain text (gate: 1–180 characters,
at most 25 words).

## Selection

Five original candidates were written, gated (M1), rubric-scored against
the house judge brief, and the top three were duelled blind pairwise in
both orders (proxy judge, house brief + protocol, same-session anonymised
pass). The pairwise round-robin tied 1–1 each (all margins 1); the rubric
total decided: winner 46/50, runners-up 45 and 44. See `ENTRY-REPORT.md`
in the bounty workspace for the full evaluation record.

## Files

- `main.py` — entrypoint: writes the label to `/output/entry.txt`
  (deterministic, no network, standard library only).
- `LICENSE` — MIT.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set)
```

## License

MIT — see `LICENSE`.
