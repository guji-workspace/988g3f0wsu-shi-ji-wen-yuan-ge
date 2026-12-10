# 史記（文渊阁本 988g3f0wsu）工作规矩

## 权限、批准、提交方式：以 ai-team `通用/仓库操作规范.md` 为唯一真源（Sheldon 2026-12-09 定）
- 流程内的事（中心库推库／收单／db sync／撤内容、落个别格、发版、跑脚本、改设置、改放行规则、回滚）一律自动批准，事后一行报。
- 只问 Sheldon：花钱；改方案本身；新增混用字组；对外首发新书；不可恢复的批量永久删除。
- 被本机权限层拦下的命令不换命令绕，走放行规则、挂卡或让条目重开，原文报 Book。
- 只有 kaiyuanguji-web 开 PR（自审自合）；manager、cv、book-text、workspace-data 直接 commit 推 dev；本书仓、ai-team、guji-agent、book-index、dataset、site 直接 commit（推前 `git pull --rebase`，只 add 自己的文件）。
- 每个大改动一个项目主导全程自做；别项目领域的小改动自己直接做，不转交。

## 其他
- 经验写本仓 `经验/`，跨书通用的进 guji-agent 经验收件箱（直接推 main，跑 scripts/check.py）。
- 待审数只认网站 `/api/pending?book=988g3f0wsu&vol=NN` 逐册相加。
- 单个字不在聊天里问，拿不准挂网站待审；零散格不单出页。
- v0.1 后改错先钉（人裁事件当钉）再看是否重跑，见 guji-agent `4-反馈迭代/v0.1后改错怎么选-钉子-局部重跑-整册重跑.md`。
- 环境变量的值（令牌等）不打印、不写文件。
- **看图类检查前先拉原图**（2026-12-10 Book T29/T30）：`seg check`、`seg hardgate`、裁图验钉、`cache warm`、`events route` 入库之前，先跑 `tools/看图前拉原图/ensure_raw.sh <工作区> <册> [页,…]`；缺原图时这些步骤不报错、静默跳过。
