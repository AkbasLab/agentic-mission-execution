# Every run

All 228 runs of Agentic Mission Execution, oldest first, generated from the summaries in this folder by `make_runs_index.py`.
Each has its record (`.jsonl.gz`, or `.jsonl` for the early ones) beside its summary (`.md`). *live* = flown in CarlaAir;
*mock* = the mock simulator, the model on Vega or the rule policy. What each run tested and found is in
the [chapters](../README.md#the-story-chapter-by-chapter), in date order.

| When | Kind | Where | Drones | Policy | Label | Verdict | Lowest battery % | Team visits | Summary |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-11 21:26 | nav-flight | live | 1 |  | live1 | **NOT MET** |  |  | [summary](nav-flight-airsim-20261111-212635-live1.md) |
| 2026-11-11 21:29 | nav-flight | live | 1 |  | live1 | **NOT MET** |  |  | [summary](nav-flight-airsim-20261111-212940-live1.md) |
| 2026-11-11 21:59 | nav-flight | live | 1 |  | live1 | MET |  |  | [summary](nav-flight-airsim-20261111-215959-live1.md) |
| 2026-11-11 22:15 | nav-flight | live | 1 |  | live2 | MET |  |  | [summary](nav-flight-airsim-20261111-221530-live2.md) |
| 2026-11-14 00:03 | nav-flight | live | 1 |  | live3 | MET |  |  | [summary](nav-flight-airsim-20261114-000357-live3.md) |
| 2026-11-14 00:14 | speed-test | live | 1 |  | s2 | -- |  |  | [summary](speed-test-airsim-20261114-001416-s2.md) |
| 2026-11-14 00:47 | nav-flight | mock | 1 |  | -- | -- |  |  | [summary](nav-flight-mock-20261114-004703.md) |
| 2026-11-14 00:56 | nav-flight | live | 1 |  | live5 | MET |  |  | [summary](nav-flight-airsim-20261114-005611-live5.md) |
| 2026-11-14 01:09 | nav-agent | mock | 1 | llm | first | MET |  |  | [summary](nav-agent-mock-20261114-010938-first.md) |
| 2026-11-14 09:29 | nav-agent | mock | 1 | llm | -- | MET |  |  | [summary](nav-agent-mock-20261114-092915.md) |
| 2026-11-14 09:39 | nav-agent | mock | 1 | llm | d1 | MET |  |  | [summary](nav-agent-mock-20261114-093934-d1.md) |
| 2026-11-14 09:50 | nav-agent | mock | 1 | llm | e-check | MET |  |  | [summary](nav-agent-mock-20261114-095036-e-check.md) |
| 2026-11-14 10:06 | nav-agent | mock | 1 | llm | d2 | MET |  |  | [summary](nav-agent-mock-20261114-100641-d2.md) |
| 2026-11-14 13:09 | nav-agent | live | 1 | rule | e1 | MET |  |  | [summary](nav-agent-airsim-20261114-130921-e1.md) |
| 2026-11-14 13:13 | nav-agent | live | 1 | rule | e1 | MET |  |  | [summary](nav-agent-airsim-20261114-131354-e1.md) |
| 2026-11-14 13:39 | nav-agent | live | 1 | rule | e1 | MET |  |  | [summary](nav-agent-airsim-20261114-133918-e1.md) |
| 2026-11-14 13:49 | nav-agent | live | 1 | rule | e1 | MET |  |  | [summary](nav-agent-airsim-20261114-134921-e1.md) |
| 2026-11-14 14:01 | nav-agent | live | 1 | llm | e2 | MET |  |  | [summary](nav-agent-airsim-20261114-140154-e2.md) |
| 2026-11-14 17:23 | nav-agent | mock | 1 | llm | f2 | MET |  |  | [summary](nav-agent-mock-20261114-172356-f2.md) |
| 2026-11-14 17:41 | nav-agent | mock | 1 | llm | f2 | **NOT MET** |  |  | [summary](nav-agent-mock-20261114-174149-f2.md) |
| 2026-11-14 19:29 | nav-agent | live | 1 | llm | f4 | **NOT MET** |  |  | [summary](nav-agent-airsim-20261114-192917-f4.md) |
| 2026-11-15 03:24 | nav-flight | live | 1 |  | v10 | MET |  |  | [summary](nav-flight-airsim-20261115-032403-v10.md) |
| 2026-11-15 11:30 | nav-team | mock | 4 | rule | s1-4b | MET | 23.3 | 323 | [summary](nav-team-mock-20261115-113007-s1-4b.md) |
| 2026-11-15 11:43 | nav-team | mock | 2 | rule | s1-2b | MET | 24.4 | 155 | [summary](nav-team-mock-20261115-114300-s1-2b.md) |
| 2026-11-15 11:47 | nav-team | mock | 2 | llm | s1-echob | MET | 24.4 | 155 | [summary](nav-team-mock-20261115-114733-s1-echob.md) |
| 2026-11-15 23:03 | nav-team | mock | 2 | llm | s2-2 | **NOT MET (a model server failed)** | 55.1 | 73 | [summary](nav-team-mock-20261115-230346-s2-2.md) |
| 2026-11-15 23:27 | nav-team | mock | 2 | rule | vega-rule | MET | 24.4 | 155 | [summary](nav-team-mock-20261115-232758-vega-rule.md) |
| 2026-11-15 23:39 | nav-team | mock | 4 | llm | s2-4v | MET | 20.1 | 200 | [summary](nav-team-mock-20261115-233950-s2-4v.md) |
| 2026-11-16 01:32 | nav-team | mock | 2 | llm | s2-2v | **NOT MET** | 0.0 | 136 | [summary](nav-team-mock-20261116-013228-s2-2v.md) |
| 2026-11-16 09:38 | nav-team | mock | 2 | rule | v11-2 | MET | 24.9 | 151 | [summary](nav-team-mock-20261116-093817-v11-2.md) |
| 2026-11-16 09:38 | nav-team | mock | 4 | rule | v11-4 | MET | 24.9 | 319 | [summary](nav-team-mock-20261116-093817-v11-4.md) |
| 2026-11-16 10:06 | nav-team | mock | 2 | llm | s2-2-v11 | MET | 20.1 | 135 | [summary](nav-team-mock-20261116-100600-s2-2-v11.md) |
| 2026-11-16 10:32 | nav-team | mock | 4 | llm | s2-4-v11 | **NOT MET** | 19.3 | 84 | [summary](nav-team-mock-20261116-103210-s2-4-v11.md) |
| 2026-11-16 14:46 | nav-team | mock | 2 | llm | s2-2-r1 | MET | 20.1 | 135 | [summary](nav-team-mock-20261116-144645-s2-2-r1.md) |
| 2026-11-16 15:15 | nav-team | mock | 4 | llm | s2-4-r1 | **NOT MET** | 19.3 | 84 | [summary](nav-team-mock-20261116-151516-s2-4-r1.md) |
| 2026-11-16 19:23 | nav-team | mock | 2 | llm | s2-2-start1 | **NOT MET** | 19.9 | 162 | [summary](nav-team-mock-20261116-192313-s2-2-start1.md) |
| 2026-11-16 20:29 | nav-team | mock | 2 | llm | s2-2-clock-start1 | MET | 20.7 | 118 | [summary](nav-team-mock-20261116-202924-s2-2-clock-start1.md) |
| 2026-11-16 20:29 | nav-team | mock | 4 | llm | s2-4-clock-start1 | **NOT MET** | 40.3 | 19 | [summary](nav-team-mock-20261116-202924-s2-4-clock-start1.md) |
| 2026-11-16 20:58 | nav-team | mock | 2 | llm | s2-2-clock-start2 | **NOT MET** | 20.4 | 125 | [summary](nav-team-mock-20261116-205829-s2-2-clock-start2.md) |
| 2026-11-16 21:29 | nav-team | mock | 4 | llm | s2-4-clock-start2 | MET | 26.3 | 118 | [summary](nav-team-mock-20261116-212957-s2-4-clock-start2.md) |
| 2026-11-16 23:08 | nav-team | mock | 2 | llm | s2-2-clock-start3 | **NOT MET** | 19.9 | 138 | [summary](nav-team-mock-20261116-230816-s2-2-clock-start3.md) |
| 2026-11-16 23:24 | nav-team | mock | 4 | llm | s2-4-clock-start3 | MET | 25.5 | 124 | [summary](nav-team-mock-20261116-232419-s2-4-clock-start3.md) |
| 2026-11-16 23:35 | nav-team | mock | 2 | llm | s2-2-clock-start0 | **NOT MET** | 19.9 | 132 | [summary](nav-team-mock-20261116-233557-s2-2-clock-start0.md) |
| 2026-11-17 00:02 | nav-team | mock | 4 | llm | s2-4-clock-start0 | MET | 29.8 | 111 | [summary](nav-team-mock-20261117-000217-s2-4-clock-start0.md) |
| 2026-11-17 08:52 | nav-team | mock | 2 | rule | v12-2 | MET | 24.9 | 151 | [summary](nav-team-mock-20261117-085253-v12-2.md) |
| 2026-11-17 08:52 | nav-team | mock | 4 | rule | v12-4 | MET | 24.9 | 319 | [summary](nav-team-mock-20261117-085253-v12-4.md) |
| 2026-11-17 11:10 | nav-team | mock | 4 | llm | s2-4-free-start0 | **NOT MET** | 19.9 | 220 | [summary](nav-team-mock-20261117-111026-s2-4-free-start0.md) |
| 2026-11-17 12:21 | nav-team | mock | 2 | llm | s2-2-free-start0 | MET | 21.0 | 120 | [summary](nav-team-mock-20261117-122110-s2-2-free-start0.md) |
| 2026-11-17 12:48 | nav-team | mock | 4 | llm | s2-4-free-start1 | MET | 20.4 | 221 | [summary](nav-team-mock-20261117-124823-s2-4-free-start1.md) |
| 2026-11-17 13:42 | nav-team | mock | 2 | llm | s2-2-free-start1 | **NOT MET** | 20.3 | 129 | [summary](nav-team-mock-20261117-134219-s2-2-free-start1.md) |
| 2026-11-17 13:59 | nav-team | mock | 4 | llm | s2-4-free-start2 | MET | 20.5 | 232 | [summary](nav-team-mock-20261117-135912-s2-4-free-start2.md) |
| 2026-11-17 14:09 | nav-team | mock | 2 | llm | s2-2-free-start2 | MET | 20.3 | 128 | [summary](nav-team-mock-20261117-140915-s2-2-free-start2.md) |
| 2026-11-17 14:36 | nav-team | mock | 4 | llm | s2-4-free-start3 | **NOT MET** | 20.2 | 217 | [summary](nav-team-mock-20261117-143634-s2-4-free-start3.md) |
| 2026-11-17 15:14 | nav-team | mock | 2 | llm | s2-2-free-start3 | MET | 21.0 | 132 | [summary](nav-team-mock-20261117-151402-s2-2-free-start3.md) |
| 2026-11-17 22:39 | nav-team | mock | 2 | llm | s2-2-finish-start0 | MET | 20.9 | 134 | [summary](nav-team-mock-20261117-223911-s2-2-finish-start0.md) |
| 2026-11-17 22:39 | nav-team | mock | 4 | llm | s2-4-finish-start0 | **NOT MET** | 19.6 | 216 | [summary](nav-team-mock-20261117-223911-s2-4-finish-start0.md) |
| 2026-11-17 23:08 | nav-team | mock | 4 | llm | s2-4-finish-start1 | **NOT MET** | 20.3 | 222 | [summary](nav-team-mock-20261117-230858-s2-4-finish-start1.md) |
| 2026-11-17 23:51 | nav-team | mock | 2 | llm | s2-2-finish-start1 | MET | 21.2 | 129 | [summary](nav-team-mock-20261117-235127-s2-2-finish-start1.md) |
| 2026-11-18 00:20 | nav-team | mock | 2 | llm | s2-2-finish-start2 | MET | 21.5 | 123 | [summary](nav-team-mock-20261118-002014-s2-2-finish-start2.md) |
| 2026-11-18 00:20 | nav-team | mock | 4 | llm | s2-4-finish-start2 | **NOT MET** | 20.2 | 216 | [summary](nav-team-mock-20261118-002003-s2-4-finish-start2.md) |
| 2026-11-18 00:48 | nav-team | mock | 4 | llm | s2-4-finish-start3 | MET | 20.1 | 241 | [summary](nav-team-mock-20261118-004845-s2-4-finish-start3.md) |
| 2026-11-18 01:26 | nav-team | mock | 2 | llm | s2-2-finish-start3 | MET | 20.1 | 124 | [summary](nav-team-mock-20261118-012608-s2-2-finish-start3.md) |
| 2026-11-18 16:57 | nav-team | mock | 2 | rule | s2b-rule-2 | MET | 24.9 | 142 | [summary](nav-team-mock-20261118-165703-s2b-rule-2.md) |
| 2026-11-18 16:57 | nav-team | mock | 4 | rule | s2b-rule-4 | MET | 24.9 | 291 | [summary](nav-team-mock-20261118-165703-s2b-rule-4.md) |
| 2026-11-18 17:55 | nav-team | mock | 4 | llm | s2b-4-start0 | **NOT MET** | 26.2 | 165 | [summary](nav-team-mock-20261118-175552-s2b-4-start0.md) |
| 2026-11-18 19:23 | nav-team | mock | 2 | llm | s2b-2-start0 | **NOT MET** | 33.9 | 81 | [summary](nav-team-mock-20261118-192316-s2b-2-start0.md) |
| 2026-11-18 19:23 | speed-test | live | 1 |  | s3-hi1 | -- |  |  | [summary](speed-test-airsim-20261118-192353-s3-hi1.md) |
| 2026-11-18 19:29 | speed-test | live | 1 |  | s3-hi2 | -- |  |  | [summary](speed-test-airsim-20261118-192950-s3-hi2.md) |
| 2026-11-18 20:05 | nav-team | mock | 4 | llm | s2b-4-start1 | **NOT MET** | 27.6 | 177 | [summary](nav-team-mock-20261118-200530-s2b-4-start1.md) |
| 2026-11-18 21:34 | nav-team | mock | 2 | llm | s2b-2-start1 | **NOT MET** | 30.9 | 93 | [summary](nav-team-mock-20261118-213401-s2b-2-start1.md) |
| 2026-11-18 22:09 | nav-team | mock | 4 | llm | s2b-4-start2 | **NOT MET** | 22.8 | 160 | [summary](nav-team-mock-20261118-220915-s2b-4-start2.md) |
| 2026-11-18 23:38 | nav-team | mock | 2 | llm | s2b-2-start2 | **NOT MET** | 34.2 | 78 | [summary](nav-team-mock-20261118-233832-s2b-2-start2.md) |
| 2026-11-19 00:18 | nav-team | mock | 4 | llm | s2b-4-start3 | **NOT MET** | 28.1 | 162 | [summary](nav-team-mock-20261119-001836-s2b-4-start3.md) |
| 2026-11-19 01:47 | nav-team | mock | 2 | llm | s2b-2-start3 | **NOT MET** | 24.0 | 110 | [summary](nav-team-mock-20261119-014744-s2b-2-start3.md) |
| 2026-11-19 11:21 | nav-team | live | 4 | rule | s3-cover-rule | **NOT MET** | 100.0 | 0 | [summary](nav-team-airsim-20261119-112103-s3-cover-rule.md) |
| 2026-11-19 13:22 | nav-team | mock | 2 | llm | s2b-fix-2-start0 | **NOT MET** | 30.4 | 85 | [summary](nav-team-mock-20261119-132250-s2b-fix-2-start0.md) |
| 2026-11-19 14:07 | nav-team | mock | 4 | llm | s2b-fix-4-start0 | **NOT MET** | 29.0 | 162 | [summary](nav-team-mock-20261119-140713-s2b-fix-4-start0.md) |
| 2026-11-19 15:33 | nav-team | mock | 4 | llm | s2b-fix-4-start1 | **NOT MET** | 27.9 | 172 | [summary](nav-team-mock-20261119-153339-s2b-fix-4-start1.md) |
| 2026-11-19 16:53 | nav-team | mock | 2 | llm | s2b-fix-2-start1 | **NOT MET** | 30.6 | 95 | [summary](nav-team-mock-20261119-165358-s2b-fix-2-start1.md) |
| 2026-11-19 17:11 | nav-team | mock | 4 | llm | s2b-fix-4-start2 | **NOT MET** | 28.4 | 161 | [summary](nav-team-mock-20261119-171114-s2b-fix-4-start2.md) |
| 2026-11-19 17:32 | nav-team | mock | 2 | llm | s2b-fix-2-start2 | **NOT MET** | 32.3 | 81 | [summary](nav-team-mock-20261119-173213-s2b-fix-2-start2.md) |
| 2026-11-19 18:17 | nav-team | mock | 4 | llm | s2b-fix-4-start3 | **NOT MET** | 29.8 | 162 | [summary](nav-team-mock-20261119-181708-s2b-fix-4-start3.md) |
| 2026-11-19 18:43 | nav-team | mock | 2 | llm | s2b-fix-2-start3 | **NOT MET** | 25.0 | 111 | [summary](nav-team-mock-20261119-184334-s2b-fix-2-start3.md) |
| 2026-11-19 20:43 | nav-team | mock | 4 | llm | s2b-end-4-start0 | MET | 28.4 | 173 | [summary](nav-team-mock-20261119-204340-s2b-end-4-start0.md) |
| 2026-11-19 20:44 | nav-team | mock | 2 | llm | s2b-end-2-start0 | MET | 27.8 | 88 | [summary](nav-team-mock-20261119-204458-s2b-end-2-start0.md) |
| 2026-11-19 21:37 | nav-team | mock | 4 | llm | s2b-end-4-start1 | MET | 31.6 | 151 | [summary](nav-team-mock-20261119-213712-s2b-end-4-start1.md) |
| 2026-11-19 21:37 | nav-team | mock | 4 | llm | s2b-end-4-start2 | MET | 25.8 | 180 | [summary](nav-team-mock-20261119-213712-s2b-end-4-start2.md) |
| 2026-11-19 22:11 | nav-team | mock | 2 | llm | s2b-end-2-start1 | MET | 29.6 | 98 | [summary](nav-team-mock-20261119-221114-s2b-end-2-start1.md) |
| 2026-11-19 22:11 | nav-team | mock | 4 | llm | s2b-end-4-start3 | MET | 25.6 | 172 | [summary](nav-team-mock-20261119-221114-s2b-end-4-start3.md) |
| 2026-11-19 23:11 | nav-team | mock | 2 | llm | s2b-end-2-start2 | MET | 28.6 | 103 | [summary](nav-team-mock-20261119-231113-s2b-end-2-start2.md) |
| 2026-11-19 23:11 | nav-team | mock | 2 | llm | s2b-end-2-start3 | MET | 30.2 | 82 | [summary](nav-team-mock-20261119-231113-s2b-end-2-start3.md) |
| 2026-11-20 00:17 | nav-team | mock | 2 | rule | s2b-prio-rule-2 | **NOT MET** | 24.9 | 142 | [summary](nav-team-mock-20261120-001723-s2b-prio-rule-2.md) |
| 2026-11-20 00:17 | nav-team | mock | 4 | rule | s2b-prio-rule-4 | **NOT MET** | 24.9 | 291 | [summary](nav-team-mock-20261120-001723-s2b-prio-rule-4.md) |
| 2026-11-20 00:28 | nav-team | mock | 2 | llm | s2b-prio-2-start0 | MET | 27.8 | 110 | [summary](nav-team-mock-20261120-002838-s2b-prio-2-start0.md) |
| 2026-11-20 00:28 | nav-team | mock | 2 | llm | s2b-prio-2-start1 | MET | 21.5 | 128 | [summary](nav-team-mock-20261120-002838-s2b-prio-2-start1.md) |
| 2026-11-20 00:28 | nav-team | mock | 4 | llm | s2b-prio-4-start0 | MET | 21.2 | 229 | [summary](nav-team-mock-20261120-002838-s2b-prio-4-start0.md) |
| 2026-11-20 00:28 | nav-team | mock | 4 | llm | s2b-prio-4-start1 | **NOT MET** | 24.8 | 208 | [summary](nav-team-mock-20261120-002838-s2b-prio-4-start1.md) |
| 2026-11-20 01:07 | nav-team | mock | 4 | llm | s2b-prio-4-start2 | MET | 21.3 | 220 | [summary](nav-team-mock-20261120-010705-s2b-prio-4-start2.md) |
| 2026-11-20 01:07 | nav-team | mock | 4 | llm | s2b-prio-4-start3 | MET | 24.0 | 212 | [summary](nav-team-mock-20261120-010705-s2b-prio-4-start3.md) |
| 2026-11-20 01:53 | nav-team | mock | 2 | llm | s2b-prio-2-start2 | MET | 24.2 | 131 | [summary](nav-team-mock-20261120-015356-s2b-prio-2-start2.md) |
| 2026-11-20 01:53 | nav-team | mock | 2 | llm | s2b-prio-2-start3 | MET | 24.7 | 122 | [summary](nav-team-mock-20261120-015356-s2b-prio-2-start3.md) |
| 2026-11-20 07:07 | nav-team | mock | 2 | rule | team4h-rule-2 | MET | 24.9 | 1260 | [summary](nav-team-mock-20261120-070704-team4h-rule-2.md) |
| 2026-11-20 07:07 | nav-team | mock | 4 | rule | team4h-rule-4 | MET | 24.5 | 2505 | [summary](nav-team-mock-20261120-070704-team4h-rule-4.md) |
| 2026-11-20 07:11 | nav-team | mock | 4 | llm | team4h-4-start0 | **NOT MET** | 19.8 | 1662 | [summary](nav-team-mock-20261120-071110-team4h-4-start0.md) |
| 2026-11-20 07:11 | nav-team | mock | 4 | llm | team4h-4-start1 | **NOT MET** | 19.1 | 1587 | [summary](nav-team-mock-20261120-071110-team4h-4-start1.md) |
| 2026-11-20 07:25 | nav-team | mock | 2 | llm | team4h-2-start0 | MET | 20.1 | 926 | [summary](nav-team-mock-20261120-072522-team4h-2-start0.md) |
| 2026-11-20 10:48 | nav-team | mock | 2 | llm | team4h-2-start1 | **NOT MET** | 19.9 | 961 | [summary](nav-team-mock-20261120-104853-team4h-2-start1.md) |
| 2026-11-20 23:01 | nav-team | mock | 2 | llm | team4h-v13-2-start0 | MET | 20.1 | 929 | [summary](nav-team-mock-20261120-230116-team4h-v13-2-start0.md) |
| 2026-11-20 23:01 | nav-team | mock | 2 | llm | team4h-v13-2-start1 | MET | 20.2 | 952 | [summary](nav-team-mock-20261120-230116-team4h-v13-2-start1.md) |
| 2026-11-21 04:21 | nav-team | mock | 4 | llm | team4h-v13-4-start0 | MET | 20.1 | 1821 | [summary](nav-team-mock-20261121-042113-team4h-v13-4-start0.md) |
| 2026-11-21 04:21 | nav-team | mock | 4 | llm | team4h-v13-4-start1 | **NOT MET** | 20.1 | 1627 | [summary](nav-team-mock-20261121-042113-team4h-v13-4-start1.md) |
| 2026-11-21 16:20 | nav-team | mock | 4 | llm | team4h-v14-4-start0 | MET | 20.0 | 1632 | [summary](nav-team-mock-20261121-162020-team4h-v14-4-start0.md) |
| 2026-11-21 16:20 | nav-team | mock | 4 | llm | team4h-v14-4-start1 | **NOT MET** | 19.8 | 1590 | [summary](nav-team-mock-20261121-162021-team4h-v14-4-start1.md) |
| 2026-11-22 06:35 | nav-team | mock | 4 | llm | team4h-v15-4-start0 | MET | 20.3 | 1655 | [summary](nav-team-mock-20261122-063516-team4h-v15-4-start0.md) |
| 2026-11-22 06:35 | nav-team | mock | 4 | llm | team4h-v15-4-start1 | MET | 20.2 | 1626 | [summary](nav-team-mock-20261122-063516-team4h-v15-4-start1.md) |
| 2026-11-22 14:41 | nav-team | mock | 2 | llm | team4h-v15-2-start0 | MET | 20.4 | 915 | [summary](nav-team-mock-20261122-144149-team4h-v15-2-start0.md) |
| 2026-11-22 14:41 | nav-team | mock | 2 | llm | team4h-v15-2-start1 | MET | 20.5 | 951 | [summary](nav-team-mock-20261122-144149-team4h-v15-2-start1.md) |
| 2026-11-22 16:42 | nav-team | mock | 4 | llm | team4h-v15-4-start2 | MET | 20.3 | 1772 | [summary](nav-team-mock-20261122-164230-team4h-v15-4-start2.md) |
| 2026-11-22 16:42 | nav-team | mock | 4 | llm | team4h-v15-4-start3 | **NOT MET** | 19.9 | 1793 | [summary](nav-team-mock-20261122-164230-team4h-v15-4-start3.md) |
| 2026-11-22 21:08 | nav-team | mock | 4 | llm | t0 | MET | 24.9 | 319 | [summary](nav-team-mock-20261122-210854-t0.md) |
| 2026-11-22 21:08 | nav-team | mock | 4 | llm | t10 | MET | 25.1 | 163 | [summary](nav-team-mock-20261122-210854-t10.md) |
| 2026-11-22 21:08 | nav-team | mock | 4 | llm | t10a20 | MET | 24.9 | 176 | [summary](nav-team-mock-20261122-210854-t10a20.md) |
| 2026-11-22 21:17 | nav-team | mock | 4 | llm | t10a20-narrow | MET | 25.0 | 182 | [summary](nav-team-mock-20261122-211708-t10a20-narrow.md) |
| 2026-11-22 21:23 | nav-team | mock | 4 | llm | t10a20-start | MET | 24.3 | 182 | [summary](nav-team-mock-20261122-212347-t10a20-start.md) |
| 2026-11-23 01:27 | nav-team | mock | 4 | llm | team4h-t10a20-4-start0 | **NOT MET** | 19.6 | 853 | [summary](nav-team-mock-20261123-012741-team4h-t10a20-4-start0.md) |
| 2026-11-23 01:27 | nav-team | mock | 4 | llm | team4h-t10a20-4-start0-split | **NOT MET** | 18.2 | 854 | [summary](nav-team-mock-20261123-012741-team4h-t10a20-4-start0-split.md) |
| 2026-11-23 01:27 | nav-team | mock | 4 | llm | team4h-t10a20-4-start1 | **NOT MET** | 19.6 | 863 | [summary](nav-team-mock-20261123-012741-team4h-t10a20-4-start1.md) |
| 2026-11-23 07:19 | nav-team | mock | 4 | llm | team4h-t10a20-4-start0-split-land | **NOT MET** | 19.9 | 930 | [summary](nav-team-mock-20261123-071904-team4h-t10a20-4-start0-split-land.md) |
| 2026-11-23 12:27 | nav-team | mock | 3 | rule | rule | MET | 25.0 | 217 | [summary](nav-team-mock-20261123-122757-rule.md) |
| 2026-11-23 12:31 | nav-team | mock | 3 | llm | echo | MET | 25.0 | 217 | [summary](nav-team-mock-20261123-123114-echo.md) |
| 2026-11-23 12:31 | nav-team | mock | 3 | llm | echo-t10 | MET | 24.7 | 133 | [summary](nav-team-mock-20261123-123114-echo-t10.md) |
| 2026-11-23 12:50 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start0-per-drone | MET | 20.4 | 716 | [summary](nav-team-mock-20261123-125021-team4h-v16-t10-4-start0-per-drone.md) |
| 2026-11-23 15:15 | nav-team | mock | 3 | llm | mixed30-t10-2d1c-start0 | MET | 28.0 | 126 | [summary](nav-team-mock-20261123-151533-mixed30-t10-2d1c-start0.md) |
| 2026-11-23 16:11 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start1-per-drone | MET | 20.6 | 783 | [summary](nav-team-mock-20261123-161158-team4h-v16-t10-4-start1-per-drone.md) |
| 2026-11-23 18:39 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start2-per-drone | MET | 20.7 | 703 | [summary](nav-team-mock-20261123-183951-team4h-v16-t10-4-start2-per-drone.md) |
| 2026-11-23 21:09 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start3-per-drone | MET | 20.8 | 795 | [summary](nav-team-mock-20261123-210947-team4h-v16-t10-4-start3-per-drone.md) |
| 2026-11-25 17:55 | nav-team | mock | 4 | llm | off | MET | 24.9 | 319 | [summary](nav-team-mock-20261125-175520-off.md) |
| 2026-11-25 17:55 | nav-team | mock | 4 | llm | on | MET | 24.9 | 319 | [summary](nav-team-mock-20261125-175520-on.md) |
| 2026-11-25 18:21 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start0-per-drone-blocked | MET | 20.5 | 792 | [summary](nav-team-mock-20261125-182151-team4h-v16-t10-4-start0-per-drone-blocked.md) |
| 2026-11-25 19:27 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start0-per-drone-static-first | MET | 20.6 | 605 | [summary](nav-team-mock-20261125-192745-team4h-v16-t10-4-start0-per-drone-static-first.md) |
| 2026-11-26 04:21 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start0-per-drone-blocked-at-answer | MET | 20.5 | 805 | [summary](nav-team-mock-20261126-042141-team4h-v16-t10-4-start0-per-drone-blocked-at-answer.md) |
| 2026-11-26 05:20 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start0-per-drone-blocked-wait | **NOT MET** | 20.0 | 784 | [summary](nav-team-mock-20261126-052018-team4h-v16-t10-4-start0-per-drone-blocked-wait.md) |
| 2026-11-26 08:00 | nav-team | mock | 4 | llm | team4h-v16-t10-4-start0-per-drone-blocked-at-answer-plans | MET | 20.5 | 773 | [summary](nav-team-mock-20261126-080058-team4h-v16-t10-4-start0-per-drone-blocked-at-answer-plans.md) |
| 2026-11-26 13:50 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start0-per-drone-answer-agree-layers | MET | 20.9 | 905 | [summary](nav-team-mock-20261126-135017-team4h-v18-t10-4-start0-per-drone-answer-agree-layers.md) |
| 2026-11-26 14:32 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start0-per-drone-answer-layers | MET | 21.1 | 886 | [summary](nav-team-mock-20261126-143211-team4h-v18-t10-4-start0-per-drone-answer-layers.md) |
| 2026-11-26 17:22 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start1-per-drone-answer-layers | MET | 20.9 | 902 | [summary](nav-team-mock-20261126-172217-team4h-v18-t10-4-start1-per-drone-answer-layers.md) |
| 2026-11-26 17:25 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start2-per-drone-answer-layers | MET | 20.8 | 842 | [summary](nav-team-mock-20261126-172502-team4h-v18-t10-4-start2-per-drone-answer-layers.md) |
| 2026-11-26 20:09 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start3-per-drone-answer-layers | MET | 21.2 | 908 | [summary](nav-team-mock-20261126-200927-team4h-v18-t10-4-start3-per-drone-answer-layers.md) |
| 2026-11-26 20:11 | nav-team | mock | 3 | llm | mixed30-v18-t10-2d1c-start0-answer-layers | MET | 25.2 | 138 | [summary](nav-team-mock-20261126-201156-mixed30-v18-t10-2d1c-start0-answer-layers.md) |
| 2026-11-26 21:14 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start1-per-drone-answer-layers-clearfirst | MET | 20.3 | 932 | [summary](nav-team-mock-20261126-211439-team4h-v18-t10-4-start1-per-drone-answer-layers-clearfirst.md) |
| 2026-11-26 23:04 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start2-per-drone-answer-layers-clearfirst | MET | 20.6 | 893 | [summary](nav-team-mock-20261126-230408-team4h-v18-t10-4-start2-per-drone-answer-layers-clearfirst.md) |
| 2026-11-27 00:48 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start1-per-drone-answer-layers-clearfirst-bid | MET | 20.5 | 1003 | [summary](nav-team-mock-20261127-004834-team4h-v18-t10-4-start1-per-drone-answer-layers-clearfirst-bid.md) |
| 2026-11-27 02:18 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start3-per-drone-answer-layers-clearfirst | **NOT MET** | 18.8 | 962 | [summary](nav-team-mock-20261127-021859-team4h-v18-t10-4-start3-per-drone-answer-layers-clearfirst.md) |
| 2026-11-27 04:13 | nav-team | mock | 4 | llm | team4h-v18-t10-4-start2-per-drone-answer-layers-clearfirst-bid | **NOT MET** | 19.1 | 1011 | [summary](nav-team-mock-20261127-041318-team4h-v18-t10-4-start2-per-drone-answer-layers-clearfirst-bid.md) |
| 2026-11-27 09:58 | nav-team | mock | 4 | llm | team4h-v19-t10-4-start2-per-drone-answer-layers-clearfirst-bid | **NOT MET** | 18.8 | 937 | [summary](nav-team-mock-20261127-095818-team4h-v19-t10-4-start2-per-drone-answer-layers-clearfirst-bid.md) |
| 2026-11-27 10:02 | nav-team | mock | 4 | llm | team4h-v19-t10-4-start3-per-drone-answer-layers-clearfirst-bid | MET | 20.2 | 1037 | [summary](nav-team-mock-20261127-100225-team4h-v19-t10-4-start3-per-drone-answer-layers-clearfirst-bid.md) |
| 2026-11-27 14:09 | nav-team | mock | 4 | llm | team4h-v20-t10-4-start2-per-drone-answer-layers-clearfirst-bid | MET | 21.1 | 988 | [summary](nav-team-mock-20261127-140917-team4h-v20-t10-4-start2-per-drone-answer-layers-clearfirst-bid.md) |
| 2026-11-27 19:20 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-ctx16k | MET | 20.3 | 972 | [summary](nav-team-mock-20261127-192023-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-ctx16k.md) |
| 2026-11-27 19:22 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-rebid-ctx16k | MET | 20.6 | 897 | [summary](nav-team-mock-20261127-192247-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-rebid-ctx16k.md) |
| 2026-11-27 22:50 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-anytime-ctx16k | MET | 21.1 | 989 | [summary](nav-team-mock-20261127-225001-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-anytime-ctx16k.md) |
| 2026-11-28 02:50 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-arrival-speeds-ctx16k | MET | 21.1 | 1135 | [summary](nav-team-mock-20261128-025050-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-arrival-speeds-ctx16k.md) |
| 2026-11-28 11:42 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-ctx16k | **NOT MET (a model server failed)** | 21.1 | 755 | [summary](nav-team-mock-20261128-114245-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-ctx16k.md) |
| 2026-11-28 12:58 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-refusal-ctx16k | MET | 21.0 | 1361 | [summary](nav-team-mock-20261128-125806-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-refusal-ctx16k.md) |
| 2026-11-28 17:46 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-ctx16k | MET | 21.1 | 878 | [summary](nav-team-mock-20261128-174607-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-ctx16k.md) |
| 2026-11-28 20:41 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-refusal-book-ctx16k | **NOT MET (a model server failed)** | 21.1 | 1206 | [summary](nav-team-mock-20261128-204146-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-refusal-book-ctx16k.md) |
| 2026-11-28 22:33 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-arrival-speeds-book-cut6000-ctx16k | cut 6000 s | 21.3 | 535 | [summary](nav-team-mock-20261128-223324-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-arrival-speeds-book-cut6000-ctx16k.md) |
| 2026-11-29 00:43 | nav-team | mock | 4 | llm | team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-refusal-book-cut6000-ctx16k | cut 6000 s | 20.7 | 775 | [summary](nav-team-mock-20261129-004318-team4h-v21-t10-4-start2-per-drone-answer-layers-clearfirst-bid-table-speeds-refusal-book-cut6000-ctx16k.md) |
| 2026-12-05 00:19 | nav-team | mock | 4 | rule | search-rule-s0 | MET | 96.0 | 11 | [summary](nav-team-mock-20261205-001941-search-rule-s0.md) |
| 2026-12-05 00:20 | nav-team | mock | 4 | rule | search-rule-s1 | MET | 96.1 | 8 | [summary](nav-team-mock-20261205-002005-search-rule-s1.md) |
| 2026-12-05 00:20 | nav-team | mock | 4 | rule | search-rule-s2 | MET | 92.9 | 34 | [summary](nav-team-mock-20261205-002027-search-rule-s2.md) |
| 2026-12-05 00:20 | nav-team | mock | 4 | rule | search-rule-s3 | MET | 92.4 | 40 | [summary](nav-team-mock-20261205-002054-search-rule-s3.md) |
| 2026-12-05 00:21 | nav-team | mock | 4 | rule | search-rule-s4 | MET | 94.6 | 22 | [summary](nav-team-mock-20261205-002122-search-rule-s4.md) |
| 2026-12-05 00:21 | nav-team | mock | 4 | rule | search-rule-s5 | MET | 96.0 | 11 | [summary](nav-team-mock-20261205-002148-search-rule-s5.md) |
| 2026-12-05 00:22 | nav-team | mock | 4 | rule | search-rule-s6 | MET | 95.6 | 14 | [summary](nav-team-mock-20261205-002212-search-rule-s6.md) |
| 2026-12-05 00:22 | nav-team | mock | 4 | rule | search-rule-s7 | MET | 95.6 | 15 | [summary](nav-team-mock-20261205-002236-search-rule-s7.md) |
| 2026-12-05 00:23 | nav-team | mock | 4 | rule | search-rule-s8 | MET | 95.6 | 16 | [summary](nav-team-mock-20261205-002300-search-rule-s8.md) |
| 2026-12-05 00:23 | nav-team | mock | 4 | rule | search-rule-s9 | MET | 94.3 | 24 | [summary](nav-team-mock-20261205-002325-search-rule-s9.md) |
| 2026-12-05 00:44 | nav-team | mock | 4 | llm | search-talk-s0 | MET | 88.9 | 44 | [summary](nav-team-mock-20261205-004450-search-talk-s0.md) |
| 2026-12-05 00:44 | nav-team | mock | 4 | llm | search-talk-s1 | MET | 78.6 | 68 | [summary](nav-team-mock-20261205-004445-search-talk-s1.md) |
| 2026-12-05 01:08 | nav-team | mock | 4 | llm | search-talk-s2 | MET | 76.6 | 97 | [summary](nav-team-mock-20261205-010822-search-talk-s2.md) |
| 2026-12-05 01:21 | nav-team | mock | 4 | llm | search-talk-s3 | MET | 83.0 | 60 | [summary](nav-team-mock-20261205-012133-search-talk-s3.md) |
| 2026-12-05 01:42 | nav-team | mock | 4 | llm | search-talk-s4 | MET | 68.6 | 115 | [summary](nav-team-mock-20261205-014227-search-talk-s4.md) |
| 2026-12-05 01:49 | nav-team | mock | 4 | llm | search-talk-s5 | MET | 79.3 | 80 | [summary](nav-team-mock-20261205-014927-search-talk-s5.md) |
| 2026-12-05 02:21 | nav-team | mock | 4 | llm | search-talk-s6 | MET | 85.4 | 55 | [summary](nav-team-mock-20261205-022128-search-talk-s6.md) |
| 2026-12-05 02:33 | nav-team | mock | 4 | llm | search-talk-s7 | MET | 80.9 | 78 | [summary](nav-team-mock-20261205-023350-search-talk-s7.md) |
| 2026-12-05 02:48 | nav-team | mock | 4 | llm | search-talk-s8 | MET | 88.6 | 36 | [summary](nav-team-mock-20261205-024831-search-talk-s8.md) |
| 2026-12-05 03:03 | nav-team | mock | 4 | llm | search-talk-s9 | MET | 89.8 | 30 | [summary](nav-team-mock-20261205-030314-search-talk-s9.md) |
| 2026-12-05 03:09 | nav-team | mock | 4 | llm | search-none-s0 | MET | 87.0 | 48 | [summary](nav-team-mock-20261205-030954-search-none-s0.md) |
| 2026-12-05 03:24 | nav-team | mock | 4 | llm | search-none-s1 | MET | 87.3 | 50 | [summary](nav-team-mock-20261205-032445-search-none-s1.md) |
| 2026-12-05 03:32 | nav-team | mock | 4 | llm | search-none-s2 | MET | 80.4 | 86 | [summary](nav-team-mock-20261205-033206-search-none-s2.md) |
| 2026-12-05 03:47 | nav-team | mock | 4 | llm | search-none-s3 | MET | 77.7 | 98 | [summary](nav-team-mock-20261205-034743-search-none-s3.md) |
| 2026-12-05 04:01 | nav-team | mock | 4 | llm | search-none-s4 | MET | 72.6 | 130 | [summary](nav-team-mock-20261205-040127-search-none-s4.md) |
| 2026-12-05 04:19 | nav-team | mock | 4 | llm | search-none-s5 | MET | 85.1 | 56 | [summary](nav-team-mock-20261205-041913-search-none-s5.md) |
| 2026-12-05 04:36 | nav-team | mock | 4 | llm | search-none-s6 | MET | 87.2 | 54 | [summary](nav-team-mock-20261205-043647-search-none-s6.md) |
| 2026-12-05 04:44 | nav-team | mock | 4 | llm | search-none-s7 | MET | 71.3 | 131 | [summary](nav-team-mock-20261205-044447-search-none-s7.md) |
| 2026-12-05 05:01 | nav-team | mock | 4 | llm | search-none-s8 | MET | 82.2 | 65 | [summary](nav-team-mock-20261205-050104-search-none-s8.md) |
| 2026-12-05 05:20 | nav-team | mock | 4 | llm | search-none-s9 | MET | 89.1 | 36 | [summary](nav-team-mock-20261205-052040-search-none-s9.md) |
| 2026-12-05 05:27 | nav-team | mock | 4 | llm | search-board-s0 | MET | 93.1 | 15 | [summary](nav-team-mock-20261205-052741-search-board-s0.md) |
| 2026-12-05 05:41 | nav-team | mock | 4 | llm | search-board-s1 | MET | 93.2 | 13 | [summary](nav-team-mock-20261205-054103-search-board-s1.md) |
| 2026-12-05 05:41 | nav-team | mock | 4 | llm | search-board-s2 | MET | 86.0 | 42 | [summary](nav-team-mock-20261205-054101-search-board-s2.md) |
| 2026-12-05 05:56 | nav-team | mock | 4 | llm | search-board-s3 | MET | 91.4 | 24 | [summary](nav-team-mock-20261205-055638-search-board-s3.md) |
| 2026-12-05 06:04 | nav-team | mock | 4 | llm | search-board-s4 | MET | 88.1 | 39 | [summary](nav-team-mock-20261205-060420-search-board-s4.md) |
| 2026-12-05 06:15 | nav-team | mock | 4 | llm | search-board-s5 | MET | 92.2 | 23 | [summary](nav-team-mock-20261205-061501-search-board-s5.md) |
| 2026-12-05 06:25 | nav-team | mock | 4 | llm | search-board-s6 | MET | 92.4 | 15 | [summary](nav-team-mock-20261205-062545-search-board-s6.md) |
| 2026-12-05 06:32 | nav-team | mock | 4 | llm | search-board-s7 | MET | 84.8 | 41 | [summary](nav-team-mock-20261205-063252-search-board-s7.md) |
| 2026-12-05 06:42 | nav-team | mock | 4 | llm | search-board-s8 | MET | 88.4 | 32 | [summary](nav-team-mock-20261205-064214-search-board-s8.md) |
| 2026-12-05 07:00 | nav-team | mock | 4 | llm | search-board-s9 | MET | 90.0 | 25 | [summary](nav-team-mock-20261205-070032-search-board-s9.md) |
| 2026-12-05 21:15 | nav-team | mock | 4 | llm | search-talk_points-s0 | MET | 88.3 | 34 | [summary](nav-team-mock-20261205-211551-search-talk_points-s0.md) |
| 2026-12-05 21:18 | nav-team | mock | 4 | llm | search-talk_points-s1 | MET | 92.0 | 28 | [summary](nav-team-mock-20261205-211811-search-talk_points-s1.md) |
| 2026-12-05 21:35 | nav-team | mock | 4 | llm | search-talk_points-s2 | MET | 80.9 | 77 | [summary](nav-team-mock-20261205-213515-search-talk_points-s2.md) |
| 2026-12-05 21:37 | nav-team | mock | 4 | llm | search-talk_points-s3 | MET | 87.2 | 36 | [summary](nav-team-mock-20261205-213711-search-talk_points-s3.md) |
| 2026-12-05 22:00 | nav-team | mock | 4 | llm | search-talk_points-s4 | MET | 82.0 | 60 | [summary](nav-team-mock-20261205-220000-search-talk_points-s4.md) |
| 2026-12-05 22:08 | nav-team | mock | 4 | llm | search-talk_points-s5 | MET | 93.3 | 14 | [summary](nav-team-mock-20261205-220845-search-talk_points-s5.md) |
| 2026-12-05 22:25 | nav-team | mock | 4 | llm | search-talk_points-s6 | MET | 91.7 | 27 | [summary](nav-team-mock-20261205-222504-search-talk_points-s6.md) |
| 2026-12-05 22:28 | nav-team | mock | 4 | llm | search-talk_points-s7 | MET | 81.3 | 76 | [summary](nav-team-mock-20261205-222817-search-talk_points-s7.md) |
| 2026-12-05 22:44 | nav-team | mock | 4 | llm | search-talk_points-s8 | MET | 91.6 | 26 | [summary](nav-team-mock-20261205-224417-search-talk_points-s8.md) |
| 2026-12-05 22:58 | nav-team | mock | 4 | llm | search-talk_points-s9 | MET | 92.5 | 15 | [summary](nav-team-mock-20261205-225822-search-talk_points-s9.md) |
| 2026-12-06 02:14 | nav-team | mock | 4 | llm | search-talk_plan-s0 | MET | 79.5 | 74 | [summary](nav-team-mock-20261206-021426-search-talk_plan-s0.md) |
| 2026-12-06 02:54 | nav-team | mock | 4 | llm | search-talk_plan-s1 | MET | 74.8 | 81 | [summary](nav-team-mock-20261206-025431-search-talk_plan-s1.md) |
| 2026-12-06 03:31 | nav-team | mock | 4 | llm | search-talk_plan-s2 | MET | 75.7 | 86 | [summary](nav-team-mock-20261206-033103-search-talk_plan-s2.md) |
| 2026-12-06 03:44 | nav-team | mock | 4 | llm | search-talk_plan-s3 | MET | 74.1 | 93 | [summary](nav-team-mock-20261206-034452-search-talk_plan-s3.md) |
| 2026-12-06 04:10 | nav-team | mock | 4 | llm | search-talk_plan-s4 | MET | 73.8 | 109 | [summary](nav-team-mock-20261206-041011-search-talk_plan-s4.md) |
| 2026-12-06 04:44 | nav-team | mock | 4 | llm | search-talk_plan-s5 | MET | 89.5 | 23 | [summary](nav-team-mock-20261206-044450-search-talk_plan-s5.md) |
| 2026-12-06 05:00 | nav-team | mock | 4 | llm | search-talk_plan-s6 | MET | 92.7 | 8 | [summary](nav-team-mock-20261206-050047-search-talk_plan-s6.md) |
| 2026-12-06 05:14 | nav-team | mock | 4 | llm | search-talk_plan-s7 | MET | 75.2 | 100 | [summary](nav-team-mock-20261206-051413-search-talk_plan-s7.md) |
| 2026-12-06 05:48 | nav-team | mock | 4 | llm | search-talk_plan-s8 | MET | 92.6 | 11 | [summary](nav-team-mock-20261206-054843-search-talk_plan-s8.md) |
| 2026-12-06 06:02 | nav-team | mock | 4 | llm | search-talk_plan-s9 | MET | 92.6 | 11 | [summary](nav-team-mock-20261206-060230-search-talk_plan-s9.md) |
| 2026-12-09 22:13 | nav-team | live | 4 | rule | rehearse-rule-search-s0 | MET | 94.3 | 17 | [summary](nav-team-airsim-20261209-221345-rehearse-rule-search-s0.md) |

167 MET, 55 NOT MET, 6 without a mission verdict (speed tests, and runs stopped early on purpose).
