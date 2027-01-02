# Geo3D 4K private review

Run from `studio/` with Python 3.11+ and an authenticated GitHub CLI.
The existing ZIP workflow stays available. This path takes an H.264 3840×2160 MP4
with AAC audio (up to 3 GiB), a UTF-8 title and description, and a JPEG.
Keep all media, sidecars and transfer records outside the checkout.

## Local preflight and transfer

Place `title.txt`, `description.txt` and `preview.jpeg` in a private folder.
Set REVIEW to that directory, VIDEO to the MP4, and MASTER to the full lowercase
SHA-256 of the reviewed master. The source can also be streamed on stdin.
Use a distinct, reviewed title for a new cut. An existing title with a different
video marker will stop the upload.

```sh
PIN=$(python3 -m studio.geo3d_4k check --folder "$REVIEW" --master "$MASTER" < "$VIDEO") || exit 1
```

Only after checking the destination and obtaining permission to transfer the media,
create one draft in this repository. **Never publish the draft**. GitHub users with
push access can read it. The assets are not encrypted by this tool. Publishing
the draft on a public repository would expose the files.

```sh
DRAFT=$(python3 -m studio.geo3d_4k create-draft --folder "$REVIEW") || exit 1
printf 'Keep this draft number for recovery: %s\n' "$DRAFT"
RESULT=$(python3 -m studio.geo3d_4k send --folder "$REVIEW" --master "$MASTER" --draft "$DRAFT" < "$VIDEO") || exit 1
test "$PIN" = "$RESULT" || exit 1
```

Retain the draft number and original PIN privately. For an interrupted transfer
repeat only `send` with the same draft. Matching uploaded parts are reused.
A mismatch, incomplete GitHub asset or missing digest requires manual inspection.
The PIN covers the entire MP4 and all three sidecars.

## Manual Actions runs

Choose **Geo3D 4K private review** on main. Supply the draft number, original PIN
and expected duration in whole seconds. The workflow checks duration within half
a second. GitHub requires push access for reading drafts, so the job requests
contents write permission. Its draft fetch uses only GET requests. Checkout does
not persist authentication. No signed URLs or media are posted to Actions artifacts.

1. Run `inspect`. Confirm the reviewed package, destination and absence of any
   existing upload. Resolve conflicting or incomplete history in Studio.
2. With private upload authorized, manually dispatch `stage` once with identical
   inputs. It sets the thumbnail after verifying the uploaded video is private.
3. Use `inspect` again to check processing. For a thumbnail failure use only
   `thumbnail`. Keep the draft unpublished while these checks are needed.
   After acceptance, arrange authorized removal of the temporary draft.

Transient failures are handled within one resumable YouTube session. A terminated
job cannot resume that session. In case of uncertainty check Studio and inspect
before considering another upload. There is no public mode, re-run or scheduled
trigger. The private review does not start public analytics or upload subtitles.
