# Model Verification · 数学建模与仿真核验

**Zhuoxi Yu · v1.0.0 · 运筹学与管理科学**  
**[下载插件安装包](downloads/Model-Verification-v1.0.0.zip)** · [English](README.md) · [中英文快速指南](docs/Model-Verification-Quickstart.pdf)

用一组可复查的证据回答三个问题。第一处偏差在哪里？这处偏差会改变哪些结果？目前可以用模型回答哪些研究问题？

## 在 ChatGPT 里使用

1. 先查看安装包里的文件。若网页版提供 **Plugins → Add ZIP file**，选择完整的 **Model-Verification-v1.0.0.zip**。源码目录下的 downloads 文件夹内也有可直接导入的安装包。
2. 按页面提示完成导入。新建对话，打开插件菜单，或输入 @ 选择 **Model Verification**。
3. 试用下面的例子。账户和工作空间权限会影响导入选项。导入的副本不会自动接收作者的更新。

> 初值为 8，每一步先减半，再加 2。程序写成 x = (x + 2) / 2。请独立核验前两步，指出第一次偏差，给出最小修正，保留原文件。

**自查答案**　按规则依次得到 6、5，按代码得到 5、3.5。第一步就有偏差，因为增量也被除以 2。应改为 `x = x / 2 + 2`。

## 在 Codex 里安装

解压源码包，进入含有 build.py 的根目录。用支持插件的 Codex CLI 依次运行以下命令，之后保留该目录作为本地来源。

```sh
codex plugin marketplace add .
codex plugin add model-verification@model-verification-tools
codex plugin list --marketplace model-verification-tools --json
```

新建会话并选中插件。可直接用中文或英文说明研究问题。

## 研究场景

| 已有材料 | 可以尝试的指令 |
| --- | --- |
| 方程与假设 | 独立推导结论，在合法参数域内寻找反例，特别检查等号和端点。 |
| 论文说明与程序 | 手算三期，追踪首次偏差。把实现错误与建模选择分开。 |
| 修改前后两版代码 | 复现原错误，验证修复，检查应当保持不变的输出。 |
| 仿真结果 | 核对独立重复单位和政策差值的估计误差，判断能否开始敏感性分析。 |

建议要求逐项给出预期、实测、误差、判据和证据位置，并标明哪些检查真实运行过。测试结果只适用于受测条件。模型在现实中的适用性需要额外证据。

## 测试与构建

数值辅助函数需要 Python 和 NumPy。构建安装包仅需 Python 标准库。在源码根目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python build.py
```

安装包会写入 `dist/`，同时打印 SHA-256 校验值。测试只用合成数据。数值工具提供逐项比较、配对均差和光滑统计量的配对 jackknife 标准误。配对前应确认编号唯一、外生冲击对应，差值方向为候选减基准。

## 材料与署名

插件不依赖外部应用。请先检查代码，只提交有权分享的资料，并遵守所在平台与研究机构的数据处理要求。引用方式见 [CITATION.cff](CITATION.cff)。本项目采用 [MIT 许可证](LICENSE)。分发软件副本或实质性部分时，请保留版权及许可声明。若用于论文研究，欢迎引用。

[插件导入](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [打包规范](https://developers.openai.com/plugins/build/plugins) · [Sargent (2013) 的仿真核验与有效性框架](https://doi.org/10.1057/jos.2012.20)
