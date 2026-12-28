# README 统计 · README statistics

工作流仅同步官网已生效的基准系列数、有成绩的报告记录数、非空成绩数、去重来源网址数和北京时间发布日期。报告记录可以共用原文。多次发布合并到下次检查，单独发布的资讯和草稿不参与。

The scheduled job reads the latest published catalog at [BenchHub](https://benchhub.wiki/). It counts benchmark families, scored report records, non-null scores and distinct source URLs. The date is the publication day in UTC+8. Reports may share a source.

## 范围 · Scope

- 仅修订 `README.md` 和 `README_EN.md` 内一对 `benchhub:stats:start` 与 `benchhub:stats:end` 标记间的固定统计。其他修改单独审阅。
- Only the marked statistics blocks may change. Both must match the expected template. A stale checkout, unexpected response, changed publication or unrelated staged edit stops the job. Unchanged statistics and date produce no commit.
- The workflow runs at minute 17 every six hours UTC on main. An authorized maintainer can also choose **Actions → Sync BenchHub statistics → Run workflow → main**. [Scheduled runs can be delayed or disabled](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).
- The job uses a repository-provided temporary token for the final push. Never add personal tokens or site credentials. Do not bypass branch protection or force-push. There are no pull request triggers.

## 检查 · Checks

在本仓库根目录运行 `python -B -m unittest discover -s tests`。统计测试使用 Python 标准库和 Git，在临时目录执行提交、回拉和并发测试。无需联网。模板损坏应按普通变更流程复核，禁止将手写段落放入同步区。

Run the offline tests above from the project root with Python 3.10+ and Git. Review template changes separately. Keep manual prose outside the managed regions.
