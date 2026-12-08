# events route 空消费重放（12-08）

- 背景：manager #2149 前，glyphdb_admit 在本机没有切分产物时不入库，却记成已消费。GM2 清单 ai-team domain/GM/GM2/events-route/清单-1208/988g3f0wsu.tsv；SJ 逐批核对见同目录 988g3f0wsu-SJ核对.tsv（114 批可重放，M-ai-zhiming-1111 不入库：AI 判、职名非正文）。
- 演练（manager 0.7.109，字形库 rev 2207772 临时副本）：第一次缺字块 888 格，补 41 册 719 页原图（kd/pull_pages.py）＋`guji cache warm` 后再跑：候选 1154 → added 1067、unbound 77、occluded 10、no_lib 10、errors 0。GM2 已认数。
- unbound 77 明细：events-route重放-unbound77-1208.tsv（重切后绑定判不采信；多为 10 月 char-review 无 u 旧人裁与 H-fill，不写库、不自补）。
- 坑：主数据目录本地有 152 个未推改动，pull 拒跑；用干净副本 GUJI_DATA_HOME=/home/user/gdh2＋工作区 ws2，products/cache 软链到书仓。演练的临时 glyph.db 副本放在 /tmp（750 MB），跑完要删。
- --apply：Sheldon 12-08 19:52Z 卡片点「写库」后做；added 1067，在库 69587→70654，推库 rev 2211137，读回 admissions 70654、unpushed 0。
