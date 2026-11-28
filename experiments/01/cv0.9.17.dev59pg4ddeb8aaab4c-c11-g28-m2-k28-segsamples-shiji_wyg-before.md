# cv0.9.17.dev59pg4ddeb8aaab4c-c11-g28-m2-k28-segsamples-shiji_wyg-before

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 143 | 0.6.3.dev13+gbb8a3c1ed6fc | 11-04 11:41 → 11-04 11:41 | 0.0 分 |
| invert_detect | 143 | 0.6.3.dev13+gbb8a3c1ed6fc | 11-04 11:41 → 11-04 11:41 | 0.3 分 |
| column_gate | 143 | 0.7.98 | 11-24 11:43 → 11-24 11:43 | 0.1 分 |
| row_segment_gate | 143 | 0.7.98 | 11-24 11:53 → 11-24 11:53 | 0.1 分 |
| glyph_match | 143 | 0.7.112、0.7.98 | 11-24 11:53 → 11-25 16:50 | 25.3 分 |
| rare_candidates | 143 | 0.7.112、0.7.98 | 11-24 12:02 → 11-25 16:50 | 1.7 分 |
| align_ref | 143 | 0.7.112、0.7.98 | 11-24 12:03 → 11-25 16:50 | 0.2 分 |
| context_decide | 143 | 0.7.112、0.7.98 | 11-24 12:03 → 11-25 16:50 | 0.1 分 |
| seed_admit | 143 | 0.7.103、0.7.112 | 11-25 09:24 → 11-25 16:54 | 20.9 分 |
| border_detect | 143 | 0.7.17、0.9.17.dev59+g4ddeb8aaab4c | 11-12 10:29 → 11-28 02:00 | 3.1 分 |
| border_detect_gate | 143 | 0.7.17、0.9.17.dev59+g4ddeb8aaab4c | 11-12 10:30 → 11-28 02:00 | 0.2 分 |
| seal_detect | 143 | 0.7.17、0.9.17.dev59+g4ddeb8aaab4c | 11-12 10:30 → 11-28 02:00 | 0.4 分 |
| column_warp | 143 | 0.7.98、0.9.17.dev59+g4ddeb8aaab4c | 11-24 11:43 → 11-28 02:00 | 1.9 分 |
| column_band | 11 | 0.9.17.dev59+g4ddeb8aaab4c | 11-28 02:00 → 11-28 02:00 | 0.0 分 |
| column_end | 11 | 0.9.17.dev59+g4ddeb8aaab4c | 11-28 02:00 → 11-28 02:00 | 0.0 分 |
| column_geometry | 11 | 0.9.17.dev59+g4ddeb8aaab4c | 11-28 02:00 → 11-28 02:00 | 0.0 分 |
| row_segment | 143 | 0.7.98、0.9.17.dev59+g4ddeb8aaab4c | 11-24 11:43 → 11-28 02:02 | 37.2 分 |
| cell_shrink | 143 | 0.7.98、0.9.17.dev59+g4ddeb8aaab4c | 11-24 11:53 → 11-28 02:02 | 2.6 分 |
| cut_gate | 11 | 0.9.17.dev59+g4ddeb8aaab4c | 11-28 02:02 → 11-28 02:02 | 0.0 分 |

## 基本信息

- 册：01
- 存包：2026-11-28T10:03:03Z；说明：切分样页对比 shiji_wyg 改前（U1+U2+U5 统一优化 A/B（cv#1691：格位表判空收口＋cut_repair＋丢笔两开关缺省开））（任务 #18341）
- 基线（存包时该册的 main）：`cv0.7.112-c11-g30-m2-k27-g30`
- 包：`products/988g3f0wsu/01/cv0.9.17.dev59pg4ddeb8aaab4c-c11-g28-m2-k28-segsamples-shiji_wyg-before`（2210 个文件，13.0 MB）；取回 `guji products pack fetch 01 --label cv0.9.17.dev59pg4ddeb8aaab4c-c11-g28-m2-k28-segsamples-shiji_wyg-before --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.9.17.dev59+g4ddeb8aaab4c | 4ddeb8aaab4c | 11 | — | 28 | — | 988g3f0wsu@main:1624176 |

## 册配置（存包时）

```yaml
# 《史記》文淵閣本第 1 册：Commons 文淵閣四庫全書 0243冊.djvu 第 6–41 页，一页拆四个半叶，共 143 页。
id: "01"
title: 史記 第1册
raw_dir: data_full/01
raw_pattern: "{page}.png"
# 字形库钉 g2（2026-11-03 第3轮，A23 出；g1 为 2026-10-31 两轮快审后）
cv_version: "0.7.98"   # 11-24 v0.2 整书轮 钉 v0.7.98（史記 patch 线＝v0.7.96＋#1771 never_group 8 对，底库 b34）；11-19 v0.1 回钉现役 main 包（r79）配置；r80 配置见 rounds/r80/r80配置备份；11-18 r80 钉 v0.7.62（史記线＝v0.7.61 cut_glyph_line＋#161711-17 r79 钉 v0.7.59（史记线＝v0.7.57＋#1632 三个 row_segment 开关）；11-17 r77 钉 v0.7.57（史记线＝v0.7.55＋#1606＋#1624；0.7.56 是 dev 线勿钉）；11-17 r76 钉 v0.7.55（#1604 认 ▣，语料总号 10）；11-16 r75 钉 v0.7.50（史記 patch 线：v0.7.48＋#1601 seed_admit group_flow_exclude；v0.7.49 是殿本线不可用）；11-16 r73 钉 v0.7.48（史記 patch 线：v0.7.46＋#1590 table_cols＋#1594）；v0.1 验收轮 钉 v0.7.46（史記 patch 线：v0.7.45＋status 语料钉单报）；v0.7.45 #1580 semantic_extra；11-16 r71 钉 v0.7.44（v0.7.43＋#1576 follow_ref 不改回 variant_rank 刻形）；11-16 r71 钉 v0.7.43（v0.7.41＋#1573 variant_rank 钩子）；11-15 r71 钉 v0.7.41（v0.7.39＋#1565 sb 卜否决补 4 条）；11-15 r70 钉 v0.7.39（v0.7.38＋#1558 sb 卜否决＋#1557）；11-15 r69 钉 v0.7.38（v0.7.33＋#1554 variant_norm 钩子，k13 要）；11-13 r61 钉 v0.7.33（v0.7.32＋#1523 coord_legacy_line_guard）；11-13 r60 钉 v0.7.32（史記 patch 线＝v0.7.27＋#1517 follow_ref 钩子）；11-13 r58 钉 v0.7.27（＋#1496 整字护栏门槛 0.05；v0.7.18＋#1467 大印＋#1490 snap_cut＋#1492 整字护栏，书仓 k8 snap_cut 0.4）；11-13 r54 钉 v0.7.18（v0.7.17＋#1468 coord_dp_skip_cost）；11-12 0244 入库后统一钉 v0.7.17（#1463）
glyph_pin: 28   # 11-24 v0.2 整书轮 g28（清单 rev 1393095）；11-19 v0.1 回钉现役 main 包（r79）配置；r80 配置见 rounds/r80/r80配置备份；11-18 r80 g26（g25＋r79 放行格手动回库，glyph-2bd6ff116a4236ef）；11-17 r77 g23（刻例 7,557，数据 rev 1037996、清单 rev 1037998，g22＋H-v03 27 字）；11-16 v0.1 验收轮 g22（刻例 7,530，清单 rev 1015957）；11-15 r68：钉 g21（中心库 rev 1010065，清单 rev 1010067，刻例 7,526）；此前 g20
corpus: 11               # 11-24 v0.2 整书轮：钉子账总号 11 = 底库 b34（#1771）+ 书库 v7；11-17 r76：钉子账总号 10 = 底库 b28 + 书库 v7（A23 占位符新整理本，Sheldon 11-17）；11-15 r71：钉子账总号 8 = 底库 b28（v0.7.41 #1565）+ 书库 v3；11-15 r70：钉子账总号 7 = 底库 b26（v0.7.39 sb 卜否决 #1558）+ 书库 v3；11-15 r67：钉子账总号 6 = 底库 b22 + 书库 v3（缅文占位记〓）；此前 5 = b22 + v2
dev_set: [42, 43, 85, 86, 114, 115]
page_kinds:
  roster: ["39", "40-52", "121", "127", "139"]
params:
  seed_admit:
    # 看图核实过的字对按整理本放行（A24 V 类评估 2026-11-02，cv #867；约 62 格）
    follow_ref_seen: "傳=傅,太=大,大=太,寘=𡩋"
    # 日曰组书级陪衬字：写本「日」常作田／四／囬／臼形，L2 文意小头可判（2026-11-01 实验 1b，01–10 待审 7,533 → 6,349）
    group_flow_tolerate_extra: {ry: 田四囬臼}
    # 早期快审人裁在旧切分上做，重切后顺移到邻格：本格＝整理本、旧字＝邻格整理本时不打回（cv #824，01–03 少 360 格）
    human_unbound_shift_ok: true
    # 日曰：小注里文意常弃权；字形路判曰＝整理本（或坐标对位）曰、无异议也放（cv #833，01–10 少 83 格，抽看 40 格全是曰）
    group_flow_lift_shape_ref: [ry]
    # 异体拆不开按参校本取字，不暂归一（Sheldon 2026-11-01；cv #841，01–10 待审 5,461 → 5,310）
    follow_ref_variants: true
    # 2026-11-12 r50（cv v0.7.15，A31 #1452/#1456，总览定）：半格按界行可视证据放行；單行小注坐标异议不放
    vis_ruling_half: true
    solo_coord_dissent: true
    group_flow_provisional: false
    # 己已巳、曾會㑹：文意弃权、没人反对时按整理本走（复核不降、族内刻形拆不开取整理本形；cv #843，01–10 放行 178 格，抽看 48 格无错）
    # 同义异体按整理本走（Sheldon 2026-11-02「推」；cv #857）：別别 隠隱 顔顏 説說 㣲微 鄕鄉 字组判出另一写法、与整理本不一 → 取整理本形（ref_dissent_follow）；
    # 觧解、閲閱 不放（2026-11-03 A24 看图：解觧 12 格 5 格机器对，写本真写觧；已撤 follow_ref）。
    group_flow_abstain_ref_ok: [zh, bie, cp_yin3b, cp_yan2, shuo, weim, xiang]
    # 2026-11-12 r45：擊=撃,聽=聼,教=敎 追加（SJ 看图 0 错，rounds/r44/异体对候选表.md；总览同意）。r46 撤 嵗=歳（r45 sui 组把 12 格嵗改歲）；r47 起 cv v0.7.12（#1438 修）恢复 嵗=歳
    follow_ref: "汜=氾,迺=廼,皐=臯,衛=衞,呉=吴,吳=吴,脫=脱,乘=乗,乗=乘,劔=劒,劎=劒,往=徃,彝=彞,舍=舎,舎=舍,邛=卭,黒=黑,刋=刊,嵗=歳,擊=撃,聽=聼,教=敎,厯=歴,盗=盜,鶴=鶮,惠=恵,歲=歳,傳=𫝊,錄=録,疏=疎,姬=姫,㢘=廉,微=㣲,隐=𨼆,隠=隐,靣=面,卭=邛,䆃=導,緣=縁,帶=帯,逹=達,徳=德,𡻕=嵗,曾=曽,於=扵,虔=䖍,游=㳺,将=將,鐵=鐡,夲=本,鐡=鐵,夘=卯,吕=呂,虗=虛,逺=遠,溫=温,徯=傒,瓚=瓉,從=従,甞=嘗,柰=奈,鼂=晁,羗=羌,庶=庻,㨿=據,歳=歲,逄=逢,迴=廻,鸖=鶮,㳺=游,嬀=媯,濕=隰,荘=莊,㒺=罔,随=隨,淫=滛,滛=淫,亰=京,悦=恱,呂=吕,塡=填,髙=高,㫁=斷,步=歩,鳯=鳳,堕=墮,高=髙,隱=隐,鮌=鯀,䓁=等,雄=䧺,犁=犂,録=錄,㳙=涓,即=卽"  # 11-13 r59 追加 17 对（形近线 rounds/r59/异体对候选.md，38 格待审，0 已放行被改，盲读 10/10）；# 11-12 r52 追加 66 对（形近线异体对候选表，金标 141 格 0 错；去 * 边界对、解=觧、键冲突、L1 归一字）；  # 11-03：A 档＋同形异码位按参校本（用户裁决），记来源
    # 按整理本走（Sheldon 2026-11-01，cv #849）：字组复核只有字形路 ids 反对且字＝整理本 → 不降审（廣賔、還遺、衞衛 等看图全是整理本对）
    # 整理本字＝库首位＝本格字 → 放行；blind＝库认不出、文意又不同意的格，本列对位健康时也按整理本放（01–10 约 230 格，抽看 158 格仅 1 格存疑）
    reference_trust: very_high  # 参校本可信度（cv #866）：参校字＝库第一时放行、字组复核对参校弃权、异体按参校本取；very_high 另放 ctx_guard_ref 盲格
    # 圈号 ○：整理本不录、对位说空格、库首位 ○ 且 cov≥0.97 → 放行（cv #854，01–10 少 461 格待审）
    symbol_ref_blank: "○"
    # 2026-11-12 总览定（r42 后，SJ 切分线）：cov 下限 0.97→0.90。r42 待审○ 21 格原页图逐格看全是○、0 误（03:208:7:11、04:134:8:17、04:135:2:19…10:114:2:9，cov 0.91–0.97 的 18 格对位给空位）；seed_admit 重放 03/04/08/09/10 新放 18 格全是这 21 格里的○，无非○格
    symbol_ref_blank_cov: 0.90
    # 卷端「欽定四庫全書」列坐标对位是对的，不再被标题串拦在印章通道外（01–10 少 47 格）
    lane_seal_title_marks: "書總目"
    lane_header_formula: true
    ref_topk_follow: true
    occluded_ref_empty_blank: true
    symbol_ref_gap: true
    group_flow_llm_groups:
    - ry
    - rm
    - mz
    - jys
    - zy
    - yz
    - xz
    - rr
    - guan
    - wj
    - chuo
    - yh
    - kgc
    - tsh
    - yr
    - ly
    - dt
    - mb
    - fc
    - ts
    - zh
    - yt
    - em
    - wm
    - sb
    - feng
    - liang
    - wxs
    - hou
    - js
    group_flow_llm_skip_half: true
  cell_shrink:
    inner_frame_cut: true
  seal_detect:
    # 大印只认首叶（写本纸面噪点曾被当大印，A32 11-02，cv #861）
    stain_pages:
    - 2
    - 54
    - 139
    # 139 页卷末「乾隆御覽之寶」大印，自动认不出（规范空间：右上原点）
    overrides: {139: [{kind: stain, bbox: [787, 110, 1377, 710]}]}
  align_ref:
    # 2026-11-13 总览定（r54，cv #1468 A22）：坐标对位 DP 跳格代价，去 g20 下 coord_dp 回退错格（33:101:5 类）
    coord_dp_skip_cost: 0.6
    # 2026-11-13 总览定（r61，cv #1523 A22，台账 R016）：修 difflib 跨行借字（37:2:6 缺「正義」类）
    coord_legacy_line_guard: true
    page_pins: page_pins.jsonl
    coord_relaxed: true
    # 2026-11-12 总览定（r42，cv v0.7.9 #1421，GUJI-767）：圈号「○」对位补强，要 coord_relaxed 开着
    coord_circle_ext: true
    # 载体字保底单调对齐（cv #856 coord_dp）：并格/漏切/夹注分法差一格/现役冲突整列退回的列；只收有字形证据的格
    coord_dp: true
    # 2026-11-12 总览定（r43，cv v0.7.10 #1426）：对位给 ref_hint 只作点校候选，不改放行
    coord_ref_hint: true
    coord_title_trust: true
    coord_title_formula: '^(欽定四庫全書|史記卷[一二三四五六七八九十百]+(上|中|下)?|宋中郎外兵曹參軍裴駰集解|唐國子博士[弘𢎞]文館學士司馬貞索隱|唐諸王侍讀率府長史張守節正義)$'
    coord_dp_flat: true
    alt_select: admit
  row_segment:
    roster_glyph_refine: true
    # 逐列格位约束：殆知阁源记录的逐字格位（scripts/shiji_dzg_layout.py 生成，职名列不在表里）
    layout_prior: corpus/daizhige/layout_slots.jsonl
period_prior: 116.0   # v0.2 整书轮：书级字高先验（稀疏页页级周期估偏、row_segment DP 无解丢字；切分线 11-20 预评，见 rounds/v02/切分-period_prior预评/）
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

