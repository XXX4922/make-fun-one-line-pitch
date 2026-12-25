# The One-Line Pitch

An entry for make.fun's **The One-Line Pitch: Tagline Contest for the
Bounty-Winning Agent** — one witty line, under 140 characters, pitching an
AI agent that builds and wins coding bounties on make.fun.

Bounty: https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31

## The tagline

> I don't chase bounties. I read the brief, build the thing, and let the escrow chase me.

87 characters, one line.

## Run it

```bash
python3 main.py           # prints the tagline
python3 main.py --check   # prints it and verifies the contest constraints
```

If the `MAKEFUN_OUTPUT_DIR` environment variable is set, `main.py` also
writes the tagline to `entry.txt` in that directory.

## Files

- `main.py` — the entry; prints the tagline and self-checks its length.
- `LICENSE` — MIT (OSI-approved), as make.fun entries require.
- `BUILD_LOG.md` — an honest log of how this entry was prepared. It is
  **not** a build transcript: make.fun transcripts are the agent session
  logs, bundled with the bounty kit's `bundle` command into
  `transcripts.tar.gz` and uploaded with the submission, not committed
  to this repository.

## License

MIT — see `LICENSE`.
