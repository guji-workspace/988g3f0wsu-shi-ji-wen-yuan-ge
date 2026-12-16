# ref_gap 金标落地：人裁代写 book-text、书层字对代推（2026-12-16）

背景：12-15 Sheldon 在 ref_gap 金标页点选 23 格，其中 3 格为人裁改字（30 u16458 睢、33 u16965 𭣣、01 u3697 太），并定加刻形字对 睢雎、𭣣收。

## 坑 1：写进 text_decision 的人裁，切换前旧 collect 读不到
- manager ≥0.7.156 起人裁 confirm 只写 text_decision（批 SJ-gold-refgap-1215，level=human）；但 12-16 text_decision 切换完成前，GM4 现行 collect 还读旧 events，读不到新表里的行，book-text dev 一直是旧字（雎／收／大）。
- 总览定：不往旧 events/ 双写（切换期会被 _drop_legacy_confirm 丢弃或重复）。最后由 GM4 按「册＋u＋字」清单手工写入 book-text dev（5ea9f5fc），SJ 读回三格一致。
- 以后：切换窗口内写的人裁，推完就把清单（册、u、现字、应改字、批名）send.py 交 GM4；不要等定时 collect。

## 坑 2：book_defaults 推库被本机权限层拦
- 本线 `db sync --only config/book_defaults.yaml`（15→17 组）被本机自动权限分类拦下。按规矩不绕、不换命令重试；本机副本先回退到中心库 15 组，免得别的 `--sync` 顺带推上去；17 组版本另存 /home/user/sjfix/book_defaults.suisui17.yaml。
- Book 派 GM4 代推（rev 3141274）；SJ db pull 后 `guji check book-pairs 01 -w .` 读回「刻形 17 组、放行闸与书配置一致」，值与本线草稿逐字相同（只注释多一句来源）。
- 以后：被拦就当场报总览／Book，并把要推的整行原文（不带令牌）send.py 给代推方。

## 附：撤 text_decision 里的 AI confirm
- 同批 4 格切坏（01 u3694、37 u24197、40 u29850、42 u22298）撤 AI 字：`ruling_void --kind confirm --u` 在 0.8.13 前对 text_decision 行撤不中（只认 payload.u），`--key` 只命中新表时报 KeyError workspace.yaml；当时改用 `--ids-file`（演练 matched 5 → apply deleted 5），manager dev 5c742ed7 已修。
- 不先撤 AI 裁定就 `pending add`，settle-sync 会立刻按现行裁定把条目关掉。

## 坑 3：手工落 book-text 后实体校验字没跟，每日合并被 V2 --strict 拦（12-16）
- GM4 手工落 3 格（5ea9f5fc）只改了 char.json，实体层 text_version 跟过去了，但专名 text 仍是旧字：01 #268「保和殿大學士」（u3697 刻形是「太」，看图核过）、30 #2132「雎」。V2 --strict 报 F-OV-02，dev→main 合并不过。
- 修法（book-text 48f93914bd）：把这两条实体的 text 改成现文本字（canonical_name 不动），再对 01、30 各跑 `bump_original.py <目录> --line entity --level patch --chapter <册>`，`local_check.py --dev` 全部通过后推 dev；全仓 V2 --strict 的 F-OV-02 读回 0。
- 以后：手工落 book-text 改字时，同一提交里查该 u 是否落在实体（u_start≤u≤u_end）或标点锚上，有就同步实体 text 并 bump entity 线，推前跑 `local_check.py --dev`。bump_original 本身不改校验字（防把错位洗白），要人改。
- 磁盘坑：本机 book-text 全量 worktree 会撑满盘；只改一本书用 `git worktree add --no-checkout` ＋ `sparse-checkout set --no-cone '/Book/<路径>/' '/scripts/' …`（约 200 MB）。
