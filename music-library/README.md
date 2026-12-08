# Piano Music Library

A catalog of 13 verified GitHub sources for symbolic music, sheet music, performance data and playback engines. This directory is independent of the video editor projects.

## Start on Windows
Install Python 3 and Git. From this directory:

```powershell
python download_sources.py --list
python download_sources.py
```

The default downloads OpenScore Lieder (CC0 scores, credit requested). To select a source after reviewing its rights:

```powershell
python download_sources.py --source mutopia --acknowledge-rights
```

To fetch the eligible repository checkouts after reviewing their terms:

```powershell
python download_sources.py --all --acknowledge-rights
```

PianoSheets is reference-only and is not cloned by this tool. Downloaded repositories remain local under upstream/ (gitignored). Each checked-out commit is recorded in upstream/revisions.json. Existing checkouts are not automatically overwritten or updated. No upstream code is executed by the downloader.

## Catalog

See [sources.json](sources.json) for links, formats, rights notes, and acquisition status. The catalog is not a blanket license. Review the composition, edition, arrangement, performance and sound library rights separately. Preserve notices and credits. ASAP is noncommercial; do not include in commercial output or training without permission. PDMX reports discrepancies in its copyright metadata; review individual scores. GiantMIDI-Piano requires its own disclaimer for the full archive, and PDMX hosts its full dataset externally. Cloning those repositories alone does not retrieve the entire dataset.

The source repositories overlap, so their counts cannot be added to obtain the number of distinct pieces. Some sources contain playback software rather than a complete score corpus.

## Intended music engine

Import MIDI, MusicXML and LilyPond into a common representation of note on/off times, pitch, velocity, tempo, meter, controller events and provenance. Use a licensed soundfont or piano sample library to render audio. Never infer that a public-domain composition automatically makes a recent arrangement or recording public domain.

Source URLs checked 2026-12-07. Individual score rights have not been audited. The downloader has not yet been tested against all upstream repositories.
