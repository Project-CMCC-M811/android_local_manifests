<!-- source-language: zh-CN -->
[English](README.en.md) · [Project-CMCC-M811](https://github.com/Project-CMCC-M811)

# M811 · LineageOS 14.1 固定清单

**实验源码。LT7423 v1 样机出现严重温升，保持断电，请勿刷写。请先确认三个组件的固定提交均可取得。尚未验证完整联网同步。**

在空目录使用[平台清单](cm-14.1.xml)和[机型补充清单](m811-14.1.xml)，分别固定 557 个 Android 7.1.2 项目和 3 个 M811 组件。保留清单的复制、链接和 Git LFS 规则。目标为 `lineage_m811-userdebug`，附加配置为 `m811_p1d.config`。配套公开后的入口为 [14.1 状态](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/README.md)和[构建说明](https://github.com/Project-CMCC-M811/LineageOS/blob/main/versions/14.1/BUILD.md)。

## 单独准备主机工具

[主机工具清单](host-tools.json)固定 AOSP 的独立提交、文件树、179 个所需路径及内容摘要。不要让 Repo 另行检出 `prebuilts/tools`。先在平台目录之外准备符合清单的独立本地检出。以下命令在本清单仓根运行，变量为两个目录的绝对路径。首次复制时目的目录必须不存在。第二条命令只检查内容。

```bash
python3 -B scripts/host_tools.py "$PLATFORM" --source "$TOOLS_CHECKOUT"
python3 -B scripts/host_tools.py "$PLATFORM"
```

OpenAI Codex 编写[离线工具](scripts/host_tools.py)，适用 [Apache-2.0](LICENSE)。清单记录来源，第三方项目各自保留许可和声明。未随本仓分发主机工具、原厂输入或镜像。
