# 本地投稿校验 · Offline validator

使用 Python 3.10 或更高版本及自带标准库（[Python 许可](https://docs.python.org/3/license.html)），无需安装第三方包。保留仓库内 schemas、examples、tools、tests 的相对位置。在本仓库根目录运行以下命令。

```sh
python -B tools/validate-submission.py examples/score.json
python -B tools/validate-submission.py examples/report.json examples/model.json
python -B -m unittest discover -s tests -v
```

**投稿前检查**　首版投稿仅限年满 18 周岁者。仅在本人满足条件且愿确认时，才在文件名前依次加上 `--for-submission --confirm-18`。只给出第一项将以 2 退出，且不读投稿文件。缺少确认请停止投稿。普通格式检查供学习使用，无需确认。工具不核验实际年龄、不记录声明、不替代投稿入口的单独确认和人工复核。不要把年龄或证明写进 JSON。

只指定自己核对过的本机普通 .json 文件，每个至多 64 KiB。不要传入网络共享、映射盘或链接路径。脚本只读输入和五种配套定义，不访问网络、不下载引用、不改写文件、不调用网站。命令行参数依次编号。首个错误按文件与字段提示，仍继续检查其他文件。

| 退出码 | 含义 |
| --- | --- |
| 0 | 全部格式通过，仍需查证原始报告 |
| 1 | 内容、格式、重复或冲突错误 |
| 2 | 没有输入、投稿确认选项有误、读取失败或路径不符，优先于 1 |

使用 [2020-12](https://json-schema.org/draft/2020-12) 格式的[五类定义](../docs/submission.md)。脚本只实现这些固定定义需要的检查，额外检查来源位置是否只有标点或未知占位，并核对日期、数值表示范围、重复键、文本控制字符、网址结构与同批重复。它无法判断链接是否公开可达、是否夹有敏感信息、单位是否忠于原表或作者是否授权。不要运行投稿附带的脚本。

[有限使用许可](../LICENSE.md)第 4 条限投稿和改进所需的下载、本地运行、测试、必要调整与向本项目提交补丁。托管及其他分发请先核实书面授权。

Use Python 3.10+ with its standard library. Run from this repository with explicit local files up to 64 KiB each. No network requests or changes to inputs. Exit 0 means valid structure, 1 invalid content and 2 missing or unreadable input. Verify the original report separately. See [tool permissions under version 1.0](../LICENSE_EN.md).

Optional preflight · only submitters aged 18 or older who personally agree should put `--for-submission --confirm-18` before file names. A missing confirmation in this mode returns 2 before opening input. Ordinary study requires no declaration. This local check neither verifies nor records age. Confirm separately when submitting.
