# Build and host

Run locally with `npm start` after building. No hosting account or cloud CLI is
required. See the [README](../README.md) for setup.

To publish your own copy, build the static site:

```sh
npm ci
npm run build
```

Upload the contents of `dist/` to a static host of your choice. Keep its directory
structure and serve `index.html` at the site root. The local research preview
under `.local/` contains working media and review material for loopback use.

Optional research assets are included when available locally and within the
build's size limit; missing files resolve to recorded source URLs. Source archives
remain external. See [data and downloads](data-provenance.md) for offline use and
source-specific terms. The generated `_headers` and `_redirects` files are
optional hints for compatible hosts; browser asset resolution does not depend on
them.

Check the gallery, paper details, a video and file downloads on the chosen host.
Personal deployment configuration and credentials belong outside tracked project
files. The maintainer's online demo is linked from the README and is optional.

## Project page and manuscript

The project page at `/project/` links back to the Atlas. The manuscript has a
stable public URL at `/project/gflownet-circuits-paper.pdf` and stays unlisted
in the interface. Anyone with the link can read it. Fresh clones build the
page without a manuscript.

For a manuscript update, review the clean PDF and record its SHA-256. Select
that exact file once, replacing the local copy only after approval.

```sh
python3 scripts/paper.py /path/to/approved.pdf --sha256 "$REVIEWED_SHA256"
```

For an Atlas update, keep the selected copy. Build and verify it locally.

```sh
npm run build -- --require-paper
npm start -- --port 8781
```

The build verifies the snapshot in Git-ignored `.local/release/` before
clearing the old output. Editing or rebuilding the source paper leaves this
copy unchanged. Check the Atlas, project page and PDF URL on the preview
server. For a paper-only change, compare the build against the last release
and confirm that only the PDF changed. These commands do not publish anything.
