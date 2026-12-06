# page-edges 复核（GM1 扫史記）与缺 geom 整列钉（12-06）

## page-edges 候选看图（GM1 报告：ai-team domain/GM/GM1/page-pins/其他书-1206.md）
- **11 p166「高帝」**：原图第 8 列「高帝」是框内完整一列（不是半露），左边是版心。产物里第 8 列有列框，但 `books/11.yaml` 的 `page_kinds.table_cols` 写了 `166: [8]`（11-16 r73，GUJI-772，台账 R030：年表页按列标表格列，不切），所以没识别。book-text dev 011.md 第 154 行已有「高帝」（表文起首）。**按既定的年表口径，不改切分、不改 book-text**；page-edges 这一条是 table_cols 造成的假报。
- **34 p81「沃」**：原图只有第 8 列「史記卷九十六考證」，其余列空白；第 4 列上部有几道污痕，被切出一格 34:81:4:3，识成「沃」，admit=false（库里没有这个字，上下文乱码）。不在待审，book-text 034.md 里也没有。页钉对，不用处理。
- 34 p80「勿」是污点（GM1 已看），不动。24 p162 是命令假报，GM1 已修（manager #2045）。
- **史記的钉放在哪**：页钉位（页→整理本 #@ 块）在中心库 `corpus/page_pins.jsonl`（5,718 行，册号两位，head 整行如 `0243-0005 243-1b h0`，整理本 `corpus/shiji_wyg_daizhige.txt`，书层 `config/book_defaults.yaml` 的 references[0]），page-edges 读的就是它；整列切分钉在 `feedback/verdicts/char-segmentation/manual-cells/items.jsonl`（anchor{book,page,col}，部分带 input.column_basis.geom）。页级产物（`products/<册>/char_decide|seed_admit/pNNNN.json`）里没有页钉。
- 史記页钉：1797 页能比的没有整页错位、整行偏移；3709 页首末列含双行小注不比。

## 缺 geom 整列钉（cv 0.10.35 起重切会 refuse）
- 12-06 用 `scripts/pins_geom_backfill.py` 只列：active 整列钉 443 条，**无 geom 418 条（41 册 293 页）**。清单：ai-team domain/GM/SJ/缺geom整列钉清单-史記-1206.tsv。
- CV0 12-06 定补法：**不批量补、不批量写库**。哪一页要重切，先对那一页跑 `pins_geom_backfill.py --books <册> --ids <册:页:列> --products <钉子当时的产物根>` 补 geom（先不加 --write 看，再 --write），过切分硬闸（`guji pipeline seg hardgate <册> --record`）后单页重切。不写 `manual_nogeom: allow`。

## 含小注版重扫（manager dev #2060，12-06 晚）
GM1 扫 5498 页，候选 5 页。我在本机用同一版复跑，结果一致：02:142、28:92、34:80、34:81、34:99。34:80、34:81 已看过。剩下 3 页按 1 倍原图看过：
- **34:99（末差 6，报「折口(短列)」）**：不是折口。末列图上是「琴瑟侍者十人寳劒直百金謂其子曰與汝約＋小注集解徐廣曰汝」，整理本末窗把倒数第二列尾「駟馬從歌舞鼓」也算了进来，所以差 6。识别错的 5 格（恙、具、專、覇、淹）都是 admit=false，待审已经结了，book-text 034.md 第 786 行是对的。不处理。
- **02:142（末差 1）**：末列小注图上是「曰朋滛滛」，两个都是「滛」；整理本和 book-text 作「朋淫滛」。8:20b 已由 Sheldon 11-27 人裁（落票 002-r2），**是人裁，不动**。只记一笔：刻形是「滛」。
- **28:92（首差 1）**：首列小注第一字图上是「鄳」（与同页第 2、4 列底部的「鄳」同形），识别放行成「郿」（admit=true）。整理本没有这个字，book-text 028.md 第 723 行开头是「〓」。**真错，单格**：已挂网站复审（pending --recheck，u18699），不重跑。
