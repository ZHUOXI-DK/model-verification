# Model Verification

**Zhuoxi Yu · v1.0.0 · Operations Research & Management Science**  
**[Download the plugin ZIP](downloads/Model-Verification-v1.0.0.zip)** · [中文说明](README.zh-CN.md) · [Quick start in Chinese and English](docs/Model-Verification-Quickstart.pdf)

An AI-assisted toolkit for checking mathematical arguments, quantitative code and simulation results. Give it equations, a baseline or a proposed fix. Ask where the first discrepancy occurs, how much it changes the result and which conclusions remain defensible.

## Start in ChatGPT

Use **Model-Verification-v1.0.0.zip**. The separate source archive contains this repository. Download the ZIP above or rebuild it from source.

1. Review the package. On ChatGPT web, open **Plugins → Add ZIP file**, where available, and choose the intact plugin ZIP.
2. Follow the import prompts. Open a new chat and select **Model Verification** from the plugin menu or type @ to find it.
3. Try the example below. No private data is needed. Imported copies are independent. Access and upload permissions depend on the account and workspace.

> Start at 8. Each step halves the value and then adds 2. The code uses x = (x + 2) / 2. Check the first two steps, report the first discrepancy and suggest the smallest correction without editing the original.

**Check your answer.** The target sequence is 6, 5. The implementation gives 5, 3.5. At step one it halves the increment as well. Use `x = x / 2 + 2`.

## Install from source in Codex

Extract the **source** archive. In its root directory, with a Codex CLI that supports plugins, run the following commands. Keep this folder available as the local source.

```sh
codex plugin marketplace add .
codex plugin add model-verification@model-verification-tools
codex plugin list --marketplace model-verification-tools --json
```

Open a new session, select the installed plugin and ask it to verify a model. The skill accepts Chinese and English prompts. Some internal method notes are written in Chinese.

## Research workflow

| Materials | Suggested request |
| --- | --- |
| Equations and assumptions | Derive the result independently. Include boundary cases and try to disprove the claim. |
| Code and model description | Trace three steps by hand. Separate specification choices from implementation errors. |
| Two versions | Reproduce the original defect and compare unaffected outputs on identical inputs. |
| Stochastic simulation | Check the unit of replication and the uncertainty of policy differences before a sensitivity analysis. |

For each finding, request the expected result, actual result, assumptions, tolerance, effect on the decision and a reproducible example. Ask which checks actually ran. Numerical agreement applies to the cases checked. Real-world validation requires separate evidence.

## Reproduce the release

Use a Python environment with NumPy for the optional numerical checks. The builder itself uses the standard library. From the source root run the following commands.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python build.py
```

The builder writes the plugin archive to `dist/` and prints its SHA-256 digest. The tests use synthetic inputs. In [verification.py](plugins/model-verification/skills/model-verification/scripts/verification.py), `compare` compares aligned dense arrays, `paired_mean` estimates the mean difference on independent pairs, and `paired_jackknife` estimates uncertainty for a smooth scalar contrast. Check unique IDs before constructing mappings. Both paired estimators use candidate minus baseline.

## Scope and attribution

This package contains a skill, numerical helpers and documentation. It requires no external app connections. Review any code and share only authorised materials. Runtime capabilities and data-handling policies depend on the host. Cite with [CITATION.cff](CITATION.cff). This project is distributed under the [MIT License](LICENSE). Please retain the copyright and permission notices in copies or substantial portions of the software. If you use it in a paper, a citation is appreciated.

[Plugin import](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Package structure](https://developers.openai.com/plugins/build/plugins) · [Sargent (2013), Verification and validation of simulation models](https://doi.org/10.1057/jos.2012.20)
