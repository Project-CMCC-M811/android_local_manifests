<!-- source-language: zh-CN -->
[简体中文](README.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 · LineageOS 14.1 pinned manifests

**Experimental sources. Severe heat on an LT7423 v1 unit. Keep it powered off. Do not flash. Check availability of all three pinned components first. A complete online sync remains unverified.**

Use the [platform manifest](cm-14.1.xml) and [device overlay](m811-14.1.xml) in a fresh workspace. They pin 557 Android 7.1.2 projects and three M811 components. Preserve copy, link and Git LFS rules. The target is `lineage_m811-userdebug` with the `m811_p1d.config` fragment. Planned links for the coordinated release include [14.1 status](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.en.md) and [build notes](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.en.md).

## Prepare host tools separately

The [host tool manifest](host-tools.json) pins a separate AOSP revision, tree, 179 required paths and content digest. Keep `prebuilts/tools` outside Repo management. Prepare the matching checkout outside the platform. Run the following commands from this manifest repository, using absolute paths for both variables. Initial staging requires a new destination. The second command only verifies content.

```bash
python3 -B scripts/host_tools.py "$PLATFORM" --source "$TOOLS_CHECKOUT"
python3 -B scripts/host_tools.py "$PLATFORM"
```

OpenAI Codex wrote the [offline helper](scripts/host_tools.py) under [Apache-2.0](LICENSE). These manifests record provenance. Third-party licenses and notices remain in effect. No host binaries, stock inputs or images are distributed here.
