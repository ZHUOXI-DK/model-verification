# Model Verification

**Zhuoxi Yu · v1.0.0**  
An AI-assisted verification toolkit for mathematical modelling and simulation research.

## 中文

在支持导入插件的 ChatGPT 网页版打开 **Plugins → Add ZIP file**。选择完整的 `Model-Verification-v1.0.0.zip`。请先查看包内文件，按页面提示确认。若没有该入口，请先确认账户与工作空间权限。安装后新建对话，从输入框的插件菜单选择 **Model Verification**，或输入 @ 并选择同名插件。导入的是独立副本。

> 初值 x₀ = 8，每一步先减半，再加 2。程序写成 x = (x + 2) / 2。请核验前两步，指出第一次偏差，并给出最小修正。只审查，不改源文件。

手算应得到 6、5。程序得到 5、3.5。两者第一步已经不同。修正为 `x = x / 2 + 2`。这个例子不需要上传私人材料。

核验真实研究时，提供有权共享的方程、参数域、代码和预期结果。说明最关心的判断。要求区分已运行、手算和未核验部分。结论只覆盖实际检查的条件。现实有效性需要另行提供证据。

## English

On ChatGPT web, where available, open **Plugins → Add ZIP file**. Select the original `Model-Verification-v1.0.0.zip` archive. Review the files and follow the prompts. Access varies by account and workspace. In a new chat, choose **Model Verification** from the plugin menu or type @ and select it. The imported plugin is an independent copy.

> Start with x₀ = 8. Each step halves the current value, then adds 2. The implementation uses x = (x + 2) / 2. Check two steps, identify the first discrepancy and propose the smallest correction. Leave the source unchanged.

The specification gives 6 and 5. The implementation gives 5 and 3.5. The first step already differs. The correction is `x = x / 2 + 2`. This example needs no private files.

For research use, share only authorised equations, parameter domains, code and expected results. State your decision of interest. Ask which checks were executed, derived by hand or left unverified. Results apply to the conditions checked. Real-world validation needs separate evidence.

## Resources / 资料

The optional Python routines require NumPy and a Python runtime. The package includes no accounts, network services or automated hooks. / 可选计算函数需要 Python 和 NumPy。包内没有账户、外部服务或自动执行钩子。

[Plugin import / 插件导入](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Package format / 包结构](https://developers.openai.com/plugins/build/plugins)

## Licence / 许可证

Copyright (c) 2026 Zhuoxi Yu · [MIT License](LICENSE)
