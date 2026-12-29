import re


def get_image_url(topic: str, width: int = 1200, height: int = 800) -> str:
    """
    Get a placeholder photo URL for a topic.

    Args:
        topic: Words describing the image, separated by spaces or commas
        width: Image width in pixels
        height: Image height in pixels
    """
    keywords = ",".join(re.findall(r"\w+", topic.lower()))
    return f"https://loremflickr.com/{width}/{height}/{keywords}"
