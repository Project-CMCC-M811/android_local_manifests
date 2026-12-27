<!-- source-language: zh-CN -->
[English](README.en.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811) · [14.1 状态](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.md) · [构建说明](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.md)

# CMCC M811 · 源码清单

**实验源码。LT7423 V1 样机严重发热，暂停上电，请勿刷写。**

## LineageOS 14.1 · Android 7.1.2

先查看[产品版本记录](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/sources.json)中的 `revision`，将本仓切换到对应提交，再按下表准备全新的平台目录。默认分支可能包含后续文档或源码调整。

| 文件 | 用途 |
|---|---|
| [cm-14.1.xml](cm-14.1.xml) | 固定 557 个平台项目，保留复制、链接和 Git LFS 规则。 |
| [m811-14.1.xml](m811-14.1.xml) | 指定机型、内核与 Vendor 仓的路径、分支和提交。 |
| [host-tools.json](host-tools.json) | 记录独立 AOSP 工具仓的提交、文件树、179 个路径及内容摘要。 |

三项设备组件均可匿名下载。完整平台联网同步尚未验证。

## 单独准备主机工具

不要让 Repo 另行检出 `prebuilts/tools`。在本仓根目录运行以下命令。`PLATFORM` 为平台根目录，`TOOLS_CHECKOUT` 为平台外的独立工具仓，均使用绝对路径。首次复制时目标路径必须不存在。第二条命令可单独运行以复核内容。

```bash
python3 -B scripts/host_tools.py "$PLATFORM" --source "$TOOLS_CHECKOUT"
python3 -B scripts/host_tools.py "$PLATFORM"
```

OpenAI Codex 编写[离线工具](scripts/host_tools.py)，适用 [Apache-2.0](LICENSE)。第三方项目各自保留许可和声明。本仓不分发主机工具、原厂输入或镜像。
