# m79, one AAW: h6/k2 profiles 2211000 and 3111000

Each ZIP below is the publication bundle, with its bytes unchanged. It contains the exact inner ZIP checked by the independent auditor, a `FAV.md` recording the verdict, and a `SHA256SUMS` file. The verdict applies to the inner ZIP and its stated case only. It is not a digital signature or a separate verdict on the outer bundle.

| Case | Publication bundle | Replay inside the extracted inner ZIP |
| --- | --- | --- |
| 2211000 e0 | [ZIP](m79-r1-h6k2-2211000-e0-publicable.zip) | `sh replay.sh --full` |
| 2211000 e1 | [ZIP](m79-r1-h6k2-2211000-e1-publicable.zip) | `sh replay.sh --full` |
| 3111000 e0 | [ZIP](m79-r1-h6k2-3111000-e0-publicable.zip) | `sh replay.sh --fresh` |
| 3111000 e1a | [ZIP](m79-r1-h6k2-3111000-e1a-publicable.zip) | `sh replay.sh --fresh` |
| 3111000 e1b | [ZIP](m79-r1-h6k2-3111000-e1b-publicable.zip) | `sh replay.sh --fresh` |

**Scope.** The five cases assume a given 7\|8 cut, one AAW, and six AWW. Here e0 means neither AAW endpoint carries AWW; e1 means exactly one does. For profile 3111000, e1a is the triple endpoint case and e1b is the single endpoint case. These packages do not cover e2 or h7, or prove that a suitable cut exists.

**Reproduction.** Run `sha256sum -c SHA256SUMS` in this directory. Extract the chosen bundle into an empty directory and check its own `SHA256SUMS`. Read `FAV.md` for the audit scope and inner ZIP hash. Extract the inner ZIP into a separate empty directory and run the replay command from the table there. The original inner filenames retain their historical candidate labels.
