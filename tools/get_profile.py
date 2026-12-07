# Import the module, not the class: Dify loads the one Tool subclass this file defines.
import socialtap_api


class GetProfileTool(socialtap_api.SocialTapTool):
    endpoints = {
        "tiktok": "profile",
        "instagram": "profile",
        "facebook": "profile",
        "youtube": "profile",
        "reddit": "profile",
        "threads": "profile",
        "applemusic": "artist",
        "bluesky": "profile",
        "cosmos": "profile",
        "github": "profile",
        "google": "advertiser",
        "googlemaps": "contributor",
        "hackernews": "user",
        "komi": "page",
        "kwai": "profile",
        "linkedin": "profile",
        "linkme": "profile",
        "linktree": "profile",
        "linkbio": "profile",
        "pillar": "page",
        "pinterest": "profile",
        "rumble": "profile",
        "snapchat": "profile",
        "soundcloud": "artist",
        "spotify": "artist",
        "telegram": "channel",
        "truthsocial": "profile",
        "twitch": "profile",
        "x": "profile",
    }
    params = ("handle",)
