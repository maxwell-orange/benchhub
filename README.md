<p align="center"><a href="https://benchhub.wiki/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-zh-dark.svg">
  <img alt="BenchHub · AI 评测中文社区" src="assets/cover-zh.svg" width="100%">
</picture></a></p>

<table align="center">
  <tr>
    <td align="center" width="50%"><a href="https://benchhub.wiki/"><strong>进入官网 ↗</strong></a><br><sub>BenchHub · 查基准、比成绩</sub></td>
    <td align="center" width="50%"><a href="https://maxwell-orange.github.io/Easy-Bench/"><strong>AI 评测教学 ↗</strong></a><br><sub>Easy Bench · 从零学评测</sub></td>
  </tr>
</table>

<p align="center">
  <a href="https://benchhub.wiki/explore"><strong>基准检索</strong></a> ·
  <a href="https://benchhub.wiki/reports">评测报告</a> ·
  <a href="https://benchhub.wiki/news/">评测资讯</a> ·
  <a href="https://benchhub.wiki/compare">模型对比</a> ·
  <a href="https://github.com/maxwell-orange/benchhub/issues/new/choose"><strong>我要投稿</strong></a> ·
  <a href="README_EN.md">English</a>
</p>

**读懂一项评测，先找到分数所在的那张表。** BenchHub 帮你查找基准、对照不同模型的成绩，再回到原始报告核对版本、工具和测试条件。

> 2026 年 12 月 25 日的[收录快照](https://benchhub.wiki/overview)　 **2,746** 个基准系列 · **[3,016 份评测报告](https://benchhub.wiki/reports)** · **33,811** 条成绩

官网评测内容需登录、确认年满 18 岁并接受用户协议。在这里阅读方法、查看示例和运行校验工具，无需 BenchHub 账号。

## 你想查什么？

| 从这里开始 | 下一步 |
| --- | --- |
| [这款模型测过哪些题？](https://benchhub.wiki/models) | 输入完整型号，按能力筛选，打开对应基准查看原表。 |
| [哪两个分数可以直接比较？](https://benchhub.wiki/compare) | 选择型号，筛选同表结果，点分数查看原始条件。 |
| [厂商刚发布了什么？](https://benchhub.wiki/vendors) | 分开查看近期型号和官方旗舰，从定位依据回到厂商原文。 |
| [还能去哪里看榜单？](https://benchhub.wiki/leaderboards) | 按方向浏览榜单，打开外部原站或关联的站内基准。 |

第一次读评测？从[原文对照教学](https://benchhub.wiki/reports/how-to-read)开始，或阅读独立教程 [Easy Bench ↗](https://maxwell-orange.github.io/Easy-Bench/)。

## 84% 和 80%，能直接比较吗？

<p align="center"><a href="examples/score.json"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evidence-dark.svg">
  <img alt="虚构示例，同表同条件下，模型 A 准确率 84%，模型 B 为 80%。" src="assets/evidence.svg" width="100%">
</picture></a></p>

这是一组**虚构成绩**。两个模型使用同一版题集、相同提示方式，都没有调用工具。原表给出的准确率相差 **4 个百分点**。如果其中一个模型允许搜索，就需要把工具设置单独标明，读者才能判断两次测试是否可比。

[查看这条示例的字段](examples/score.json) · [如何核对分数](docs/score-verification.md) · [多报告比较规则](docs/comparison-rules.md)

## 一起完善评测资料

发现一项遗漏，或想纠正一个分数？一份公开原文、一个明确版本和具体的表号，往往比一整张截图更方便核实。

| 我想提供 | 建议附上 | 查看示例 |
| --- | --- | --- |
| 新基准或榜单 | 官方入口、任务和版本 | [基准](examples/benchmark.json) · [榜单](examples/leaderboard.json) |
| 模型或报告 | 完整型号、发布日期和原文 | [模型](examples/model.json) · [报告](examples/report.json) |
| 成绩或纠错 | 表号、行列、指标、单位和测试条件 | [成绩](examples/score.json) · [复核流程](docs/report-review.md) |

**[选择投稿表单](https://github.com/maxwell-orange/benchhub/issues/new/choose)** · [十类投稿要求与示例](CONTRIBUTING.md) · [字段规范](docs/submission.md) · [常见问题](docs/faq.md)

公开投稿限年满 18 周岁者，需登录 GitHub。十类表单均已开放。内容公开，收录前由维护者人工核实。账号、隐私、授权或[安全问题](SECURITY.md)请用[私密联系](https://benchhub.wiki/contact)，请勿在 Issue 中上传个人资料或收藏文件。

### 本地校验

在仓库根目录用 Python 3.10 或更新版本运行以下命令。校验器只用标准库，在本机检查示例字段。证据与来源仍需人工复核。

```sh
python tools/validate-submission.py examples/score.json
```

[校验器说明](tools/README.md) · [成绩字段定义](schemas/score.schema.json)

## 方法与规则

- **收录方法**　[方法总览](docs/methodology.md) · [基准版本](docs/benchmark-inclusion.md) · [型号与重点](docs/model-inclusion.md) · [近期热门](docs/ranking-principles.md) · [资料来源](docs/data-sources.md)
- **使用规则**　[政策中心](https://benchhub.wiki/policies/) · [用户协议](https://benchhub.wiki/terms) · [隐私政策](https://benchhub.wiki/privacy) · [社区贡献规则](https://benchhub.wiki/policies/community/) · [行为准则](CODE_OF_CONDUCT.md)
- **版权与品牌**　[有限使用许可 1.0](LICENSE.md)适用于指定社区版本的自有部分。第三方材料各依原许可。[来源说明](NOTICE.md) · [数据使用](DATA-POLICY.md) · [品牌规范](TRADEMARK.md)
- **项目进展**　[网站维护记录](https://benchhub.wiki/updates) · [社区变更](CHANGELOG.md) · [后续方向](ROADMAP.md)

---

BenchHub 由 **maxwell** 个人独立运营，主要在香港管理，面向全球中文读者。感谢 **Agnes** 的支持。

[私密联系](https://benchhub.wiki/contact) · 备用邮箱 maxwellsyc@gmail.com
