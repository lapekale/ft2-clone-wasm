#!/usr/bin/env python3
"""Generate browser-only adaptations without changing the FT2 submodule."""
from pathlib import Path

out = Path('www/.ft2-build')
out.mkdir(parents=True, exist_ok=True)
source = Path('ft2-clone/src/ft2_diskop.c').read_text()
source = source.replace('#include <fts.h> // for fts_open() and stuff in recursiveDelete()\n', '')
start = source.rindex('static bool deleteDirRecursive(UNICHAR *strU)')
end = source.index('\nstatic bool makeDirAnsi', start)
source = source[:start] + '''static bool deleteDirRecursive(UNICHAR *path)
{
    DIR *dir = opendir(path);
    if (!dir) return false;
    bool ok = true;
    struct dirent *entry;
    while ((entry = readdir(dir)) != NULL) {
        if (!strcmp(entry->d_name, ".") || !strcmp(entry->d_name, "..")) continue;
        size_t size = strlen(path) + strlen(entry->d_name) + 2;
        char *child = malloc(size);
        if (!child) { ok = false; break; }
        snprintf(child, size, "%s/%s", path, entry->d_name);
        struct stat st;
        if (lstat(child, &st) != 0 ||
            (S_ISDIR(st.st_mode) ? !deleteDirRecursive(child) : remove(child) != 0)) ok = false;
        free(child);
    }
    closedir(dir);
    return ok && rmdir(path) == 0;
}
''' + source[end:]
source = source.replace('\tsetupInitialPaths();\n\tsetDiskOpItem(0);', '''\tsetupInitialPaths();
\tstrcpy(FReq_ModCurPathU, "/schwember");
\tstrcpy(FReq_InsCurPathU, "/schwember");
\tstrcpy(FReq_SmpCurPathU, "/schwember");
\tstrcpy(FReq_PatCurPathU, "/schwember");
\tstrcpy(FReq_TrkCurPathU, "/schwember");
\tsetDiskOpItem(0);''')
(out / 'ft2_diskop.c').write_text(source)
scopes = Path('ft2-clone/src/scopes/ft2_scopes.c').read_text()
scopes = scopes.replace('static void updateScopes(void)', 'void updateScopes(void)')
(out / 'ft2_scopes.c').write_text(scopes)

shell = Path('src/shell.html').read_text()
shell = shell.replace('var PT2_W = 320, PT2_H = 255;', 'var PT2_W = 632, PT2_H = 400;')
shell = shell.replace('<title>pt2-clone — web</title>', '<title>ft2-clone — web</title>').replace('content="pt2-clone"', 'content="FT2"')
shell = shell.replace("try { FS.chdir('/schwember'); } catch (e) {}", "try { FS.chdir('/schwember'); ENV.XDG_CONFIG_HOME = '/no-such-config-directory'; } catch (e) {}")
start = shell.index('      try {\n        var hasIni = false;')
end = shell.index("      try { FS.chdir('/schwember');", start)
shell = shell[:start] + shell[end:]
shell = shell.replace('https://github.com/lapekale/pt2-clone-wasm', 'https://github.com/lapekale/ft2-clone-wasm')
# FT2 does not provide PT2's pattern undo toggle.
shell = shell.replace('data-key="UNDO">', 'data-key="UNDO" disabled title="Unavailable in FT2">').replace('data-key="REDO">', 'data-key="REDO" disabled title="Unavailable in FT2">')
# The standalone FT2 build doesn't install or replace PT2's service worker.
shell = shell.replace("if ('serviceWorker' in navigator) {", "if (false && 'serviceWorker' in navigator) {")
(out / 'shell.html').write_text(shell)
