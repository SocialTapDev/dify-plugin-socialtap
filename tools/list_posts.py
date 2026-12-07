# Import the module, not the class: Dify loads the one Tool subclass this file defines.
import socialtap_api


class ListPostsTool(socialtap_api.SocialTapTool):
    endpoints = {
        "tiktok": "posts",
        "instagram": "posts",
        "facebook": "posts",
        "youtube": "posts",
        "reddit": "posts",
        "threads": "posts",
        "bluesky": "posts",
        "cosmos": "posts",
        "kwai": "posts",
        "linkedin": "posts",
        "rumble": "posts",
        "truthsocial": "posts",
        "x": "posts",
    }
    params = ("handle", "cursor")
