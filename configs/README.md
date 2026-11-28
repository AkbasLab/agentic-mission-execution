# configs

[Homepage](../README.md)

| | |
|---|---|
| [`frozen.toml`](frozen.toml) | Every frozen version of the flying code: number, date, a note of what changed and why, and a fingerprint of each frozen file. Readable list: [`VERSIONS.md`](../agentic-mission-execution/VERSIONS.md) |
| [`llm/`](llm/) | The model manifests: `default.toml` (the pinned `llama3.3:70b`, 8,192-token context) and `nav16k.toml` (the same at 16,384, for the team runs since v21) |
| [`guardian/`](guardian/) | The safety guardian's limits |
| [`staticmap/`](staticmap/) | The town map's manifest: which map file, clearances, floor and ceiling, the speed allowance table |
| [`keepout/`](keepout/) | The square kept clear round a teammate gone silent |
| [`scenarios/`](scenarios/) | The mission briefs the package reads its geometry from |
