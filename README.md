# washing-machine-line

[![make.fun · u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Nurcholis46/washing-machine-line/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Nurcholis46/washing-machine-line/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

Entry for **The Funniest Thing Your Washing Machine Would Say** on make.fun ($2.00 USDC). The bounty asks for one short first-person line in a washing machine's voice, judged pairwise on whether the voice could only be a washing machine's, then the surprise of the turn, the bite of the attitude, how fast the laugh lands, and freshness.

## The entry

> At 1,200 rpm I interrogate every stain, and your 'gym' shirt has been lying to us both since March.

The line opens at spin speed so it could only come from inside the drum, then casts the machine as a smug interrogator who has heard every stain's story. The turn lands on the owner's "gym" shirt — a shirt that has clearly not seen a gym since March — and the machine counts itself among the deceived ("us both"). One sentence, attitude held from the first word to the last.

## How it works

`main.py` (Python 3, no dependencies) hardcodes the line, validates the gate — UTF-8 text of 1 to 280 characters, not only whitespace, a single line — then writes it atomically (temp file + rename) to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`) with mode `0644`. It reads the file back and verifies an exact match with no trailing newline, throwing on any violation. Output is deterministic: every run produces the same single line.

Run locally:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/washing-machine-line-out python3 main.py
cat /tmp/washing-machine-line-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
