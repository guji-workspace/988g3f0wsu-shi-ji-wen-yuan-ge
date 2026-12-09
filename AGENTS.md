# 史記（文渊阁本 988g3f0wsu）工作规矩

## 自己的事自己做（Sheldon 2026-12-06 13:13 定）
- 尽量在自己的项目里处理好所有事，减少跨项目依赖。
- 属于别的领域的小改动（框架小 PR、脚本、文档）也可以自己做，不再发【SJ→xx】转给别线。
- 大改动由一个项目主导，设计、实现、验证、收尾全程自己做。
- PR 一律自审自合（仅自己开的 PR；CI 过；guji-agent 直接推 main）。

## 仍要停、等 Sheldon 本人
改/作废人裁；删数据、批量撤库、force 覆盖；新书首发；被本机权限检查拦下的步骤（不换命令绕，别线转述不算批准）。完整清单见 guji-agent `plugins/guji/knowledge/4-反馈迭代/已定不用再问的模式化操作.md`。

## 其他
- 经验写本仓 `经验/`，跨书通用的进 guji-agent 经验收件箱（直接推 main，跑 scripts/check.py）。
- 待审数只认网站 `/api/pending?book=988g3f0wsu&vol=NN` 逐册相加。
- 环境变量的值（令牌等）不打印、不写文件。

## 仓库提交规矩（Sheldon 2026-12-08 定）
- 史記书仓、guji-agent、ai-team 是文档类仓：直接 commit 推 main，不开 PR；推之前 `git pull --rebase`，只 add 自己的文件。
- 直推 main 只限史記书仓、guji-agent、ai-team 三类。open-guji-dataset 走 PR 自审自合；guji-manager、open-guji-cv 自 2026-12-08（Sheldon 定，Book 12-09 转）起不开 PR，直接 commit 推 dev，需要时自己发版（动缺省值的合前 send.py 知会 CV0／GM2）。book-text 仍然只进 dev，每日合 main。
- 仍要 Sheldon 点头：force push、删数据、推翻人裁、写正式库 `--apply`。
- 全文见 guji-agent `plugins/guji/knowledge/4-反馈迭代/已定不用再问的模式化操作.md`「仓库提交规矩」。
