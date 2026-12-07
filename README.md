# SocialTap

Public profiles, posts, comments and transcripts from TikTok, Instagram, YouTube, X, Reddit and other platforms, in a Dify workflow, chatflow or agent. Send a link, a handle or a search and get live data back in one schema: a post has the same fields on every platform, and a field the platform doesn't show is null.

- Source: https://github.com/SocialTapDev/dify-plugin-socialtap
- Docs: https://socialtap.dev/docs/?ref=oss-dify-plugins
- Contact: support@socialtap.dev

## Tools

| Tool | What it returns |
| --- | --- |
| `get_profile` | A public profile from its handle or link |
| `list_posts` | A profile's posts, one page per call |
| `get_post` | A post or video from its link |
| `list_comments` | The comments on a post or video, one page per call |
| `get_transcript` | The transcript of a video or podcast episode from its link |
| `search_posts` | Posts that match a search, one page per call |

Each tool takes a `platform` and lists the platforms it supports.

## Setup

1. Sign up at https://socialtap.dev/signup/?ref=oss-dify-plugins to get an API key (it starts with `st_live_`). Every account starts with free credits.
2. In Dify, install the plugin, open its authorization and paste the key into **SocialTap API key**. Saving checks the key with a free account lookup.
3. Add a SocialTap tool to a workflow node or an agent.

## Usage

- A TikTok account: `get_profile` with `platform` `tiktok` and `handle` `nasa`.
- What people say under a video: `list_comments` with `platform` `youtube` and the video's link as `url`.
- The words of a reel: `get_transcript` with `platform` `instagram` and the reel's link.
- Posts about a topic: `search_posts` with `platform` `reddit` and `query` `home espresso`.

Lists return one page per call. For the next page, call the tool again with `cursor` set to `page.next_cursor` from the last result.

The result is SocialTap's JSON answer: `data` holds the profile, post, transcript or list of items, and `meta.credits_charged` and `meta.credits_remaining` say what the call cost and what is left.

## Credits

Each successful call uses credits; a list uses them per page. Failed calls are free. Prices are on https://socialtap.dev/pricing/?ref=oss-dify-plugins.

## Connection requirements

Outbound HTTPS to `socialtap.dev`. No platform account, cookies or proxies are needed: the API reads public, logged-out data.

## Privacy

See [PRIVACY.md](PRIVACY.md). The plugin stores nothing and has no analytics.
