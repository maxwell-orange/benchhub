<p align="center"><a href="https://benchhub.wiki/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-en-dark.svg">
  <img alt="BenchHub · AI Evaluation Community" src="assets/cover-en.svg" width="100%">
</picture></a></p>

<p align="center"><a href="https://benchhub.wiki/"><img src="assets/site-en.svg" width="50%" alt="Visit the BenchHub website"></a><a href="https://maxwell-orange.github.io/Easy-Bench/"><img src="assets/learn-en.svg" width="50%" alt="AI evaluation tutorials in Chinese · Easy Bench"></a></p>

<p align="center">
  <a href="https://benchhub.wiki/explore" title="Explore benchmarks">Explore</a> ·
  <a href="https://benchhub.wiki/reports" title="Evaluation reports">Reports</a> ·
  <a href="https://benchhub.wiki/news/" title="Evaluation news">News</a> ·
  <a href="https://benchhub.wiki/compare" title="Compare models">Compare</a> ·
  <a href="https://github.com/maxwell-orange/benchhub/issues/new/choose" title="Submit a contribution">Submit</a> ·
  <a href="README.md" title="简体中文">中文</a>
</p>

<p align="center">
  <strong>2,746</strong>&nbsp;families · <strong>3,016</strong>&nbsp;reports · <strong>33,811</strong>&nbsp;scores<br>
  <sub><a href="https://benchhub.wiki/overview">Catalog snapshot · 25 Dec 2026</a></sub>
</p>

**Trace a score to its original table.** Compare models and check the benchmark version, tools and test conditions behind each score.

The evaluation site requires sign-in, confirmation that you are 18 or older and acceptance of the user agreement. You can read this repository and run the tools without a BenchHub account.

## Where to start

| Question | What to look for |
| --- | --- |
| [Where was a model tested?](https://benchhub.wiki/models) | Find its exact identifier and filter by capability. |
| [Can I compare these scores?](https://benchhub.wiki/compare) | Select models, filter for shared tables and check the settings. |
| [What did a vendor release?](https://benchhub.wiki/vendors) | Check recent releases and flagship models against vendor sources. |
| [Which leaderboards cover my task?](https://benchhub.wiki/leaderboards) | Browse by topic and follow the links to original leaderboards. |

New to evaluation? Try the [guided paper walkthrough](https://benchhub.wiki/reports/how-to-read) or the independent [Easy Bench tutorial ↗](https://maxwell-orange.github.io/Easy-Bench/).

## Can we compare 84% and 80%?

<p align="center"><a href="examples/score.json"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evidence-dark.svg">
  <img alt="Fictional example. Accuracy in Table 2, A 84% and B 80%." src="assets/evidence.svg" width="100%">
</picture></a></p>

In this **fictional example**, both models used the same test version and prompt setting, with no tools. The accuracy gap is **four percentage points**. If one model could search the web, record that difference before interpreting the gap.

[Inspect the example](examples/score.json) · [Check a score](docs/score-verification.md) · [Compare reports](docs/comparison-rules.md)

## Contribute evidence

A public source, an exact version and a table reference help reviewers reproduce your reading.

| Material | Include | Examples |
| --- | --- | --- |
| Benchmark or leaderboard | Official source, task and edition | [Benchmark](examples/benchmark.json) · [Leaderboard](examples/leaderboard.json) |
| Model or report | Full model ID, publication date and primary source | [Model](examples/model.json) · [Report](examples/report.json) |
| Score or correction | Table, row, column, metric, units and conditions | [Score](examples/score.json) · [Review process](docs/report-review.md) |

**[Choose a form](https://github.com/maxwell-orange/benchhub/issues/new/choose)** · [Submission requirements and examples](CONTRIBUTING.md) · [Fields](docs/submission.md) · [FAQ](docs/faq.md)

Public submissions require a GitHub account and are limited to people aged 18 or older. All ten forms are open. Submissions are public and reviewed manually before inclusion. Use [private contact](https://benchhub.wiki/contact) for account, privacy, rights or [security concerns](SECURITY.md). Keep personal details and saved-item files out of public issues.

### Check a file locally

From the repository root, run this command with Python 3.10 or later. The validator uses the standard library and works offline. Reviewers check the source and the evidence separately.

```sh
python tools/validate-submission.py examples/score.json
```

[Validator guide](tools/README.md) · [Score schema](schemas/score.schema.json)

## Methods and policies

- **Methods**　[Overview](docs/methodology.md) · [Benchmarks](docs/benchmark-inclusion.md) · [Models](docs/model-inclusion.md) · [Recent activity](docs/ranking-principles.md) · [Sources](docs/data-sources.md)
- **Policies**　[Policy center](https://benchhub.wiki/policies/) · [Terms](https://benchhub.wiki/terms) · [Privacy](https://benchhub.wiki/privacy) · [Contributions](https://benchhub.wiki/policies/community/) · [Conduct](CODE_OF_CONDUCT.md)
- **Rights**　The [Limited Use License v1.0](LICENSE_EN.md) applies to the specified community files to the extent owned. Third-party rights remain with their holders. [Notices](NOTICE.md) · [Data use](DATA-POLICY.md) · [Brand](TRADEMARK.md)
- **Updates**　[Site updates](https://benchhub.wiki/updates) · [Community changes](CHANGELOG.md) · [Roadmap](ROADMAP.md)

---

**maxwell** independently operates BenchHub primarily from Hong Kong for Chinese readers worldwide. Thanks to **Agnes** for supporting the project.

[Private contact](https://benchhub.wiki/contact) · Alternate email maxwellsyc@gmail.com
