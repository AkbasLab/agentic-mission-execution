# results -- every run's record

[Homepage](../../README.md) · **[Every run in one table: `RUNS.md`](RUNS.md)** · [The story](../README.md#the-story-chapter-by-chapter)

Start with [`RUNS.md`](RUNS.md): each run with its date, kind, verdict, lowest battery and visits, and a link to its
summary (regenerate it with `make_runs_index.py` after adding a run). The files here are named

    <kind>-<where>-<date>-<time>-<label>.<what>

| Part | Values |
|---|---|
| kind | `nav-flight` (one drone, a fixed planned route), `nav-agent` (one drone, an agent choosing), `nav-team` (a team), `speed-test` |
| where | `airsim` = live in CarlaAir; `mock` = the mock simulator |
| label | the run's settings, e.g. `team4h-v20-t10-4-start2-...-bid`: four-hour team, freeze v20, 10 s thinking, 4 drones, start seed 2, with bids |
| what | `.md` the summary (read this); `.jsonl.gz` the full record; `serve-*.log.gz` the model servers' logs; `nav-split-*-jobNNNNN.txt` the Vega job's printout; `replay-*.json` replays of a run's asks |
