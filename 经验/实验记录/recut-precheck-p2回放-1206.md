# recut-precheck 回放史記 19/23/25/29 册 p2 老状态（2026-12-06，SJ 跑批线）

- 目的：看 manager #2023 `guji recut-precheck`（dev da37d5a4，只读）能不能在重切前提前报出 12-05/06 p2 乱字的三类原因：缺 geom 整列钉漂移、stain_fit 缩大印框、roster_ref_refit 格高不匀。
- 版本：manager dev da37d5a4（只读 worktree，`PYTHONPATH` 前置，不动主钉）；cv 0.10.34。Book 12-06 派。
- 老状态（沙箱 GUJI_DATA_HOME=/home/user/gdh3、工作区 /home/user/ws3，只读、不落库）：
  - manual-cells：11-30 的副本（bench 缓存，446 条），p2 的 7 条整列钉（19:2:5/6/7、23:2:1、25:2:5/6、29:2:6）都没有 geom；
  - 书层 book_defaults 去掉 `seal_detect.stain_fit: false`（即 12-06 之前），册层也没有；组 wenyuange@8；
  - 产物：四册 12-06 重切前的 ★main 老包（19 cv0.7.112-…-g30、23/29 …-g30-a2、25 cv0.10.32-…-r25p5）。
- 对照：现状（manual-cells 462 条（含 CV2 补丁 rev 2182175 与 23:2:5 rev 2182214）、书层 stain_fit false）。

## 结果

| 问题 | 老状态是否报出 | 说明 |
|---|---|---|
| 缺 geom 整列钉 | **报出（✗）** | p2 那 7 条全报出；同时列出各册别页的无 geom 整列钉（19 册 2、23 册 2、25 册 4、29 册 15，现状仍在），这是 pins_geom_backfill 要补的，不算误报 |
| stain_fit 缩大印框 | **报出，但只是 ⚠** | 非殿本只提示「缺省开，重切后对一遍大印页」，不拦；殿本没写 false 才 ✗ |
| roster_ref_refit 格高不匀（23:2:5 多切一格丢隱） | **漏报** | 工具不查这一类；这列原本没钉，只能重切后对字才发现 |
| CV2 新加的 10 条 p2 钉（原本没钉的列漂移） | 漏报 | 同上，没有钉就无从查 |
| seed_admit/char_decide 并存 | 25 册 ⚠ | 属实（migrate-name 后残留旧目录），非误报 |

现状对照：四册都是 ✓ stain_fit: false，p2 的无 geom 钉 0 条。

## 工具本身的两个问题（已报 GM4）
1. **配置读不出来时静默跳过**：沙箱没拉组副本（.borrowed/group-wenyuange）时，`book_config_effective` 抛错被 `except: pass` 吞掉，只打印「册配置 0 本」，stain_fit 一项直接不查、也不报错。补上组副本后才出 ⚠。
2. **退出码**：有 ✗ 时文档说退出 1，实测 `guji recut-precheck` 仍返回 0（4 册都是），脚本里拿退出码当闸会放过。

## 结论
- 缺 geom 钉这一类能提前拦住；stain_fit 只到提示级，史記这类卷首大印页的书看到 ⚠ 就要先在书层定开关再重切。
- 格高不匀、原本没钉的列漂移，预检查不出，仍要重切后按 admit 口径逐列读回题署列和正文首列。
- 建议 GM4：配置读失败报 ✗（或至少 ⚠ 并列出哪册）；修退出码。

## 复跑（含 manager #2032 的 dev 9b66b40d，12-06 08:5x）
- 两个问题都修好：四册老状态都退出码 1；拿掉组配置副本时报「✗ 23 读不到册配置，stain_fit 没查：BookConfigError …」，不再静默。
- 其余结果与上面相同：p2 无 geom 钉 7/7 报出，stain_fit ⚠，25 册两目录并存 ⚠。

## 格高不匀校准样本（给 GM4 方案 A）
- 路径：ai-team `domain/GM/SJ/recut-precheck校准-1206/`（56edc6926）：四册 p2 老包、现行包与 23 册坏切的 row_segment 原样，`colstats.py` 与 `colstats.tsv`。
- 读数：23:5 坏切 15 格（格数与老包相同）、相邻格高比 2.000、cv 0.187；带 roster_ref_refit 旗的对列相邻格高比最大 1.832、cv 最大 0.227；不带旗的对列 29:5 也有 1.972。
- 结论：格数、cv 都分不开；相邻格高比只在 refit 列里能分（初值 ~1.9，坏例只有 1 个）。重切前后对比（格界大动）与题署列对整理本更稳。
