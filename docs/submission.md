# 投稿字段 1.0 · Submission format

**适用范围**　可选的离线准备格式。最近复核于 2026-12-25。Issue 表单可直接用中英文填写，无需上传 JSON。按[贡献规则](../CONTRIBUTING.md)只提供公开且必要的材料。

仅限年满 18 周岁并单独确认者投稿。年龄确认留在投稿入口，JSON 中不填年龄、生日、证件或账号。

一个 UTF-8 JSON 文件写一条对象记录。每类均需 `schema_version` 为字符串 `"1.0"`、`kind` 为对应小写类型、`source_url` 为无账号、端口、查询串或片段的公开 HTTPS 原始链接。路径按 URL 编码，不能包含临时令牌。若证据只能通过带参数链接定位，请改用表单并先去敏。可选布尔值 `synthetic` 标记虚构示例。不要把下列样例当成真实线索提交。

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

[公开纠错](https://github.com/maxwell-orange/benchhub/issues/new?template=data-correction.yml) · [私密反馈](https://benchhub.wiki/contact)
