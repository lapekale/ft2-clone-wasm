# ft2-clone-wasm

Use FastTracker on your phone, with an on-screen keyboard and touch controls.

[Open FT2 in your browser](https://ft2-wasm.netlify.app/ft2-clone)

[![FT2 with on-screen controls](docs/screenshot.png)](https://ft2-wasm.netlify.app/ft2-clone)

The tracker is based on [8bitbubsy's original ft2-clone](https://github.com/8bitbubsy/ft2-clone). Thank you, 8bitbubsy! The original source is kept unchanged. A small shim and build-time patches connect it to the browser when building WebAssembly.

The web file manager lets you add and retrieve modules and samples from the tracker's browser storage.

See also my [pt2-clone-wasm](https://github.com/lapekale/pt2-clone-wasm), another tracker for the web with an on-screen keyboard.

## Build

```sh
git clone --recurse-submodules https://github.com/lapekale/ft2-clone-wasm.git
source ~/emsdk/emsdk_env.sh
make
make serve
```

Open http://localhost:8000/.

PT2 and FT2 share browser storage only when served from the same origin. Close one before using the other to avoid overwriting files.

## License

The WebAssembly wrapper uses the [VibeCoded AI-Slop License](LICENSE). The original tracker submodule and other third-party components keep their own licenses.
