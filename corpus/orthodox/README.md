# Orthodox Witness Indexes

Generated navigation for `sources/orthodox/`.

Regenerate with:

```bash
python3 tools/build_orthodox_source_index.py
```

Files:

- `manifest_index.jsonl` - one record per prepared patristic, received-text, or Classics-witness manifest.
- `summary.json` - lane and metadata counts.
- `by_saint.md` - grouped by saint or received source.
- `by_lane.md` - grouped by source lane.
- `classics_crosswalk.jsonl` / `classics_crosswalk.md` - review queue for Orthodox/patristic-looking records already prepared in `/home/ark/classics`; no text is copied by this crosswalk.
- `legacy_fathers_index.jsonl` / `legacy_fathers_index.md` - legacy OPA `Fathers/` extraction directories preserved as source witnesses.
- `topic_guides/warrior_saints/` - source-prep navigation for King David,
  St Christopher, St George, and warrior-saint acquisition.

These files are browse indexes only. They are not semantic chunks, embeddings,
graph nodes, or interpretive claims.
