<p align="center"><a href="https://benchhub.wiki/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-zh-dark.svg">
  <img alt="BenchHub · AI 评测中文社区" src="assets/cover-zh.svg" width="100%">
</picture></a></p>

<h3 align="center">
  <a href="https://benchhub.wiki/">进入官网&nbsp;↗︎</a>&nbsp; · &nbsp;<a href="https://maxwell-orange.github.io/Easy-Bench/">AI&nbsp;评测教学&nbsp;↗︎</a>
</h3>

<p align="center">查基准，读报告，追溯分数&ensp;·&ensp;<a href="README_EN.md">English</a></p>

<p align="center">
  <a href="https://www.bilibili.com/video/BV1hCSJzEErV/" title="大模型怎么个个都排第一？我做了个能查回原表的网站"><strong>▶︎&nbsp;大模型怎么个个都排第一？</strong></a>&nbsp; <sub>B&nbsp;站 · 03:57</sub>
</p>

<!-- benchhub:stats:start -->
<div align="center">
  <table>
    <tr>
      <td align="center" width="280"><h2>2,857</h2>基准系列<br><br></td>
      <td align="center" width="280"><h2>6,038</h2>报告记录<br><br></td>
      <td align="center" width="280"><h2>123,828</h2>模型成绩<br><br></td>
    </tr>
  </table>
  <p><sub><a href="https://benchhub.wiki/overview">收录快照</a> · 2026 年 12 月 28 日 · 2,900 个来源链接</sub></p>
</div>
<!-- benchhub:stats:end -->

<p align="center">
  <a href="https://benchhub.wiki/explore">基准</a> ·
  <a href="https://benchhub.wiki/reports">报告</a> ·
  <a href="https://benchhub.wiki/news/">资讯</a> ·
  <a href="https://benchhub.wiki/compare">对比</a> ·
  <a href="https://github.com/maxwell-orange/benchhub/issues/new/choose">投稿</a>
</p>

## 从哪里开始？

- **[模型检索](https://benchhub.wiki/models)**　按完整型号查评测和成绩。
- **[模型对比](https://benchhub.wiki/compare)**　筛选同表成绩，核对测试条件。
- **[厂商模型榜](https://benchhub.wiki/vendors)**　对照最新型号和官方旗舰。
- **[榜单导航](https://benchhub.wiki/leaderboards)**　按评测方向找到原始榜单。

第一次读评测？从 [Easy Bench](https://maxwell-orange.github.io/Easy-Bench/) 入门，或跟着[原文对照教学](https://benchhub.wiki/reports/how-to-read)读一篇报告。

> 阅读本仓库、运行校验工具无需账号。访问官网评测内容需登录、确认年满 18 岁并接受用户协议。

## 84% 和 80%，能直接比较吗？

这组**虚构成绩**来自同一份报告的表 2。两个模型使用同一版题集和零样本提示，都没有调用工具。

| 模型 A | 模型 B | 准确率差距 |
| :---: | :---: | :---: |
| **84%** | **80%** | 4 个百分点 |

在相同条件下，可以直接比较准确率。如果只有 A 能联网搜索，就需要注明工具差异，并重新判断两次测试是否可比。

[查看成绩示例](examples/score.json) · [如何核对分数](docs/score-verification.md) · [多报告比较规则](docs/comparison-rules.md)

## 一起完善评测资料

**[选择投稿表单 ↗︎](https://github.com/maxwell-orange/benchhub/issues/new/choose)** · [投稿说明](CONTRIBUTING.md) · [字段](docs/submission.md) · [常见问题](docs/faq.md)

- **[基准](examples/benchmark.json)或[榜单](examples/leaderboard.json)**　附上官方入口、评测任务和版本。
- **[模型](examples/model.json)或[报告](examples/report.json)**　写明完整型号、发布日期和原文链接。
- **[成绩](examples/score.json)或纠错**　标注表号、行列、指标、单位和测试条件，方便维护者[复核](docs/report-review.md)。

十类投稿均已开放。投稿须年满 18 岁并登录 GitHub。内容公开，维护者会在收录前人工核实。

账号、隐私、授权或[安全问题](SECURITY.md)请用[私密联系](https://benchhub.wiki/contact)。请勿在公开 Issue 中上传个人资料或收藏文件。

### 本地校验

在仓库根目录用 Python 3.10 或更新版本运行以下命令。校验器只用标准库，在本机检查示例字段。证据与来源仍需人工复核。

`python tools/validate-submission.py examples/score.json`

[校验器说明](tools/README.md) · [成绩字段定义](schemas/score.schema.json)

## 方法与规则

- **收录方法**　[方法总览](docs/methodology.md) · [基准版本](docs/benchmark-inclusion.md) · [型号与重点](docs/model-inclusion.md) · [近期热门](docs/ranking-principles.md) · [资料来源](docs/data-sources.md)
- **使用规则**　[政策中心](https://benchhub.wiki/policies/) · [用户协议](https://benchhub.wiki/terms) · [隐私政策](https://benchhub.wiki/privacy) · [社区贡献规则](https://benchhub.wiki/policies/community/) · [行为准则](CODE_OF_CONDUCT.md)
- **版权与品牌**　[有限使用许可 1.0](LICENSE.md)适用于指定社区版本的自有部分。第三方材料各依原许可。[来源说明](NOTICE.md) · [数据使用](DATA-POLICY.md) · [品牌规范](TRADEMARK.md)
- **项目进展**　[网站维护记录](https://benchhub.wiki/updates) · [社区变更](CHANGELOG.md) · [后续方向](ROADMAP.md)

---

BenchHub 由 **maxwell** 个人独立运营，主要在香港管理，面向全球中文读者。感谢 **Agnes** 的支持。

[私密联系](https://benchhub.wiki/contact) · 备用邮箱 maxwellsyc@gmail.com
