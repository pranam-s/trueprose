# tests/: evaluation evidence

Everything here is the artifact record of the December 2026 evaluation
described in `docs/eval.md`. Reproduce or challenge any of it.

Some files here deliberately trip the meter, and that is the point: the
corpus drafts are AI-slop by design, `c0/` and `c1/` are other methods'
outputs kept as the comparison baseline, and the judge and audit reports
quote the tells they discuss. They are evidence, not deliverables; do
not "fix" them.

- `corpus/`: the six AI-drafted test texts plus `claims.md`, the
  per-draft claim inventory the fidelity audits grade against.
- `rewrites/`: condition outputs. `c0/` no-skill baseline, `c1/` a
  popular humanizer skill, `c2/` an earlier trueprose build, `c3/` an earlier candidate and `c4/` the final build (c4 is the release version; its audit cleared
  the zero-failure bar).
- `eval/`: blind judges' rankings (waves 2, 5, 6, 7: J1-J3 and W5-W7
  files), the independent fidelity audits of the c3 and c4 rewrite rounds
  (Wave-2 and competitor fidelity counts are maintainer-reported), and the
  voice-transfer judgment.
- `selfeval/`: the third-party benchmark replication: their test inputs,
  our three runs (run 3 is the release skill; `output/` == current), and
  the mirrored scorer (MIT upstream, see NOTICE; judge verdict files withheld).
- `samples/`: provenance list and measured statistics for the 14
  verifiably human texts used to calibrate the meter (texts themselves
  stay out of the repo; they are third-party and personal work).
- `bench/`: meter results over external research corpora (M4, Beemo) as
  one path-free JSON.
- `fact-audit/`: pinned external checker (`zwang-devv/humanizer-fact-audit`
  at commit `b92fc42`), runner, notes, sealed drafts and arm rewrites, and
  results: historical c4 corpus 23/23 units kept; sealed 8-draft set 96/96
  for the trueprose arm, 95/96 for the plain-prompt arm.

The fidelity audit verdict on the release version: 6/6 clean, zero
failures (`eval/fidelity-audit-c4.md`).
