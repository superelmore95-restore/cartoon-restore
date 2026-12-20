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

## Where the files live

Two Backblaze B2 accounts. Sources and masters are never in the same bucket.

- Sources: bucket `hotmagicplus-cartoons` on the first account. 19 files, one per
  episode, keyed by episode folder, for example
  `01-Greek-Mirthology/01-Pnq_8TiiYUw.mp4`. This bucket is read-only for every key
  we use: list and download, never write.
- Masters: bucket `hotmagicplus-masters` on the second account (account id
  4870134ca0da). One prefix per episode, named exactly like the source folder:

  ```
  masters/<episode>/<episode>-1080p-hisgrade.mp4
  masters/<episode>/SHA256SUMS.txt
  ```

  for example `masters/01-Greek-Mirthology/01-Greek-Mirthology-1080p-hisgrade.mp4`.

Finding an episode's master is mechanical, with no index to keep in sync: take the
episode's source folder name, read
`masters/<that name>/<that name>-1080p-hisgrade.mp4`, and check it against the
`SHA256SUMS.txt` beside it. A missing master means it has not been uploaded yet, not
that it lives somewhere else.

Space: 2.6 GB of sources plus 19 masters at 486 MB to about 730 MB each, so 9 to
14 GB of masters. Two free accounts give 20 GB. The second account also doubles the
daily download allowance to 2 GB, which is what makes pulling the episodes practical.

Keys, and what each one may do:

- First account, `cartoon-restore-readonly`: listFiles and readFiles on
  `hotmagicplus-cartoons`. Reads sources.
- Second account, `cartoon-restore-masters-write`: listFiles, readFiles and writeFiles
  on `hotmagicplus-masters`. Writes masters. It is scoped to that one bucket and
  cannot see the other account at all.

No key values are in this repository. They live in the vault.
