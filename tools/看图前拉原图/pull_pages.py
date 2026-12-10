"""只取指定页原图（同 guji source pull，按页过滤页表）。
用法：python3 pull_pages.py <册> <页,页,...>    页缺省为整册（等同 guji source pull <册>）
要读令牌（GUJI_DATA_TOKEN），在书的工作区里跑（GUJI_WORKSPACE 指工作区）。"""
import sys
from guji_manager._cv import load_book, sources as S
from guji_manager.cli_source import _src, _locate
vol = sys.argv[1]
want = {int(x) for x in sys.argv[2].split(',')} if len(sys.argv) > 2 and sys.argv[2] else None
src = _src(); bid, v = _locate(src, S, vol); b = load_book(vol)
t = dict(S.read_table(src, bid, v, b.source_rev))
if want is not None:
    t['pages'] = [p for p in t['pages'] if int(p['page']) in want]
print(vol, S.pull(src, t, b.raw_path))
