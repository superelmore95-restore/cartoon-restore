# cartoon-restore

Public working repo for restoring public-domain cartoons to 1080p with the user's
own colour grade. Nothing here is published anywhere else.

The user's condition, in his words: make it public and work on it; after we finish
the work, delete it. Deleting this repository deletes the workflow, the scripts, the
manifests and every artifact and release asset attached to it. That is the intended
cleanup, in one action.

- `.github/workflows/grade.yml` runs only on `workflow_dispatch`. Nothing fires on push.
- `tools/grade.env` holds the eight sliders as named knobs. They are the user's
  numbers, applied verbatim.
- No secrets are stored in this repository and none are needed.
- `SPEC.md` is the spec of record: his rules in his own words, the delivery step, and the two
  machine-read blocks (`spec-params` for the render, `delivery-params` for the ladder). The
  workflow applies the render block as it is and the delivery block after QA.
