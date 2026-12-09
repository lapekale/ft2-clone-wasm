# ft2-clone-wasm

FastTracker II clone compiled for the browser. The upstream submodule remains unchanged; browser adaptations live in src/.

[Open FT2 in your browser](https://ft2-wasm.netlify.app/ft2-clone)

Based on [8bitbubsy's ft2-clone](https://github.com/8bitbubsy/ft2-clone). See also [pt2-clone-wasm](https://github.com/lapekale/pt2-clone-wasm), the browser version of 8bitbubsy's [pt2-clone](https://github.com/8bitbubsy/pt2-clone).

Run `source ../emsdk/emsdk_env.sh` and `make`, then `make serve`. Serve the generated www directory from the same origin as pt2-clone-wasm to share /schwember browser storage.

The FT2 submodule is unchanged; src/prepare_ft2.py creates adapted copies for the build. PT2 and FT2 must be served from the same origin to share browser storage. Close one tracker before using the other: simultaneous open sessions can overwrite each other’s filesystem changes. The inherited Undo and Redo touch buttons are disabled because FT2 does not implement the PT2 pattern undo shortcut.
