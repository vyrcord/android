from pathlib import Path
import re

# Keep upstream URLs, licensing notices, protocol identifiers and compatibility classes intact.
for prefix in ("android/installer/app/src/main", "android/loader/app/src/main", "bundle/src"):
    for path in Path(prefix).rglob("*"):
        if path.suffix not in {".kt", ".xml", ".json", ".ts", ".tsx"}:
            continue
        original = path.read_text(encoding="utf-8")
        output = []
        for line in original.splitlines(keepends=True):
            if re.search(r"copyright|SPDX", line, re.I):
                output.append(line)
                continue
            parts = re.split(r'(https?://[^\s"\x27<>]+)', line)
            for index in range(0, len(parts), 2):
                parts[index] = re.sub(r"\bEndcord\b", "Vyrcord", parts[index])
                parts[index] = parts[index].replace("HideEndcord", "HideVyrcord").replace("hideendcord", "hidevyrcord")
            output.append("".join(parts))
        branded = "".join(output)
        if branded != original:
            path.write_text(branded, encoding="utf-8")

theme_test = Path("bundle/test/themes.test.ts")
theme_test.write_text(theme_test.read_text().replace("the Endcord theme has the panda wallpaper",
    "the Vyrcord theme has the dragon wallpaper").replace('"Endcord"', '"Vyrcord"'))

theme_dir = Path("bundle/src/lib/addons/themes/builtin")
(theme_dir / "vyrcord-wallpaper.png").write_bytes(Path("bundle/src/plugins/vyrcord/owner.png").read_bytes())
(theme_dir / "endcord-wallpaper.png").unlink()
theme_index = theme_dir / "index.ts"
theme_index.write_text(theme_index.read_text().replace("endcord-wallpaper.png", "vyrcord-wallpaper.png")
    .replace("sleeping panda", "dragon").replace("dragon from the logo", "Vyrcord dragon"))

loader = Path("android/loader/app/src/main/kotlin/io/github/revenge/xposed/Constants.kt")
loader.write_text(loader.read_text().replace('"EndcordXposed', '"VyrcordXposed'))

custom_url_test = Path("android/loader/app/src/test/kotlin/io/github/revenge/xposed/tweaks/CustomBundleUrlTest.kt")
test_source = custom_url_test.read_text()
start = test_source.index("    @Test\n    fun `a custom link waits,")
end = test_source.index("    @Test", start + 10)
test_source = test_source[:start] + """    @Test
    fun `an unsigned published bundle cannot run while the custom link waits`() {
        setCustomUrl()
        RevengeUpdater.init(dataDir.path, debuggable = false)
        assertTrue(RevengeUpdater.customUrlWaiting())

        bundle.writeText("unsigned")
        etag.writeText(BuildConfig.BUNDLE_URL)
        assertFalse(RevengeUpdater.hasUsableBundle())
    }

""" + test_source[end:]
test_source = test_source.replace('fun `while a custom link waits, a bundle saved from it doesn\'t run`',
    'fun `a signed release build refuses a bundle saved from a custom link`')
test_source = test_source.replace(
    "// One whose source isn't known (an older loader's, or after a rollback) still runs as before\n        etag.delete()\n        assertTrue(RevengeUpdater.hasUsableBundle())",
    "// A missing source does not turn an unsigned bundle into a trusted release.\n        etag.delete()\n        assertFalse(RevengeUpdater.hasUsableBundle())")
custom_url_test.write_text(test_source)
