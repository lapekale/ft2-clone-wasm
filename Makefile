EMCC ?= emcc
EMSDK ?= $(HOME)/emsdk
WEB_DIR := src
OUT_DIR := www
FT_TARGET := $(OUT_DIR)/ft2-clone
FT_SOURCES := $(filter-out ft2-clone/src/ft2_diskop.c ft2-clone/src/ft2_unicode.c,$(wildcard ft2-clone/src/*.c)) \
              $(wildcard ft2-clone/src/gfxdata/*.c ft2-clone/src/mixer/*.c ft2-clone/src/modloaders/*.c ft2-clone/src/smploaders/*.c) $(filter-out ft2-clone/src/scopes/ft2_scopes.c,$(wildcard ft2-clone/src/scopes/*.c))

.PHONY: all clean serve
all: $(FT_TARGET).html

$(FT_TARGET).html: $(FT_SOURCES) ft2-clone/src/ft2_diskop.c ft2-clone/src/scopes/ft2_scopes.c $(WEB_DIR)/prepare_ft2.py $(WEB_DIR)/build_version.py $(WEB_DIR)/shell.html $(WEB_DIR)/pt2_wasm_shim.c $(WEB_DIR)/ft2_unicode_wasm.c Makefile
	python3 $(WEB_DIR)/prepare_ft2.py
	python3 $(WEB_DIR)/build_version.py $(OUT_DIR)/.ft2-build/shell.html $(OUT_DIR)/.ft2-build/versioned-shell.html ft2-clone
	$(EMCC) $(FT_SOURCES) $(OUT_DIR)/.ft2-build/ft2_diskop.c $(OUT_DIR)/.ft2-build/ft2_scopes.c $(WEB_DIR)/pt2_wasm_shim.c $(WEB_DIR)/ft2_unicode_wasm.c -O2 -ffast-math -DNDEBUG -DFT2_WASM -Ift2-clone/src -Ift2-clone/src/scopes -sUSE_SDL=2 -sASYNCIFY -sASYNCIFY_STACK_SIZE=262144 -sALLOW_MEMORY_GROWTH=1 -sINITIAL_MEMORY=67108864 -sEXPORTED_FUNCTIONS=_main,_updateScopes,_pt2_resume_audio -sEXPORTED_RUNTIME_METHODS=addRunDependency,removeRunDependency --js-library $(EMSDK)/upstream/emscripten/src/lib/libidbfs.js --shell-file $(OUT_DIR)/.ft2-build/versioned-shell.html -Wl,--wrap=loadConfigOrSetDefaults -Wl,--wrap=hpc_Wait -Wl,--wrap=SDL_GetGlobalMouseState -Wl,--wrap=SDL_GetWindowPosition -Wl,--wrap=SDL_CreateThread -Wl,--wrap=SDL_DetachThread -Wl,--wrap=SDL_ShowSimpleMessageBox -o $(FT_TARGET).html

	mv $(OUT_DIR)/.build-version.json $(OUT_DIR)/build-version.json
	cp src/files.html src/index.html src/manifest.json src/icon-192.png src/icon-512.png src/icon-maskable-512.png src/apple-touch-icon.png $(OUT_DIR)/

clean:
	rm -rf $(OUT_DIR)/.ft2-build $(OUT_DIR)/ft2-clone.html $(OUT_DIR)/ft2-clone.js $(OUT_DIR)/ft2-clone.wasm $(OUT_DIR)/files.html $(OUT_DIR)/index.html

serve: all
	python3 -m http.server --directory $(OUT_DIR) 8000
