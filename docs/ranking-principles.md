# 近期热门如何计算 · Recent activity

适用范围为基准活跃度与多源观察。最近复核于 2026-12-24。

近期热门衡量评测资料的活跃程度。以目录核对月及之前两个自然月为窗口，逐版本计算，一个系列只计一次。排除历史版本、无分行、未知月、未来月和模型仓库创建月。零分有效。

**权重**　当月、上月、前月分别为 1、0.7、0.4。采集月再乘 0.35，修订月乘 0.5，未标依据乘 0.7，其他依据乘 1。去掉常见跟踪参数和锚点，同一 arXiv 摘要、版本及 PDF 地址等合并，取该网址最高权重。网址数与表数、机构数分开。

**入选**　最高权重至少 0.35。依完整型号及确认对应关系匹配当前重点厂商，同厂商配置只算一家，冲突绑定不计。要求同一原表行至少两家有分且有至少两个近期网址，或同一行至少三家有分。查看历史参照不放宽条件。“热门 · 至少两个来源”筛选另要求至少两个网址。多源观察排除已有热门版本的系列，要求最高权重达标、至少两个网址与两种有分配置。

**排序**　下列各项线性折算至上限后相加，四舍五入到一位小数。

| 项目 | 满额条件 | 分值 |
| --- | ---: | ---: |
| 最高权重 | 1 | 25 |
| 去重权重之和 | 4 | 25 |
| 覆盖厂商数 | 5 | 20 |
| 单行最多厂商数 | 4 | 20 |
| 同表跨厂商的网址数 | 3 | 10 |

热门优先。同分依次看单行最多厂商数、跨厂商网址数、厂商数、网址数（多者优先），再按版本标识升序。窗口随核对月滚动，证据过期或修订后重新计算，未达标即退出当期集合。异常身份与日期先核实。下载、点赞和星标不参与。这里说的来源数指去重网址数，多个网址仍可能来自同一机构。不能据此推断访问人数、模型能力或独立复测次数。

**虚构示例**　同月两份不同网址的首发原表，各有相同两家重点厂商。得分为 25 + 12.5 + 8 + 10 + 6.67，显示 62.2。

**反例**　一篇论文的 PDF 和摘要算两个来源。

## Activity and observation filters

Use the snapshot month and preceding two calendar months. Weights are 1, 0.7 and 0.4, adjusted for collection, revision and uncertain provenance. Keep the highest per normalized URL. Require a best weight of at least 0.35 and either two focus vendors in one row plus two URLs, or three vendors in one row. Activity reflects published evidence, never traffic.

[方法总览](methodology.md) · [公开纠错 / Correct](https://github.com/maxwell-orange/benchhub/issues/new?template=data-correction.yml) · [私密反馈 / Private](https://benchhub.wiki/contact)
