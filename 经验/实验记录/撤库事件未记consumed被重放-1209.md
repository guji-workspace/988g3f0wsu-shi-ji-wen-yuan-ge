# 撤库事件没记 consumed 账，sync 自动落库时被重放（2026-12-09）

## 现象
GM4 云端 collect-all 连跑 3 趟落不了格：41、37 册推库被闸拦，本地多出 12 个 consumed 改动，报「推库会作废 370 格人裁」，缺省拒推。SJ-web-1209、圈号 14 格、42:43 重切文本因此没进 book-text dev。

## 根因
- 11-27／11-29 CV0 经 Sheldon 同意撤回库里贴错图：事件 `rebind-audit-1127-evict`（719）、`-evict2`（20）、`rebind-audit-1129-evict`（4），共 743 条 glyph_audit evict。
- 当时**直接改字形库撤的**（`output/glyph_store/evictions.jsonl` 里 743 条都在），**没在 `feedback/consumed/glyph_audit.jsonl` 记一行**（中心库这批 0 条）。
- 之后有 370 例按人裁重新回库（如 02:138:6:9「栗」，12-08 回库）。
- `guji db sync` 缺省会「顺带落库」：凡 consumed 账里没有的 glyph_audit 事件都当没处理过，重放一遍 → 把这 370 例再撤 → 作废闸拦下。谁跑不带 `--no-admit` 的 sync 都会撞上；跟 12-08/09 各线 `--only … --no-admit --no-glyph` 的推库无关。

## 处理
1. 核对：evictions.jsonl 有全部 743 条、admissions.jsonl 里 370 条在撤库之后又回库——确认事件效果早已生效。
2. 本地给 743 条补 consumed 行（note 写明已生效、为何不重放），`guji db sync --dry-run` 演练：glyph_audit 重放归零、无作废。
3. 推库命令被本机权限检查拦下，停下报 Book，Sheldon 12-09 22:36Z 本人同意后推：`guji db sync -w . --only feedback/consumed/glyph_audit.jsonl --no-admit --no-glyph`（rev 2355972），读回 743 条在。
4. 拦着的期间 GM4 的绕法：干净数据目录＋`--no-admit`（或 `GUJI_AUTO_ADMIT=0`），只落文本，不加 `--approve-voids`。

## 下次怎么避免
- **改字形库一律走事件＋正常消费**（glyph_audit 事件推库后由 sync 落库并记 consumed），不要直接改 glyph_store；万一直接改了，**同一次推库把 consumed 行一起补上**。
- 撤库、改库之后跑一次 `guji db sync --dry-run`，看 `glyph_admit.glyph_audit.events` 应为 0；不为 0 就是有事件没记账。
- 看到「推库会作废 N 格人裁」：先查是不是旧事件被重放（对 evictions／admissions 的时间先后），**不要 `--approve-voids`**，也不要推本地那些 consumed 改动。
