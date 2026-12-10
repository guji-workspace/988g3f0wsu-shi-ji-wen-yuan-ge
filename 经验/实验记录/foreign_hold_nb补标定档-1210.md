# foreign_hold_nb 补标与定档（2026-12-10，Book T31）

- 史記书层 `cut_gate.foreign_hold_nb: 0.3` 原依据只有测试册 42 的 7 格（6/7）。
- 本次：15、20、30、35、38 册现行主包跑 cv `scripts/foreign_scan.py`（先 `tools/看图前拉原图/ensure_raw.sh` 拉整册原图），nb≥0.2 取 89 格，去大印下 9、看不清 2，余 78 格；两路 Claude 子代理看图盲标（只算大错），不一致 5 格主会话定。
- nb≥0.3 且 own_h≥0.45：2/12；0.2–0.25：17/38；0.25–0.3：11/26；≥0.4：1/5。nb 在史記上分不开大错，建议书层改 0（只旗），拦截交 cellq_v2。等 Book／CV0 定，书层未改。
- 金标：open-guji-dataset cut-foreign 0.4.0（12da9e4），label_by=ai。
- 坑：`guji text crops` 会按册拉整个产物包到 /root/.cache/guji-data，五册一起拉把盘撑满；改用本地 products 的 cell_shrink bbox（raw_page_px@top-right，x→W−1−x）自己裁图。

## 落地（12-10 12:1x Z）
- CV0 复核：改 0 必须同时有字框拦截。二选一取②书层写 `quality_hold_cell: 0.8`（不改组钉，组 @12 起也是 0.8）。中心库 config/book_defaults.yaml rev 2384755，`guji pipeline book show` 读回 foreign_hold_nb 0、quality_hold_cell 0.8、cell_quality cellq_v2。
- `guji-cv status 42`：cut_gate「参数变了：foreign_hold_nb、quality_hold_cell」过期；出过 v0.1 的册只标过期，不重跑。网站待审读回 26（改书层不动待审）。
- 坑：推库前 `unset GUJI_DATA_TOKEN_PROD` 再 `export GUJI_DATA_TOKEN=$GUJI_DATA_TOKEN_PROD` 会变空、退回读令牌，报「令牌 read 不能写分支 main」。写令牌只在推的那条命令前设，别先 unset。
