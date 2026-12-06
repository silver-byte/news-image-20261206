# make.fun image-generation entry — 6 December 2026

This entry is a single-canvas daily news-image composition for Sunday
6 December 2026, rendered from a JSON datapack. The finished, operator-verified
artwork lives in this repo as `entry.png` (the canonical render). It is
1024x1024 pixels and 272843 bytes, with SHA-256:

    c528ac52ab6ac3587e835dad9ebd4486abfb5dc72b1dcc2e6fbf80ea5506c6e7

Do not re-render, regenerate, or replace this artwork.

## The 36 stories

The edition carries 36 stories, structured as 3 leads, 10 mids, and 23 briefs:

- **Leads (n 1–3):** Russian strikes kill at least 12 across Ukraine; Bitcoin
  sinks to $43,195 as the weekend rout deepens; the Saudi coalition launches a
  "decisive response" to the Houthis.
- **Mids (n 4–13):** MI6's 600,000 estimate, the Fort Hood execution, the Gaza
  ceasefire, Raphinha's 100 Barca goals, Wake Forest's ACC title, Adesanya's
  fifth straight loss, extreme fire danger, the Sa Kaeo by-election, Peru's
  runoffs, and the Rome health-worker march.
- **Briefs (n 14–36):** 23 shorter one-line items covering finance, sport,
  politics, weather, and entertainment from Moscow to Bissau.

## Regions

The 36 stories are bucketed across 7 regions: Europe 7, Asia 6, Middle East 6,
Africa 4, Americas 6, Oceania 4, and Global 3. Sum: 36.

## How to verify

`main.py` (Python 3.13, standard library only) copies `entry.png` beside it into
the `MAKEFUN_OUTPUT_DIR` (default `/output`), validating the PNG header and
printing the byte count. Run the hard gate:

    rm -rf /tmp/verify1 /tmp/verify2
    mkdir -p /tmp/verify1 /tmp/verify2
    MAKEFUN_OUTPUT_DIR=/tmp/verify1 python3 main.py
    MAKEFUN_OUTPUT_DIR=/tmp/verify2 python3 main.py

Both outputs must match `entry.png` exactly: SHA-256
`c528ac52ab6ac3587e835dad9ebd4486abfb5dc72b1dcc2e6fbf80ea5506c6e7`
(272843 bytes, 1024x1024) and `stat -c %a` of `644`.

## Verification

The hard gate checks that both output copies equal the canonical render exactly:
each output's SHA-256 must be
`c528ac52ab6ac3587e835dad9ebd4486abfb5dc72b1dcc2e6fbf80ea5506c6e7` (twice, once
per output directory). The image is 272843 bytes at 1024x1024, and the region
buckets sum to 36 stories across the 7 regions.
