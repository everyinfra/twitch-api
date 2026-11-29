"""Twitch API 示例（Twitch API in Python）。

  python main.py search minecraft --out channels.csv       # 搜频道 / search channels
  python main.py channel shroud                            # 频道资料 / channel profile
  python main.py clips shroud --out clips.csv              # 直播切片 / clips
  python main.py streams "Just Chatting" --out streams.csv # 分类直播 / live streams
  python main.py top-games --out games.csv                 # 热门游戏 / top games
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜频道 / search channels")
    s.add_argument("keyword")
    c = sub.add_parser("channel", help="频道资料 / channel profile")
    c.add_argument("username")
    cl = sub.add_parser("clips", help="频道的直播切片 / a channel's clips")
    cl.add_argument("username")
    st = sub.add_parser("streams", help="某个分类正在直播的频道 / live streams in a category")
    st.add_argument("game")
    t = sub.add_parser("top-games", help="热门游戏 / top games")
    for x in (s, c, cl, st, t):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "channel":
        rows, charged = fetch("profile", {"username": a.username})
    elif a.cmd == "clips":
        rows, charged = fetch("clips", {"username": a.username})
    elif a.cmd == "streams":
        rows, charged = fetch("streams", {"game": a.game})
    else:
        rows, charged = fetch("top_games", {})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
