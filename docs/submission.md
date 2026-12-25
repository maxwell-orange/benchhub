# 投稿字段 1.0 · Submission format

**适用范围**　可选的离线准备格式。最近复核于 2026-12-25。[十类投稿表单](https://github.com/maxwell-orange/benchhub/issues/new/choose)可直接用中英文填写，无需上传 JSON。按[贡献规则](../CONTRIBUTING.md)只提供公开且必要的材料。

仅限年满 18 周岁并单独确认者投稿。年龄确认留在投稿入口，JSON 中不填年龄、生日、证件或账号。

## 十类材料清单 · What to prepare

示例均为虚构。仅限年满 18 周岁且有权公开相关材料者投稿。请勿提交私人材料。

All [ten forms](https://github.com/maxwell-orange/benchhub/issues/new/choose) are open. Examples are fictional. Contributors must be 18 or older and have permission to share.

### Benchmark

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=new-benchmark.yml)

**推荐基准**　基准名称、版本、测什么、原始链接及访问条件。

Name, version, task, original URL and access conditions.

[查看示例 · Example](../examples/benchmark.json)

### Model

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=new-model.yml)

**推荐模型**　厂商、官方型号、发布日期和官方来源。注明具体快照或预览版，日期不确定时说明原因。

Provider, official model ID, release date and source. Identify the snapshot or preview and flag uncertain dates.

[查看示例 · Example](../examples/model.json)

### Report

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=new-report.yml)

**推荐报告**　标题、发布方、原始链接和表号或章节。修订版请标明版本。

Title, publisher, original URL and table or section. Identify the revision.

[查看示例 · Example](../examples/report.json)

### Score

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=new-score.yml)

**补充成绩**　基准及版本、准确型号、指标、数值、单位和优劣方向。写明原表行列、来源链接和评测设置。分开记录不同条件，保留零分。

Benchmark and version, model, metric, value, unit and direction. Include the URL, table cell and settings. Keep zero and separate different conditions.

[查看示例 · Example](../examples/score.json)

### Leaderboard

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=new-leaderboard.yml)

**推荐榜单**　榜单名称、维护机构、原始网址、覆盖范围和计分规则。可补充更新频率。

Name, organizer, original URL, scope and scoring rules. Include update frequency if known.

[查看示例 · Example](../examples/leaderboard.json)

### News tip

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=new-news.yml)

**推荐资讯**　给出标题、首发链接、发生了什么，以及它与评测的关系。只概述可核实的事实。

Title, primary URL, event and relevance to evaluation. Summarize verifiable facts in your own words.

### Correction

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=data-correction.yml)

**提交纠错**　注明公开依据、版本、错误位置和修改建议。例如，原表按比例记录 0.84，页面误写为 0.84%，应显示 84%。

Give a public reference, version, location and proposed change. For example, a ratio of 0.84 displays as 84%.

### Broken link

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=broken-link.yml)

**链接失效**　记录去掉私人参数的路径、发现时间和时区、实际现象。请区分登录提示、页面迁移、地区限制和链接失效。

Clean path, time with zone and observed behavior. Distinguish a sign-in prompt, move or regional limit from a dead link.

### Bug report

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=bug-report.yml)

**反馈故障**　说明页面、复现步骤、预期和实际结果、设备及浏览器。遇到账号或安全问题，请用私密联系。

Page, steps, expected and actual results, device and browser. Report account or security concerns privately.

### Feature

[填写表单 / Open form](https://github.com/maxwell-orange/benchhub/issues/new?template=feature-request.yml)

**功能建议**　说明使用场景、遇到的困难和期望的结果。例如，希望在对比页按评测条件筛选。

Describe the task, obstacle and desired outcome. For example, filter comparisons by evaluation settings.

[返回分类 · All categories](../CONTRIBUTING.md) · [私密联系 · Private contact](https://benchhub.wiki/contact)

## 离线格式 · Offline format

一个 UTF-8 JSON 文件写一条对象记录。每类均需 `schema_version` 为字符串 `"1.0"`、`kind` 为对应小写类型、`source_url` 为无账号、端口、查询串或片段的公开 HTTPS 原始链接。路径按 URL 编码，不能包含临时令牌。若证据只能通过带参数链接定位，请先去敏，再使用表单。可选布尔值 `synthetic` 标记虚构示例。不要把下列样例当成真实线索提交。

## 五种记录

- **benchmark**　[定义](../schemas/benchmark.schema.json) · [示例](../examples/benchmark.json)。必填 name、version、purpose。可补 publisher 和 access（open / application / restricted / unknown）。
- **model**　[定义](../schemas/model.schema.json) · [示例](../examples/model.json)。必填 vendor、model 和 released。日期按 YYYY-MM-DD，待核实时填 null 并给 release_note。availability 可为 public / preview / restricted / unknown。
- **report**　[定义](../schemas/report.schema.json) · [示例](../examples/report.json)。必填 title、publisher（作者署名或机构）、version 和 source_location（表号或章节）。
- **score**　[定义](../schemas/score.schema.json) · [示例](../examples/score.json)。必填 benchmark、benchmark_version、model、metric、value、unit、direction、source_location、evaluation_setting、tools_enabled、reasoning_budget。给出表号行列、条件与快照。工具状态为 true、false 或 null，预算为文字或 null。null 表示未知。
- **leaderboard**　[定义](../schemas/leaderboard.schema.json) · [示例](../examples/leaderboard.json)。必填 name、organizer、scope、protocol 及 observed（观察日期 YYYY-MM-DD）。

## 数值与重复

方向 higher 或 lower。value 用有限 JSON 数字，保留真实 0。percent 为 0 至 100，ratio 为 0 至 1，points10 为 0 至 10，seconds 与 milliseconds 非负。elo 和 signed_points 可带符号，无统一百分制上限。未报告或未纳入请走纠错。单行文本不得为空，不认识的字段请删除。

同一批中忽略键顺序及 synthetic 标志，其他字段完全一致视为重复。仅 value 不同提示冲突。不同条件、位置或配置的同分记录分别保留。网站是否已有记录须人工核查。

**虚构示例**　表 2 A 行准确率 84%，写 value 84 和 unit percent。

**反例**　将 84 配上 ratio，或以 false 代替 0。

## English quick reference

Only people aged 18 or older may submit. Confirm separately and keep personal details out of JSON. Use one UTF-8 object per file and a clean public HTTPS source. Follow the linked schemas and fictional examples for exact fields. Keep numeric zero, report missing results via correction, and distinguish settings. Dates are calendar dates. Scores require a direction, unit, source cell, settings, tool status and budget. Use null only where specified. Passing the [local check](../tools/README.md) does not verify evidence.

[查看纠错要求 / Correction guide](submission.md#correction) · [私密反馈](https://benchhub.wiki/contact)
