<!-- source-language: zh-CN -->
[简体中文](README.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811) · [14.1 status](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.en.md) · [Build notes](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.en.md)

# CMCC M811 · Source manifests

**Experimental sources. Severe heat on an LT7423 V1 unit has halted powered tests. Do not flash.**

## LineageOS 14.1 · Android 7.1.2

Check out the `revision` listed in the [product record](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/sources.json) in this repository before preparing a fresh platform directory. The default branch can include later documentation or source changes.

| File | Purpose |
|---|---|
| [cm-14.1.xml](cm-14.1.xml) | Pins 557 platform projects. Preserve copy, link and Git LFS rules. |
| [m811-14.1.xml](m811-14.1.xml) | Specifies paths, branches and commits for the device, kernel and vendor repositories. |
| [host-tools.json](host-tools.json) | Records a separate AOSP tools revision, tree, 179 paths and content digest. |

All three device components can be cloned anonymously. A complete online platform sync is unverified.

## Prepare host tools separately

Keep `prebuilts/tools` outside Repo management. Run these commands from this repository’s root. Set `PLATFORM` to the platform root and `TOOLS_CHECKOUT` to the separate tools checkout outside it. Use absolute paths. The destination must be new for the initial copy. Run the second command alone to recheck content.

```bash
python3 -B scripts/host_tools.py "$PLATFORM" --source "$TOOLS_CHECKOUT"
python3 -B scripts/host_tools.py "$PLATFORM"
```

OpenAI Codex wrote the [offline helper](scripts/host_tools.py) under [Apache-2.0](LICENSE). Third-party projects retain their licenses and notices. This repository distributes no host tools, stock inputs or images.
