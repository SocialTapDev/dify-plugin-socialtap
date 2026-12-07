# Import the module, not the class: Dify loads the one Tool subclass this file defines.
import socialtap_api


class GetPostTool(socialtap_api.SocialTapTool):
    endpoints = {
        "tiktok": "post",
        "instagram": "post",
        "facebook": "post",
        "youtube": "post",
        "reddit": "post",
        "threads": "post",
        "applemusic": "track",
        "bluesky": "post",
        "cosmos": "post",
        "fandom": "post",
        "googlemaps": "post",
        "hackernews": "story",
        "kick": "post",
        "kwai": "post",
        "linkedin": "post",
        "pinterest": "pin",
        "rumble": "post",
        "snapchat": "spotlight",
        "soundcloud": "track",
        "spotify": "track",
        "telegram": "post",
        "truthsocial": "post",
        "twitch": "video",
        "x": "post",
    }
    params = ("url",)
