<p align="center"><a href="https://benchhub.wiki/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-en-dark.svg">
  <img alt="BenchHub · AI Evaluation Community" src="assets/cover-en.svg" width="100%">
</picture></a></p>

<h3 align="center">
  <a href="https://benchhub.wiki/">Website&nbsp;↗︎</a>&nbsp; · &nbsp;<a href="https://maxwell-orange.github.io/Easy-Bench/">AI&nbsp;Eval&nbsp;Guide&nbsp;↗︎</a>
</h3>

<p align="center">Compare scores. Verify sources. · <a href="README.md">中文</a></p>

<p align="center">
  <a href="https://www.bilibili.com/video/BV1hCSJzEErV/" title="Watch on Bilibili — Why does every model rank first? How I built BenchHub to trace scores back to their original tables"><strong>▶︎&nbsp;Why is every model #1?</strong></a>&nbsp; <sub>Chinese · 03:57</sub>
</p>

<!-- benchhub:stats:start -->
<div align="center">
  <table>
    <tr>
      <td align="center" width="280"><h3>2,857</h3>Benchmark<br>families<br><br></td>
      <td align="center" width="280"><h3>6,038</h3>Report<br>records<br><br></td>
      <td align="center" width="280"><h3>123,828</h3>Model<br>scores<br><br></td>
    </tr>
  </table>
  <p><sub><a href="https://benchhub.wiki/overview">Catalog snapshot</a> · 28 Dec 2026 · 2,900 source URLs</sub></p>
</div>
<!-- benchhub:stats:end -->

<p align="center">
  <a href="https://benchhub.wiki/explore">Benchmarks</a> ·
  <a href="https://benchhub.wiki/reports">Reports</a> ·
  <a href="https://benchhub.wiki/news/">News</a> ·
  <a href="https://benchhub.wiki/compare">Compare</a>
</p>

## Where to start

- **[Look up a model](https://benchhub.wiki/models)** by its exact ID.
- **[Compare models](https://benchhub.wiki/compare)** in one table and check the test settings.
- **[Check model releases](https://benchhub.wiki/vendors)** and find each vendor’s flagship.
- **[Browse leaderboards](https://benchhub.wiki/leaderboards)** by task and open the original rankings.

New to evaluation? Start with [Easy Bench tutorials in Chinese](https://maxwell-orange.github.io/Easy-Bench/) or [read a paper with our guide](https://benchhub.wiki/reports/how-to-read).

> You can read this repository and run its tools without an account. Access to evaluations on the website requires sign-in, confirmation that you are 18 or older and acceptance of the user agreement.

## Can we compare 84% and 80%?

These **fictional scores** come from Table 2 of the same report. Both models took the v1 test with zero-shot prompts and no tools.

| Model A | Model B | Gap |
| :---: | :---: | :---: |
| **84%** | **80%** | 4 pp |

Model A’s accuracy is **four percentage points** higher under these conditions. If only A could search the web, record that difference before interpreting the gap.

[Inspect the example](examples/score.json) · [Check a score](docs/score-verification.md) · [Compare reports](docs/comparison-rules.md)

## Contribute evidence

**[Choose a form ↗︎](https://github.com/maxwell-orange/benchhub/issues/new/choose)** · [Guidelines](CONTRIBUTING.md) · [Fields](docs/submission.md) · [FAQ](docs/faq.md)

- **[Benchmark](examples/benchmark.json) or [leaderboard](examples/leaderboard.json)** — Include the official source, task and edition.
- **[Model](examples/model.json) or [report](examples/report.json)** — Give the full model ID, publication date and primary source.
- **[Score](examples/score.json) or correction** — Include the table, row, column, metric, units and test conditions for [review](docs/report-review.md).

All ten forms are open. Public submissions require a GitHub account and are limited to people aged 18 or older. Maintainers review submissions before inclusion.

Use [private contact](https://benchhub.wiki/contact) for account, privacy, rights or [security concerns](SECURITY.md). Keep personal details and saved-item files out of public issues.

### Check a file locally

From the repository root, run this command with Python 3.10 or later. The validator uses the standard library and works offline. Reviewers check the source and the evidence separately.

`python tools/validate-submission.py examples/score.json`

[Validator guide](tools/README.md) · [Score schema](schemas/score.schema.json)

## Methods and policies

- **Methods**　[Overview](docs/methodology.md) · [Benchmarks](docs/benchmark-inclusion.md) · [Models](docs/model-inclusion.md) · [Recent activity](docs/ranking-principles.md) · [Sources](docs/data-sources.md)
- **Policies**　[Policy center](https://benchhub.wiki/policies/) · [Terms](https://benchhub.wiki/terms) · [Privacy](https://benchhub.wiki/privacy) · [Contributions](https://benchhub.wiki/policies/community/) · [Conduct](CODE_OF_CONDUCT.md)
- **Rights**　The [Limited Use License v1.0](LICENSE_EN.md) applies to the specified community files to the extent owned. Third-party rights remain with their holders. [Notices](NOTICE.md) · [Data use](DATA-POLICY.md) · [Brand](TRADEMARK.md)
- **Updates**　[Site updates](https://benchhub.wiki/updates) · [Community changes](CHANGELOG.md) · [Roadmap](ROADMAP.md)

---

**maxwell** independently operates BenchHub primarily from Hong Kong for Chinese readers worldwide. Thanks to **Agnes** for supporting the project.

[Private contact](https://benchhub.wiki/contact) · Alternate email maxwellsyc@gmail.com
