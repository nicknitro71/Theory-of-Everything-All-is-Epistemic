# Research Archive Intake

This directory tracks original ZIP packages located in the ChatGPT Library. The inventory is a source register, not a claim that the binary archives have been transferred to this repository.

## Scope

- 128 non-WIS ZIP packages are listed in `ZIP_ARCHIVE_INVENTORY.csv`.
- 5 WIS-related ZIP packages were deliberately excluded from this public repository. WIS remains private.
- Original filenames and byte sizes are preserved as reported by the Library inventory.

## Transfer status

The current GitHub connection can create repository text files and Git blobs, but does not expose a direct binary-file upload or release-asset upload action. Therefore, the ZIP binaries themselves have **not** been uploaded by this commit. Do not treat an inventory entry as a transferred archive.

## Required intake procedure

1. Obtain each original ZIP byte-for-byte from the source Library.
2. Compute SHA-256 and record it alongside the original filename and size.
3. Inspect archive contents for credentials, tokens, private data, and unintended WIS material before public publication.
4. Preserve every original archive unchanged; place corrected/superseded builds alongside earlier versions and mark their relationships in a separate provenance index.
5. Transfer in batches using a binary-capable Git client or approved release/artifact storage. Verify every uploaded object's SHA-256 against the source.

## Important

This public repository must not receive WIS packages. The inventory intentionally omits their names and metadata. Exploratory, corrected, duplicate-looking, and superseded packages are retained in the register until their provenance is checked; none are discarded based on filename alone.
