# 42:43:4（u8826）、40:200:2（u35276）局部重切与升钉 cv 0.10.52（2026-12-09，SJ-batch）

起因：总览转 Sheldon 12-09 新规——切分问题各书自己研究、自己做完再把经验交 CV2。两格：42:43:4:9 框住「舊」下半「臼」；40:200:2:5 ○格上沿切进「傳」。

## 做法（按顺序）
1. **看图找真因**：42:43:4 不是算法切错，是 11-14 r59 打的**整列钉本身错**（8/9 把舊劈两格、11 把「及旦」并一格）。40:200:2 是 row_segment 4/5 界取了 unet 直线 y=495，傳的寸钩尾落进○格；同列备选 seam_narrow y=511 墨 0，就是对的界。
2. **补 geom**：`pins_geom_backfill.py --ids 42:43:4 42:43:7 --products <现役产物根> --write`。同页另一条无 geom 老钉（42:43:7）也要一起补，否则缺省 `manual_nogeom: refuse` 整页拒切。
3. **改钉／新钉**：从现役 row_segment 抽整列，只改要改的界，格数不变（42:43:4 合 8/9、拆 11，后面 13–21 格号不变）；geom 用钉子所依那版产物的列窗。
4. **本地重出**：`guji pipeline guji_default <册> --from border_detect --pages <页> --force --no-pack --allow-cv-mismatch --why …`（升钉前验）。跑前 `unset GUJI_ANTHROPIC_API_KEY`（管线不调 API）。
5. **整页逐列比新旧**：新 cv 重切会动同页别的列。42:43 新版另有三处错（第 1 列崩的山头划进而；第 2 列寧的丁钩落进東；第 6 列夹注 18a 正带進過的辶尾，cut_gate 异墨 0.40 不放行），各加一条带 geom 的整列钉，再重出。核法：新旧 cell_shrink 逐格中心位移＞8px 的列出图对照；再拿 cut-bench 金标（dataset `char-segmentation/cut-bench/shiji/42-0043.jsonl`）按页 y 比，8 列全对（第 6 列只差列尾余量）。
6. **seg check** 两页 0 问题；**硬闸** `guji seg hardgate <册> --record`：col_exact＝cut-2d 冻结集 0.9777（n=269）。
7. **推库与升钉**：钉子 → uid 账 → `books/`（42 册 cv_version 0.10.52，rev 2353196）逐路径 `db sync --only`；`pack push --main --change sjrecut1209`（40、42 册）；`uid sync` 无变化。
8. **uid 走向**：u8826 并入 u8825（舊）；及 保留 u8828，旦 新号 u28230（split_from 8828）；u35276 不变。网站 42 册待审随之清零。

## 坑
- **cut-2d 本机跑不起来的几层**：dataset 稀疏检出要加 `/char-segmentation/cut-bench/`、`/testsets/shiji/`；装 `zstandard`；冻结包先用读令牌 `guji_manager.bench.resources.frozen(..., offline=False)` 取到缓存，再 `--offline` 跑（不离线会先 db pull，本机有未推改动就跳过）。同次的钉列 pinned_exact 0.39 是冻结输入（cv0.10.7）套无 geom 老钉的整册现象，不代表这两页；钉列准不准以现产物对金标为准。
- **推钉前要跑 `seg_pins_check.py --base-items <改前备份>`**（这次推后才补跑）：报 42:43:4「一格跨两字」是舊字上下两段，误报；报 11-27 AI 事件 `SJ-ai-release-1127b_000022`（把臼格判「商」，bbox 锚）新切分下绑不上（lost），不影响产物。
- **事件 channel 枚举**：网站票写 `web_vote`，写 `web` 整批拒推。
- **pack push 前核本机产物＝现役 main**：先 `pack fetch` 到别处 `diff -rq`，只差重切页才推；40 册重切页的旧 `seed_admit/p0200.json` 挪出产物根（本机 sjfix/stale_seed_1209）。
- 磁盘：bench 工作目录（gdh2/bench-cache）2.3 GB，跑完删。
- cv 0.10.51/52 在这页 glyph_match 首位变了 19 格，char_decide 只变 1 格：42:43:5:8b 夹注 䖏→待审（ref_ocr_diff）；这册「没上过站」口径下标 main 不自动 land，book-text 仍是 䖏。
