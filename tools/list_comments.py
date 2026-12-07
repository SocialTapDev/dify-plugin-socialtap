# Import the module, not the class: Dify loads the one Tool subclass this file defines.
import socialtap_api


class ListCommentsTool(socialtap_api.SocialTapTool):
    endpoints = {
        "tiktok": "comments",
        "instagram": "comments",
        "facebook": "comments",
        "youtube": "comments",
        "reddit": "comments",
        "threads": "comments",
        "bluesky": "comments",
        "fandom": "comments",
        "hackernews": "comments",
        "linkedin": "comments",
        "rumble": "comments",
        "snapchat": "comments",
        "x": "comments",
    }
    params = ("url", "cursor")
