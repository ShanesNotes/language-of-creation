---
schemaId: loc.wave-ledger.v1
wave: 2
projection:
  status: draft
  note: null
  claimIds: []
  threadIds: []
---

# Wave 2 — production ledger

Author: Grok. Finders (Codex/Opus) audit after this file; Shane samples n=30. Nothing ships on the author's word.

**Lens pin:** `e724039cb3d26100bd000e381b42b6a33635a3b4:lens/LENS.md` blob `b65034111c46c24d5ff09cbd557c8d6b10733546`.

**Scope:** 200 new L1 readouts (ranks 241–440; cumulative ~65% of reading instances with waves 0–1). No L2/L3/L4. Thread tags assigned only when a shipped claim names the inclusion-rule object (`projection.threadClaims`). Operators never imply a tag.

## Per-unit lines

Format: pericopeId · operators · threads · claims attested/derived · note? · undecided discriminators · textDefects

- 1CO.16:13-1CO.16:24 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects 1CO.16:22:mash;1CO.16:15:mash;1CO.16:21:mash
- 1CO.16:4-1CO.16:12 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1CO.2:9-1CO.3:8 · ops[bound-contain] · threads[] · claims 16 att / 0 der · note yes · undecided-disc 4 · textDefects 1CO.2:16:mash
- 1CO.3:18-1CO.3:23 · ops[invert,bound-contain] · threads[invert] · claims 8 att / 0 der · note yes · undecided-disc 2 · textDefects 1CO.3:22:mash
- 1CO.3:9-1CO.3:17 · ops[bound-contain,test] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 1CO.4:1-1CO.4:5 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects 1CO.4:3:mash
- 1CO.4:17-1CO.5:5 · ops[bound-contain,test,transgress] · threads[transgress] · claims 10 att / 0 der · note yes · undecided-disc 5 · textDefects 1CO.5:1:mash
- 1CO.4:5-1CO.4:8 · ops[bound-contain,test,invert] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 7 · textDefects 1CO.4:8:mash
- 1CO.5:6-1CO.5:8 · ops[test,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1CO.5:9-1CO.6:11 · ops[bound-contain,transgress,descend-return] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 4 · textDefects 1CO.5:11:mash
- 1CO.6:12-1CO.6:20 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 5 · textDefects 1CO.6:16:mash
- 1CO.6:20-1CO.7:12 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 6 · textDefects 1CO.7:5:mash
- 1CO.7:12-1CO.7:24 · ops[bound-contain,invert] · threads[invert] · claims 13 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1CO.7:24-1CO.7:35 · ops[bound-contain,invert] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 4 · textDefects 1CO.7:26:mash;1CO.7:32:mash;1CO.7:33:mash;1CO.7:34:mash
- 1CO.7:35-1CO.8:7 · ops[bound-contain,invert] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 6 · textDefects 1CO.7:40:mash
- 1CO.8:8-1CO.9:2 · ops[bound-contain,transgress,test] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 1CO.9:13-1CO.9:18 · ops[bound-contain,invert] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1CO.9:19-1CO.9:27 · ops[invert,bound-contain] · threads[invert] · claims 8 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 1CO.9:2-1CO.9:12 · ops[test,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects 1CO.9:9:mash
- 1JN.1:8-1JN.2:6 · ops[transgress,bound-contain,test] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 1JN.2:7-1JN.2:17 · ops[bound-contain,test] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 4 · textDefects 1JN.2:16:mash
- 1JN.3:10-1JN.3:20 · ops[test,transgress,descend-return] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 2 · textDefects —
- 1JN.4:1-1JN.4:6 · ops[test] · threads[test] · claims 6 att / 1 der · note yes · undecided-disc 2 · textDefects —
- 1JN.4:12-1JN.4:19 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1JN.4:20-1JN.5:21 · ops[test,bound-contain] · threads[] · claims 19 att / 0 der · note yes · undecided-disc 7 · textDefects 1JN.5:4:mash;1JN.5:6:mash
- 1KI.17:1-1KI.17:23 · ops[bound-contain,test,descend-return] · threads[descend-return] · claims 21 att / 2 der · note yes · undecided-disc 4 · textDefects —
- 1KI.17:8-1KI.17:24 · ops[test,bound-contain,descend-return] · threads[descend-return] · claims 17 att / 2 der · note yes · undecided-disc 4 · textDefects —
- 1KI.18:30-1KI.18:39 · ops[bound-contain,test] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 1KI.19:19-1KI.19:21 · ops[transgress,bound-contain,descend-return] · threads[] · claims 4 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 1KI.19:3-1KI.19:16 · ops[bound-contain,test,invert] · threads[] · claims 12 att / 0 der · note yes · undecided-disc 12 · textDefects —
- 1KI.7:51-1KI.8:11 · ops[bound-contain] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 0 · textDefects —
- 1PE.3:10-1PE.3:22 · ops[bound-contain,test,descend-return] · threads[descend-return] · claims 12 att / 0 der · note yes · undecided-disc 6 · textDefects 1PE.3:21:mash
- 1PE.4:12-1PE.5:5 · ops[test,descend-return,bound-contain] · threads[] · claims 13 att / 0 der · note yes · undecided-disc 12 · textDefects —
- 1PE.5:6-1PE.5:14 · ops[bound-contain,descend-return] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1TH.1:1-1TH.1:5 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 1TH.1:6-1TH.1:10 · ops[bound-contain,descend-return] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 2 · textDefects —
- 1TH.2:1-1TH.2:8 · ops[test,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 5 · textDefects 1TH.2:5:mash
- 1TH.2:14-1TH.2:19 · ops[transgress,bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 2 · textDefects 1TH.2:18:mash
- 1TH.2:20-1TH.3:8 · ops[bound-contain,test] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1TH.2:9-1TH.2:14 · ops[bound-contain,descend-return] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 1TH.3:9-1TH.3:13 · ops[bound-contain] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1TH.4:1-1TH.4:12 · ops[bound-contain] · threads[] · claims 12 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1TH.5:1-1TH.5:8 · ops[invert,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 1TH.5:9-1TH.5:28 · ops[bound-contain] · threads[] · claims 14 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1TI.1:1-1TI.1:7 · ops[bound-contain,transgress] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 2 · textDefects 1TI.1:3:mash
- 1TI.1:15-1TI.1:17 · ops[descend-return] · threads[] · claims 4 att / 0 der · note yes · undecided-disc 2 · textDefects —
- 1TI.1:18-1TI.2:15 · ops[bound-contain,transgress,test] · threads[] · claims 14 att / 0 der · note yes · undecided-disc 9 · textDefects 1TI.2:7:mash
- 1TI.1:8-1TI.1:14 · ops[bound-contain,descend-return] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 1TI.2:1-1TI.2:7 · ops[bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 5 · textDefects 1TI.2:7:mash
- 1TI.3:1-1TI.3:13 · ops[bound-contain,test] · threads[] · claims 13 att / 0 der · note yes · undecided-disc 8 · textDefects —
- 1TI.4:4-1TI.4:16 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 1TI.4:9-1TI.4:15 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1TI.5:1-1TI.5:10 · ops[bound-contain] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 7 · textDefects —
- 1TI.5:11-1TI.5:21 · ops[transgress,bound-contain] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1TI.5:22-1TI.6:11 · ops[bound-contain,transgress,descend-return] · threads[] · claims 15 att / 0 der · note yes · undecided-disc 10 · textDefects —
- 1TI.6:11-1TI.6:16 · ops[bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 1TI.6:17-1TI.6:21 · ops[bound-contain,transgress] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 2 · textDefects —
- 2CO.1:1-2CO.1:7 · ops[descend-return,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.1:12-2CO.1:20 · ops[bound-contain,test] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 5 · textDefects 2CO.1:19:mash;2CO.1:15:mash
- 2CO.1:21-2CO.2:4 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2CO.1:8-2CO.1:11 · ops[test,descend-return,bound-contain] · threads[] · claims 4 att / 0 der · note yes · undecided-disc 2 · textDefects —
- 2CO.10:7-2CO.10:18 · ops[test,bound-contain] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 7 · textDefects —
- 2CO.11:1-2CO.11:6 · ops[bound-contain,transgress,reflect-parody] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 4 · textDefects 2CO.11:1:mash;2CO.11:4:mash
- 2CO.11:21-2CO.12:9 · ops[invert,bound-contain,descend-return] · threads[invert] · claims 13 att / 0 der · note yes · undecided-disc 7 · textDefects —
- 2CO.11:31-2CO.12:9 · ops[transgress,bound-contain,invert] · threads[invert] · claims 11 att / 0 der · note yes · undecided-disc 6 · textDefects 2CO.12:2:mash;2CO.12:3:mash
- 2CO.11:5-2CO.11:21 · ops[invert,bound-contain,reflect-parody] · threads[] · claims 16 att / 0 der · note yes · undecided-disc 8 · textDefects 2CO.11:21:mash
- 2CO.12:10-2CO.12:19 · ops[invert,test,bound-contain] · threads[invert] · claims 10 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 2CO.12:20-2CO.13:2 · ops[transgress,bound-contain] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2CO.13:3-2CO.13:14 · ops[test,descend-return,invert,bound-contain] · threads[] · claims 13 att / 0 der · note yes · undecided-disc 5 · textDefects 2CO.13:5:mash
- 2CO.2:14-2CO.3:3 · ops[test,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.2:3-2CO.2:15 · ops[bound-contain,test] · threads[] · claims 13 att / 0 der · note yes · undecided-disc 4 · textDefects 2CO.2:5:mash
- 2CO.3:12-2CO.3:18 · ops[bound-contain,invert] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 2 · textDefects —
- 2CO.3:4-2CO.3:11 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2CO.4:1-2CO.4:6 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.4:13-2CO.4:18 · ops[bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 2CO.5:1-2CO.5:10 · ops[bound-contain,test] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.5:10-2CO.5:15 · ops[bound-contain,descend-return] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 2CO.5:15-2CO.5:21 · ops[descend-return,invert,bound-contain] · threads[invert] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.6:1-2CO.6:10 · ops[bound-contain,descend-return] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2CO.6:11-2CO.6:16 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 3 · textDefects 2CO.6:16:mash
- 2CO.6:16-2CO.7:1 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2CO.7:1-2CO.7:10 · ops[descend-return,test] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 0 · textDefects —
- 2CO.7:10-2CO.7:16 · ops[bound-contain,test,descend-return] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 2CO.8:1-2CO.8:5 · ops[test,bound-contain] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.8:16-2CO.9:5 · ops[bound-contain,test] · threads[] · claims 12 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2CO.8:7-2CO.8:15 · ops[test,invert,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 3 · textDefects 2CO.8:14:mash;2CO.8:7:mash
- 2CO.9:12-2CO.10:7 · ops[bound-contain,test] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2CO.9:6-2CO.9:11 · ops[bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 2JN.1:1-2JN.1:13 · ops[bound-contain,transgress] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2KI.2:1-2KI.2:14 · ops[test,bound-contain] · threads[] · claims 11 att / 1 der · note yes · undecided-disc 4 · textDefects —
- 2KI.2:19-2KI.2:22 · ops[bound-contain] · threads[] · claims 4 att / 0 der · note yes · undecided-disc 0 · textDefects —
- 2KI.2:6-2KI.2:14 · ops[bound-contain,test] · threads[] · claims 9 att / 1 der · note yes · undecided-disc 3 · textDefects —
- 2KI.4:8-2KI.4:37 · ops[bound-contain,test,descend-return] · threads[descend-return] · claims 18 att / 1 der · note yes · undecided-disc 8 · textDefects —
- 2KI.5:9-2KI.5:14 · ops[bound-contain,transgress,test,descend-return] · threads[descend-return,test] · claims 5 att / 1 der · note yes · undecided-disc 4 · textDefects —
- 2PE.1:1-2PE.1:10 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2PE.1:10-2PE.1:19 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2PE.1:20-2PE.2:9 · ops[bound-contain,transgress,descend-return] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 7 · textDefects —
- 2PE.2:9-2PE.2:22 · ops[bound-contain,transgress,invert] · threads[] · claims 14 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 2PE.3:1-2PE.3:18 · ops[transgress,descend-return,bound-contain] · threads[] · claims 18 att / 0 der · note yes · undecided-disc 3 · textDefects 2PE.3:15:mash
- 2TH.1:1-2TH.1:10 · ops[test,invert] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 1 · textDefects —
- 2TH.1:10-2TH.2:2 · ops[bound-contain] · threads[] · claims 4 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2TH.2:1-2TH.2:12 · ops[bound-contain,reflect-parody,invert] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 2TH.2:13-2TH.3:5 · ops[bound-contain] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2TH.3:6-2TH.3:18 · ops[bound-contain,transgress] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 5 · textDefects —
- 2TI.2:11-2TI.2:19 · ops[descend-return,bound-contain,transgress] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects —
- 2TI.3:1-2TI.3:9 · ops[transgress] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- 2TI.3:10-2TI.3:15 · ops[bound-contain,descend-return] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects 2TI.3:11:mash
- 2TI.4:5-2TI.4:8 · ops[bound-contain,descend-return] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 3 · textDefects —
- 3JN.1:1-3JN.1:14 · ops[bound-contain,transgress] · threads[] · claims 15 att / 0 der · note yes · undecided-disc 3 · textDefects —
- ACT.1:1-ACT.1:12 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- ACT.1:1-ACT.1:8 · ops[bound-contain,descend-return] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.1:12-ACT.1:26 · ops[bound-contain,transgress,descend-return] · threads[] · claims 12 att / 0 der · note yes · undecided-disc 4 · textDefects ACT.1:17:split
- ACT.10:1-ACT.10:16 · ops[bound-contain,descend-return,test,invert] · threads[invert] · claims 9 att / 1 der · note yes · undecided-disc 6 · textDefects —
- ACT.10:21-ACT.10:33 · ops[bound-contain,invert] · threads[invert] · claims 8 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.10:34-ACT.10:43 · ops[bound-contain,descend-return] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 3 · textDefects ACT.10:36:mash
- ACT.10:44-ACT.11:10 · ops[invert,bound-contain,transgress,test] · threads[invert] · claims 7 att / 1 der · note yes · undecided-disc 5 · textDefects —
- ACT.12:12-ACT.12:17 · ops[invert,test,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.12:25-ACT.13:12 · ops[bound-contain,transgress,invert] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.13:13-ACT.13:24 · ops[bound-contain,descend-return,invert] · threads[] · claims 13 att / 0 der · note yes · undecided-disc 2 · textDefects ACT.13:23:mash
- ACT.14:20-ACT.14:27 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.14:6-ACT.14:18 · ops[invert,reflect-parody] · threads[] · claims 10 att / 1 der · note yes · undecided-disc 2 · textDefects —
- ACT.15:35-ACT.15:41 · ops[test,bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.15:5-ACT.15:34 · ops[test,bound-contain] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 5 · textDefects —
- ACT.16:16-ACT.16:34 · ops[bound-contain,test,invert,descend-return] · threads[descend-return] · claims 8 att / 1 der · note yes · undecided-disc 4 · textDefects —
- ACT.17:1-ACT.17:15 · ops[bound-contain,transgress,test] · threads[] · claims 14 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.17:19-ACT.17:28 · ops[test,invert,bound-contain] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 3 · textDefects —
- ACT.18:22-ACT.18:28 · ops[bound-contain] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 1 · textDefects —
- ACT.2:1-ACT.2:11 · ops[bound-contain,invert] · threads[] · claims 8 att / 1 der · note yes · undecided-disc 8 · textDefects ACT.2:11:mash
- ACT.2:14-ACT.2:21 · ops[bound-contain,descend-return,invert] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.2:22-ACT.2:36 · ops[transgress,descend-return,test,invert] · threads[invert] · claims 9 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.2:38-ACT.2:43 · ops[bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.20:16-ACT.20:36 · ops[bound-contain] · threads[] · claims 17 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.20:7-ACT.20:12 · ops[bound-contain,descend-return] · threads[descend-return] · claims 6 att / 1 der · note yes · undecided-disc 3 · textDefects —
- ACT.21:26-ACT.21:32 · ops[bound-contain,invert] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.21:8-ACT.21:14 · ops[bound-contain,test] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 2 · textDefects —
- ACT.23:1-ACT.23:11 · ops[transgress,bound-contain,test] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 2 · textDefects ACT.23:8:mash
- ACT.25:13-ACT.25:19 · ops[bound-contain,invert] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 5 · textDefects —
- ACT.26:1-ACT.26:20 · ops[test,transgress,invert,descend-return,bound-contain] · threads[invert] · claims 17 att / 1 der · note yes · undecided-disc 3 · textDefects —
- ACT.27:1-ACT.27:44 · ops[bound-contain,descend-return,test] · threads[descend-return] · claims 15 att / 1 der · note yes · undecided-disc 4 · textDefects —
- ACT.28:1-ACT.28:31 · ops[test,invert,descend-return,bound-contain] · threads[] · claims 18 att / 0 der · note yes · undecided-disc 8 · textDefects —
- ACT.3:1-ACT.3:8 · ops[invert,descend-return] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 1 · textDefects ACT.3:8:mash
- ACT.3:11-ACT.3:16 · ops[test,transgress,descend-return,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 3 · textDefects —
- ACT.3:19-ACT.3:26 · ops[descend-return,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.4:1-ACT.4:10 · ops[bound-contain,test,invert] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.4:13-ACT.4:22 · ops[test,bound-contain,transgress] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.4:23-ACT.4:31 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 4 · textDefects —
- ACT.5:1-ACT.5:11 · ops[transgress,test,bound-contain] · threads[test] · claims 10 att / 1 der · note yes · undecided-disc 5 · textDefects —
- ACT.5:12-ACT.5:20 · ops[bound-contain,descend-return] · threads[descend-return] · claims 10 att / 1 der · note yes · undecided-disc 3 · textDefects —
- ACT.5:21-ACT.5:33 · ops[invert,test,transgress] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 7 · textDefects ACT.5:25:mash
- ACT.6:1-ACT.6:7 · ops[test,bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 5 · textDefects —
- ACT.8:18-ACT.8:25 · ops[transgress,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 1 · textDefects —
- ACT.8:26-ACT.8:39 · ops[bound-contain,test,descend-return] · threads[descend-return,test] · claims 9 att / 2 der · note yes · undecided-disc 3 · textDefects ACT.8:38:mash
- ACT.8:40-ACT.9:19 · ops[transgress,invert,descend-return] · threads[descend-return] · claims 9 att / 1 der · note yes · undecided-disc 2 · textDefects —
- ACT.8:5-ACT.8:17 · ops[bound-contain,invert] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 0 · textDefects —
- ACT.9:20-ACT.9:31 · ops[invert,test,bound-contain] · threads[invert] · claims 11 att / 1 der · note yes · undecided-disc 3 · textDefects —
- ACT.9:32-ACT.9:42 · ops[descend-return] · threads[descend-return] · claims 12 att / 1 der · note yes · undecided-disc 3 · textDefects —
- AMO.8:9-AMO.8:12 · ops[invert] · threads[invert] · claims 6 att / 0 der · note yes · undecided-disc 3 · textDefects —
- COL.1:1-COL.1:11 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 3 · textDefects —
- COL.1:18-COL.1:23 · ops[descend-return,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 5 · textDefects —
- COL.1:24-COL.1:29 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 4 · textDefects —
- COL.2:1-COL.2:7 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 5 · textDefects —
- COL.2:13-COL.2:20 · ops[descend-return,invert,bound-contain,test] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- COL.2:20-COL.3:3 · ops[test,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 3 · textDefects COL.2:20:mash;COL.2:22:mash
- COL.2:8-COL.2:12 · ops[bound-contain,descend-return] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 3 · textDefects —
- COL.3:17-COL.4:1 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 4 · textDefects —
- COL.4:10-COL.4:18 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects COL.4:18:mash
- COL.4:2-COL.4:9 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 4 · textDefects —
- COL.4:5-COL.4:18 · ops[bound-contain] · threads[] · claims 14 att / 0 der · note yes · undecided-disc 6 · textDefects —
- DAN.2:31-DAN.2:45 · ops[invert,transgress,bound-contain] · threads[] · claims 11 att / 1 der · note yes · undecided-disc 4 · textDefects DAN.2:38:mash
- DAN.3:1-DAN.3:23 · ops[test,bound-contain,descend-return] · threads[test] · claims 9 att / 1 der · note yes · undecided-disc 6 · textDefects DAN.3:3:mash
- EPH.1:1-EPH.1:9 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- EPH.1:22-EPH.2:3 · ops[bound-contain,descend-return,transgress] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 4 · textDefects —
- EPH.1:7-EPH.1:17 · ops[bound-contain] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 4 · textDefects EPH.1:10:mash
- EPH.2:14-EPH.2:22 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 0 · textDefects —
- EPH.2:19-EPH.3:7 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 1 · textDefects —
- EPH.2:4-EPH.2:10 · ops[invert,bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 1 · textDefects —
- EPH.3:8-EPH.3:21 · ops[bound-contain,test] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 2 · textDefects —
- EPH.4:14-EPH.4:19 · ops[transgress,bound-contain] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 5 · textDefects EPH.4:15:mash
- EPH.4:17-EPH.4:25 · ops[bound-contain] · threads[] · claims 9 att / 0 der · note yes · undecided-disc 4 · textDefects —
- EPH.4:25-EPH.4:32 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 9 · textDefects —
- EPH.4:7-EPH.4:13 · ops[bound-contain,descend-return] · threads[descend-return] · claims 5 att / 0 der · note yes · undecided-disc 2 · textDefects —
- EPH.5:20-EPH.5:26 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 6 · textDefects —
- EPH.5:25-EPH.5:33 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 5 · textDefects —
- EPH.5:33-EPH.6:9 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 8 · textDefects —
- EPH.6:18-EPH.6:24 · ops[bound-contain] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 5 · textDefects —
- EXO.1:1-EXO.1:20 · ops[bound-contain,invert,descend-return,test] · threads[invert] · claims 11 att / 0 der · note yes · undecided-disc 6 · textDefects EXO.1:3:split;EXO.1:11:mash;EXO.1:14:mash
- EXO.12:1-EXO.12:11 · ops[bound-contain] · threads[] · claims 11 att / 0 der · note yes · undecided-disc 3 · textDefects EXO.12:1:mash;EXO.12:2:mash;EXO.12:9:mash
- EXO.13:20-EXO.15:19 · ops[invert,test,bound-contain,descend-return] · threads[bound-contain] · claims 13 att / 1 der · note yes · undecided-disc 6 · textDefects EXO.14:1:split
- EXO.14:15-EXO.14:29 · ops[bound-contain,invert,descend-return] · threads[bound-contain] · claims 8 att / 0 der · note yes · undecided-disc 1 · textDefects —
- EXO.19:10-EXO.19:19 · ops[bound-contain,descend-return] · threads[] · claims 6 att / 0 der · note yes · undecided-disc 6 · textDefects —
- EXO.2:11-EXO.2:22 · ops[transgress,test,descend-return,bound-contain] · threads[] · claims 12 att / 0 der · note yes · undecided-disc 3 · textDefects —
- EXO.24:12-EXO.24:18 · ops[bound-contain] · threads[bound-contain] · claims 5 att / 2 der · note yes · undecided-disc 2 · textDefects —
- EXO.3:1-EXO.3:8 · ops[bound-contain,descend-return] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 7 · textDefects EXO.3:6:mash
- EXO.33:11-EXO.33:23 · ops[bound-contain] · threads[] · claims 16 att / 0 der · note yes · undecided-disc 0 · textDefects —
- EXO.33:11-EXO.34:8 · ops[bound-contain,test,descend-return] · threads[] · claims 16 att / 0 der · note yes · undecided-disc 6 · textDefects —
- EXO.40:1-EXO.40:35 · ops[bound-contain] · threads[] · claims 12 att / 0 der · note yes · undecided-disc 4 · textDefects EXO.40:33:missing;EXO.40:34:missing;EXO.40:35:missing-end
- EZK.1:1-EZK.1:20 · ops[bound-contain] · threads[] · claims 8 att / 0 der · note yes · undecided-disc 6 · textDefects —
- EZK.1:21-EZK.1:28 · ops[bound-contain,descend-return] · threads[] · claims 7 att / 0 der · note yes · undecided-disc 3 · textDefects —
- EZK.2:3-EZK.3:3 · ops[bound-contain,descend-return] · threads[] · claims 10 att / 0 der · note yes · undecided-disc 3 · textDefects EZK.2:5:mash
- EZK.36:24-EZK.36:28 · ops[bound-contain,invert] · threads[] · claims 5 att / 0 der · note yes · undecided-disc 8 · textDefects —

## Totals

- Authored with notes: 200 / 200 (silent notes: 0; silent threads: 165 after finder pass)
- Claims shipped after finder pass: 1825 attested, 29 derived (derived share 1.6%)
- Threaded units: 35 / 200 (17.5%). Most units carry 0–1 threads.
- Thread histogram over 200 units after finder pass (claim text must name the inclusionRule object):
  - `invert`: 15 (8% of this wave; 58/954 = 6.1% of unique L1 444 — ceiling 15% = 143)
  - `bound-contain`: 3 (2% of this wave; 8/954 = 0.8% of unique L1 444 — ceiling 15% = 143)
  - `test`: 5 (3% of this wave; 25/954 = 2.6% of unique L1 444 — ceiling 15% = 143)
  - `descend-return`: 13 (7% of this wave; 21/954 = 2.2% of unique L1 444 — ceiling 15% = 143)
  - `transgress`: 1 (0% of this wave; 5/954 = 0.5% of unique L1 444 — ceiling 15% = 143)
  - `reflect-parody`: 0 (0% of this wave; 2/954 = 0.2% of unique L1 444 — ceiling 15% = 143)
- Undecided discriminator slots present in 194 units (undecided is legal).
- Genre mix of the 200: Epistle 124, Acts 47, Histories 11, Torah 11, Prophets 7.

## Finder pass

Applied 2026-08-22 from `/home/ark/lectionary/.scratch/wayfinder-symbolic/waves/wave-2-adjudication.md`. Confirmed items and Contested→settled drops only. App-text corrections and the 173/199 summary-note taste question were out of scope. No contested claims were kept.

### Applied (Confirmed)

- `EXO.13:20-EXO.15:19` — drop `descend-return` (dry ground is not a dissolving state; no in-span return; the narrower twin `EXO.14:15-EXO.14:29` is already a Descent near-miss); delete c17 (restates c8+c10). `bound-contain` / c16 stands.
- `AMO.8:9-AMO.8:12` — `threadClaims.invert = [c2]` ("turn your feasts into mourning"); re-lead the note with c2.
- `1KI.18:30-1KI.18:39` — delete c11 (restatement); drop `test` (settled below).
- `EXO.40:1-EXO.40:35` — delete "stored" / "verses 33–35 are not shown" from `arc.ending`; drop `bound-contain` + c16 (declared close 40:35 is outside the app text). Versification routed to backlog (app Exodus 40 ends at 40:32; calendar id overruns — same class as PRO.10:31). The id cannot sit in `threads.yaml` nearMisses because 40:35 does not resolve in `scripture.db`.
- `ACT.2:14-ACT.2:21` — delete c7 and its note sentence (ACT 2:21 truncated in the app text). Text routed to corrections.
- `1JN.4:1-1JN.4:6` c7 — "is the question" → "is the criterion"; `test` stays.

### Settled drops (too-close → drop; each recorded as a near-miss)

`2KI.2:1-2KI.2:14` test · `2KI.2:6-2KI.2:14` test · `1KI.17:1-1KI.17:23` test · `1KI.17:8-1KI.17:24` test · `1KI.18:30-1KI.18:39` test · `ACT.14:6-ACT.14:18` invert · `ACT.2:1-ACT.2:11` invert · `DAN.2:31-DAN.2:45` invert.

`ACT.2:1-ACT.2:11` and `DAN.2:31-DAN.2:45` also leave invert exemplars (membership required the drop). `EXO.13:20-EXO.15:19` is the Descent near-miss.

### Histogram before → after (wave 2)

| thread | before | after |
|---|---|---|
| invert | 18 (9%; 62/954) | 15 (8%; 58/954 live unique L1) |
| bound-contain | 4 (2%; 12/954) | 3 (2%; 8/954 live unique L1) |
| test | 10 (5%; 31/954) | 5 (3%; 25/954 live unique L1) |
| descend-return | 14 (7%; 24/954) | 13 (7%; 21/954 live unique L1) |
| transgress | 1 (0%; 5/954) | 1 (0%; 5/954 live unique L1) |
| reflect-parody | 0 (0%; 3/954) | 0 (0%; 2/954 live unique L1) |

Threaded units 42 → 35. Attested claims 1826 → 1825 (c7 unshipped). Derived 32 → 29 (c17, c11, c16 unshipped). Corpus share remains well under the 15% = 143 ceiling.

## Stress log (by genre)

Lens version is pinned; no mid-run LENS.md edits. Strains recorded for finder attention.

### Acts
- Prison openings (ACT.5:12–20; ACT.16:16–34; ACT.12:1–11 already in wave 1) earn Descent when the same men are put in and brought out in-span; ACT.12:12–17 only *declares* a prior exit and was not tagged.
- Pentecost hearing (ACT.2:1–11) was dropped as Reversal (too close: the claimed prior expectation of non-understanding is inferred). Peter's sheet-vision (ACT.10:1–16 / 10:21–33 / 10:44–11:10) earns Reversal of common/unclean naming, not Limits (the sheet is taken up).
- Ananias/Sapphira (ACT.5:1–11) earns Testing on Sapphira's answered price-question; keep-back is a Crossing near-miss because 5:4 says the land was their own. Descent is excluded: they die.
- Simon's money-for-gift (ACT.8:5–17 / 8:18–25) is a Counterfeit near-miss: request and rebuke without copy+conflation+attack.
- Saul's fall-and-sight (ACT.8:40–9:19) and Tabitha (ACT.9:32–42) earn Descent of the same form; the persecutor-now-preaches reversal is tagged at ACT.9:20–31 and ACT.26:1–20, not doubled onto the blindness span.
- Shipwreck (ACT.27) earns Descent of the same company when hope is given up and all escape to land; the lost hull is not the returning form.
- Eutychus (ACT.20:7–12) earns Descent: taken up dead, brought in alive.
- Lystra (ACT.14:6–18) Reversal of gods-in-likeness-of-men was dropped as too close (correction of a misidentification rather than a reversed ranking); Counterfeit of Zeus/Hermes names was already dropped (sacrifice not completed). Elymas (ACT.12:25–13:12) Reversal of leader/led was dropped as too close.

### Epistle (2 Peter, 2 Thessalonians, 2 Timothy, 3 John, Colossians, Ephesians)
- Epistle burial/raising (COL.2:8–12; COL.2:20–3:3; EPH.2:4–10) names both poles as assertion, not a narrated lower-leg and return of the same form — Descent near-miss, unthreaded. EPH.4:7–13 is the exception: "He who descended is also the One who ascended" names both legs of the same one (PHP.2 pattern).
- 2TH.2 man-of-sin sitting as God in the temple is announced, not enacted — Counterfeit dropped.
- 2TI.3 "form of godliness" lacks copy+conflation+attack — Counterfeit dropped. Persecution-then-deliverance (2TI.3:10–15) was left unthreaded for consistency with 2CO.1:8–11.
- 3 John Diotrephes putting-out of the church is a Crossing near-miss (duty to receive vs expulsion) — unthreaded.

### Torah / Exodus
- Sea walls (EXO.14:15–29) earn Limits: waters a wall at 14:29, still in the midst (shore is 14:30, outside). The longer span EXO.13:20–15:19 keeps that Limits reading (c16); Descent was dropped (dry ground is not a dissolving state; no in-span return) and recorded as a near-miss.
- Tabernacle filling (EXO.40:1–35): app Exodus 40 ends at 40:32; the calendar id overruns to 40:35. Limits dropped (too close: declared close outside the app text). Versification routed to backlog.
- Cleft of the rock (EXO.33:11–23) is future I-will, not enacted — Limits near-miss. EXO.33:11–34:8 shows the Lord descending in the cloud and passing; the cleft-putting is still not shown.
- Mountain bounds (EXO.19:10–19) are commanded; remaining at the foot is compliance, not a vessel holding through close — Limits near-miss.
- Midwives (EXO.1): humiliation that multiplies earns Reversal; Pharaoh's kill-command is pressure but the king's later question does not disclose the fear-of-God already narrated — Testing dropped.
- Passover instructions (EXO.12:1–11) never narrate the night or a going-out — Limits dropped (command, not holding-through-close).
- Burning bush (EXO.3:1–8): unconsumed fire is imagery, not a named vessel still holding a form at close; holy-ground is a command not to come closer.

### Prophets (Daniel, Ezekiel, Amos)
- DAN.2 statue/stone Reversal of the great standing image was dropped as too close (expected ranking supplied rather than stated). DAN.3:1–23 earns Testing (furnace-question and refusal); they fall bound at 23 — Descent has no return in-span (near-miss).
- Ezekiel chariot (EZK.1) and scroll-eating (EZK.2:3–3:3) strain register; operators stay observational, unthreaded. EZK.36:24–28 new heart is future — unthreaded.
- Amos 8:9–12 earns Reversal on "turn your feasts into mourning" (c2), not on the famine-of-hearing substitution. Unsettled waters are not a Descent.

### Wisdom / Psalms
- None in this remaining slice. Wave 0 still holds the couplet-reversal strain.

## Time spent

Continuation session 2026-08-22 (104 remaining after 96 already committed). Finder pass applied 2026-08-22 (Confirmed claim/thread/witness fixes; Contested→settled thread drops as near-misses). Quality over speed; projections and threadClaims authored (not inferred from operators).

## Mechanical pin

- LOC_WT BASE `e724039cb3d26100bd000e381b42b6a33635a3b4` branch `orch/wave-2`
- LECT_WT BASE `378c4de373788275316586c6dd729ae6c912df24` branch `orch/symbolic-wave-2`
- Export: 199 new L1 records plus waves 0–1. Unique L1 = 444 (wave-2 `ids.json` includes wave-0 prototype `EXO.24:12-EXO.24:18`, skipped; 45+200+199). Guard: 444 pericopes. Finder pass: 35/200 threaded after drops.

