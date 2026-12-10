# Robert Sperry — Portfolio

Unified static portfolio published to `https://rws1st.github.io/`.

- **Reading** (`phonicspark/`, `web-port/`, `explorer/`, `browser/`): synced from `DawnSpark/Web/Portfolio/`.
- **Mathematics** (`math/`): synced from `FloatingAlgebra/p1-core/dist/`.

## Refreshing after changes in DawnSpark or FloatingAlgebra

```bash
python3 sync.py
git add -A
git commit -m "Update portfolio builds"
git push
```

Both `DawnSpark` and `FloatingAlgebra` source repositories stay completely independent (and can remain private). Only their static browser-ready builds are copied into this repository.
