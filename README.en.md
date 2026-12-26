<!-- source-language: zh-CN -->
[简体中文](README.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 · LineageOS 14.1 pinned manifests

**Local rehearsal. Severe heat on LT7423 v1. Do not flash. The three M811 repositories are unpublished and cannot be synced online yet.**

The [platform manifest](cm-14.1.xml) pins 557 Android 7.1.2 projects. The [supplement](m811-14.1.xml) pins the device, kernel, extractor and AOSP host tools. Use both XML files together. Apply the supplement only in a fresh workspace to avoid overwriting a manually populated `prebuilts/tools`. The SHA-256 of sorted sha256sum output for its 179 files should be `4f35a5462ca62d1df86a4bbf212b4847b7fa747e9e4afa910f56be8d12348962`.

See `LineageOS/versions/14.1` for product status and `vendor/cmcc/m811/README.en.md` for local inputs. The target is `lineage_m811-userdebug`. A full build remains unverified. No installation package is available. OpenAI Codex assembled the manifests from LineageOS, AOSP and project sources. Each component retains its license.
