<!-- source-language: zh-CN -->
[English](README.en.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 · LineageOS 14.1 固定清单

**本地演练。LT7423 v1 出现严重温升，请勿刷写。三个 M811 组件尚未发布，不能直接联网同步。**

[平台清单](cm-14.1.xml)固定 557 个 Android 7.1.2 项目。[补充清单](m811-14.1.xml)固定机型、内核、提取工具及 AOSP 主机工具。两份 XML 必须配套使用。仅在全新工作区使用补充清单，避免覆盖手工准备的 `prebuilts/tools`。该路径的 179 个文件按排序后的 sha256sum 输出计算 SHA-256 应为 `4f35a5462ca62d1df86a4bbf212b4847b7fa747e9e4afa910f56be8d12348962`。

对应产品目录为 `LineageOS/versions/14.1`。先阅读 `vendor/cmcc/m811/README.md` 了解本机输入。目标为 `lineage_m811-userdebug`。未完成全量构建，暂无安装包。OpenAI Codex 整理清单。平台源自 LineageOS 和 AOSP，各组件保留原许可。
