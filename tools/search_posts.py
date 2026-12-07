# Import the module, not the class: Dify loads the one Tool subclass this file defines.
import socialtap_api


class SearchPostsTool(socialtap_api.SocialTapTool):
    endpoints = {
        "tiktok": "search_posts",
        "instagram": "search_posts",
        "facebook": "search_posts",
        "youtube": "search_posts",
        "reddit": "search_posts",
        "threads": "search_posts",
        "bluesky": "search_posts",
        "cosmos": "search_posts",
        "hackernews": "search_stories",
        "linkedin": "search_posts",
        "pinterest": "search_pins",
        "rumble": "search_posts",
        "x": "search_posts",
    }
    params = ("query", "cursor")
