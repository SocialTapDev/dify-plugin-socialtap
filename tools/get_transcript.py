# Import the module, not the class: Dify loads the one Tool subclass this file defines.
import socialtap_api


class GetTranscriptTool(socialtap_api.SocialTapTool):
    endpoints = {
        "tiktok": "transcript",
        "instagram": "transcript",
        "facebook": "transcript",
        "youtube": "transcript",
        "reddit": "transcript",
        "applepodcasts": "transcript",
        "kick": "transcript",
        "linkedin": "transcript",
        "rumble": "transcript",
        "spotify": "transcript",
        "twitch": "transcript",
        "x": "transcript",
    }
    params = ("url",)
