# Runtime dependencies and design credits

All dependency versions and package integrity values are pinned in `pnpm-lock.yaml`.

| Component | Version | License |
| --- | --- | --- |
| MathJax browser SVG renderer | 4.1.3 | [Apache 2.0](licenses/Apache-2.0.txt) |
| MathJax New Computer Modern adapter/data | 4.1.3 | Apache 2.0, with separate GUST font notices |
| New Computer Modern font outlines shipped with that adapter | MathJax package 4.1.3 | [GUST Font License](licenses/GUST-FONT-LICENSE.txt), [LPPL 1.3c](licenses/LPPL-1.3c.txt) |
| Cortex Compute Engine | 0.127.0 | [MIT](licenses/Cortex-MIT.txt) |
| Ajv JSON Schema validator | 8.20.0 | [MIT](licenses/Ajv-MIT.txt) |
| YAML configuration parser/serializer | 2.8.1 | [ISC](licenses/YAML-ISC.txt) |

Font notices retained from the unchanged P0 dependency audit:

> Copyright (c) 2024 MathJax, Inc. (www.mathjax.org)
> Original copyright: (C) 2019-2021 Antonis Tsolomitis.
> This work is released under the GUST Font License.

The [font metadata audit](licenses/font-metadata-audit.json) covers the 105 shipped WOFF2 files. The renderer uses SVG outline data from the same unchanged pinned font package. The adapter's Apache package metadata does not replace the outlines' GUST license. P0's `THIRD-PARTY-NOTICES.md` retains the original package and license retrieval sources and hashes.

`scripts/vendor.mjs` copies the complete pinned MathJax packages unchanged, including their metadata and embedded notices. Production builds also ship this notice and the license directory. No upstream font outlines or names have been changed.

Design references: *The Mechanical Universe*, Caltech, David Goodstein and James F. Blinn; and Manim Community. No video, still, or source code from these references is included. P1B's normalized progress, easing and curved trajectories are implemented directly over real MathJax fragment bindings.
