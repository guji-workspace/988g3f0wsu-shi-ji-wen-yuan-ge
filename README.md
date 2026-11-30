# 988g3f0wsu 《史記》欽定四庫全書·文淵閣本

| | |
|---|---|
| book-index 条目 | [`988g3f0wsu`](https://www.kaiyuanguji.com/book-index?id=988g3f0wsu)（`Book/w/s/u/988g3f0wsu-史記欽定四庫全書文淵閣本.json`） |
| 所属作品 Work | `d59f20aowb9c`《史記》（司馬遷 撰；集解、索隱、正義三家注，附考證） |
| 底本 | 文淵閣《四庫全書》寫本（臺北故宮），商務印書館影印本，第 243、244 冊 |
| 原图根 | Commons `File:文淵閣四庫全書 0243冊.djvu`（678 页，sha1 `1f3009e2…`）、`File:文淵閣四庫全書 0244冊.djvu`（984 页，sha1 `206ad32b…`） |
| 册 | 01＝第 243 冊，02＝第 244 冊（页表 R2 `988g3f0wsu/01`、`988g3f0wsu/02`） |
| 工作区 id | `988g3f0wsu`（`workspace.yaml`，同 book ID；旧短 id `shiji-wyg` 作废） |

2026-10-28 A31 开档；2026-10-30 起本书独立成仓（原在 open-guji/guji-workspace 的 `988g3f0wsu-…/` 子目录），仓根即工作区，`guji … -w <本仓克隆目录>`。数据仍在中心库，不进本仓。开书经过与通用步骤见 ai-team `通用/新开一部书.md`。

## 版式与拆页

影印本一张图（djvu 一页）是上下两开，每开左右两个半叶，版心在每开正中，共 4 个半叶。
拆页表按版框找版心（每开版框左右极值的中点），上开 a 右半叶、b 左半叶，下开 c 右、d 左，页序＝读序。
书衣、封面、书名叶、目次、封底整张不拆；上开是无版框的题名叶（御製序、各卷提要首叶）时按墨迹外框裁成一页，下开无墨不出页。
工具与拆页表见 A31 项目文件 `史记文渊阁/`。

## 书级代码 `code/`

2026-11-09 起本书专属的切分代码（职名页 roster_segment／roster_glyph、雙行小注逐步切 jiazhu_step、写本参数缺省
defaults.yaml、样页单 samples.yaml）从 open-guji-cv `books/shiji_wyg/` 搬到本仓 `code/`，有自己的版本号 `k<N>`，
不跟 cv 一起发版。改法见 `code/README.md`。跑本书要 cv ≥0.7.0，且工作区就是本仓（`-w <本仓根>`）。

书级代码打 tag（`code/` 出新版 k<N> 后）：本地 `git tag k<N> <提交> && git push origin k<N>`；云端会话走 ai-team 中转站
`python3 process/tag.py guji-workspace/<本仓> <40 位提交号> k<N> "说明"`（只认 main 上的提交）。别改 `code/` 下已发版的文件来记这些说明——
`code/` 里任何文件变了，钉了 `code: N` 的册起跑前就会报和 k<N> 不符。

## 经验

人写的经验、决定在 [`经验/`](经验/README.md)（索引在该目录 README）：迭代经验 `经验/迭代经验-2026-11-23至11-30.md`（原 `docs/迭代经验-2026-11.md`）、开书经验、决定记录。`experiments/` 是工具生成的产物包页，不手写。
