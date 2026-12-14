# Twitch API

[English](#english) · [中文](#中文)

## English

This repo reads public Twitch data with Python or curl. You can search channels by keyword, read a channel's profile and clips, and list live streams in a category and the top games. You need one EveryInfra API key. You do not need a Twitch account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 5 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Twitch API has 6 capabilities, all listed on the platform page: <https://everyinfra.com/en/twitch-api?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/twitch-api.git
cd twitch-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search minecraft --out channels.csv
python main.py channel shroud
python main.py clips shroud --out clips.csv
python main.py streams "Just Chatting" --out streams.csv
python main.py top-games --out games.csv
```

- For `channel` and `clips`, pass the channel's login name (an @ is fine), not a full twitch.tv link.
- For `streams`, pass the exact category name (for example Just Chatting). It lists channels live in that category now.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"twitch","action":"search","params":{"keyword":"minecraft"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `clips`, `streams`, and `top_games` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `profile` | $1.39 |
| `clips` | $1.39 |
| `streams` | $1.39 |
| `top_games` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_pricing>
- Prices for the 1 other Twitch capability are on the platform page: <https://everyinfra.com/en/twitch-api?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_pricing>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `is_partner` | Whether the channel is a Twitch Partner (the highest verification tier). |
| `is_affiliate` | Whether the channel is an Affiliate (entry-level monetization status, one tier below Partner). |
| `is_live` | Whether the channel is live now. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitch-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_fields_search>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `banner_url` | Channel banner. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `is_partner` | Whether the channel is a Twitch Partner (the highest verification tier). |
| `is_affiliate` | Whether the channel is an Affiliate (entry-level monetization status, one tier below Partner). |
| `is_live` | Whether the channel is live now. |
| `last_broadcast_title` | Title of the latest broadcast. |
| `last_broadcast_game` | Game of the latest broadcast. |
| `last_broadcast_at` | Time of the latest broadcast start. |
| `created_at` | Creation time, same format as posted_at. |
| `recent_videos` | Recently published videos, each with its title, link, view count, duration and so on; absent when there are none. |
| `top_clips` | The channel's top clips; each has title, link, view count, duration, game and clip creator. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitch-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_fields_profile>

#### `clips` (clips)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `url` | Link to the record on the platform. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `game` | Game name. |
| `channel_username` | Channel username. |
| `channel_name` | Channel name. |
| `curator_username` | Username of the clip creator (a clip is cut by a viewer). |
| `curator_name` | Display name of the clip creator. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `created_at` | Creation time, same format as posted_at. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Clip length in seconds, the same value as duration_seconds (both names are returned) (clips). |

All parameters and fields: <https://everyinfra.com/en/twitch-api/clips?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_fields_clips>

#### `streams` (streams)

| Field | Meaning |
|---|---|
| `stream_id` | ID of this stream. |
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `viewer_count` | Number of viewers. |
| `game` | Game name. |
| `started_at` | Start time. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitch-api/streams?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_fields_streams>

#### `top_games` (top games)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `viewer_count` | Number of viewers. |
| `broadcaster_count` | Number of broadcasters (used for per-game statistics). |
| `box_art_url` | Game cover image. |
| `url` | Link to the record on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/twitch-api/top_games?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_fields_top_games>

### FAQ

**Do I need a Twitch account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_faq>

**Can I connect the Twitch API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_faq>.

**What legal points apply when I use Twitch data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Twitch data can I get?**

The EveryInfra Twitch API has 6 capabilities:

- keyword search
- profile or object details
- clips
- streams
- top streams
- top games

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/twitch-api?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=en_faq>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search minecraft --out channels.csv` | 2026-11-29 19:03 | 10 | $0.001389 |
| `python main.py channel shroud` | 2026-11-29 19:03 | 1 | $0.001389 |
| `python main.py clips shroud --out clips.csv` | 2026-11-29 19:04 | 10 | $0.001389 |
| `python main.py streams "Just Chatting" --out streams.csv` | 2026-11-29 19:04 | 10 | $0.001389 |
| `python main.py top-games --out games.csv` | 2026-11-29 19:04 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Twitch 公开数据：按关键词搜频道，读频道资料和直播切片，看某个分类正在直播的频道和热门游戏。只需一把 EveryInfra API Key，不用 Twitch 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 5 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Twitch 共 6 个能力：<https://everyinfra.com/twitch-api?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/twitch-api.git
cd twitch-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search minecraft --out channels.csv
python main.py channel shroud
python main.py clips shroud --out clips.csv
python main.py streams "Just Chatting" --out streams.csv
python main.py top-games --out games.csv
```

- `channel` 和 `clips` 传频道登录短名（可带 @），不传 twitch.tv 完整链接。
- `streams` 传精确的分类名（如 Just Chatting），返回这个分类正在直播的频道。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"twitch","action":"search","params":{"keyword":"minecraft"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`clips`、`streams`、`top_games` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 直播切片 | `clips` | $1.39 |
| 直播列表 | `streams` | $1.39 |
| 热门游戏 | `top_games` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_pricing>
- Twitch 其他 1 个能力的单价见平台页 <https://everyinfra.com/twitch-api?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_pricing>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `follower_count` | 粉丝数。 |
| `is_partner` | 是否为 Twitch 合作伙伴（最高档认证）。 |
| `is_affiliate` | 是否为 Affiliate（初级变现资格，低于 Partner 一档）。 |
| `is_live` | 当前是否在播。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitch-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_fields_search>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `banner_url` | 频道横幅。 |
| `follower_count` | 粉丝数。 |
| `is_partner` | 是否为 Twitch 合作伙伴（最高档认证）。 |
| `is_affiliate` | 是否为 Affiliate（初级变现资格，低于 Partner 一档）。 |
| `is_live` | 当前是否在播。 |
| `last_broadcast_title` | 最近直播标题。 |
| `last_broadcast_game` | 最近直播的游戏。 |
| `last_broadcast_at` | 最近一次开播时间。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `recent_videos` | 最近发布的视频列表，每项是一个视频（标题、链接、播放数、时长等）；没有时不出现这个字段。 |
| `top_clips` | 频道的热门剪辑，每项含标题、链接、播放数、时长、游戏和剪辑者；没有时不出现这个字段。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitch-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_fields_profile>

#### `clips`（直播切片）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `view_count` | 浏览/播放数。 |
| `duration_seconds` | 时长，单位秒。 |
| `game` | 游戏名。 |
| `channel_username` | 频道用户名。 |
| `channel_name` | 频道名。 |
| `curator_username` | 剪辑者用户名（Clip 由观众剪出）。 |
| `curator_name` | 剪辑者昵称。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `created_at` | 创建时间，格式同 posted_at。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 剪辑（clip）时长，单位秒，与 duration_seconds 同值（两个名字都返回）（clips）。 |

完整参数和字段：<https://everyinfra.com/twitch-api/clips?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_fields_clips>

#### `streams`（直播列表）

| 字段 | 含义 |
|---|---|
| `stream_id` | 本场直播 ID。 |
| `username` | 用户名（@handle）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `follower_count` | 粉丝数。 |
| `title` | 标题。 |
| `viewer_count` | 观看人数。 |
| `game` | 游戏名。 |
| `started_at` | 开始时间。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitch-api/streams?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_fields_streams>

#### `top_games`（热门游戏）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `viewer_count` | 观看人数。 |
| `broadcaster_count` | 主播数量（游戏维度统计用）。 |
| `box_art_url` | 游戏封面图。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/twitch-api/top_games?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_fields_top_games>

### 常见问题

**调用时要不要提供 Twitch 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_faq>

**能把 Twitch 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_faq>。

**用 Twitch 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Twitch 的哪些数据？**

Twitch 有 6 个能力：关键词搜索、主页或对象详情、直播切片、直播列表、热门直播、热门游戏。每个能力的参数和返回字段见平台页 <https://everyinfra.com/twitch-api?utm_source=github&utm_medium=example_repo&utm_campaign=twitch-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search minecraft --out channels.csv` | 2026-11-29 19:03 | 10 | $0.001389 |
| `python main.py channel shroud` | 2026-11-29 19:03 | 1 | $0.001389 |
| `python main.py clips shroud --out clips.csv` | 2026-11-29 19:04 | 10 | $0.001389 |
| `python main.py streams "Just Chatting" --out streams.csv` | 2026-11-29 19:04 | 10 | $0.001389 |
| `python main.py top-games --out games.csv` | 2026-11-29 19:04 | 10 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "follower_count": 11286320
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
