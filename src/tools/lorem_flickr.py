def generate_lorem_flickr_url(keywords: str, width: int = 300, height: int = 200) -> str:
    """
    Generate a LoremFlickr image URL based on keywords.
    
    Args:
        keywords: Comma-separated words describing the image topic
        width: Image width in pixels (default: 300)
        height: Image height in pixels (default: 200)
    
    Returns:
        Full LoremFlickr URL ready to use
    """
    # Clean and format keywords
    keywords = keywords.strip().lower()
    # Replace spaces with commas if needed
    keywords = keywords.replace(" ", ",")
    # Remove any duplicate commas
    keywords = ",".join([k.strip() for k in keywords.split(",") if k.strip()])
    
    url = f"https://loremflickr.com/{width}/{height}/{keywords}"
    return url


def get_image_url(topic: str, width: int = 300, height: int = 200) -> str:
    """
    Get a LoremFlickr image URL for a given topic.
    
    Args:
        topic: The topic or keywords for the image
        width: Image width in pixels
        height: Image height in pixels
    
    Returns:
        Full image URL
    """
    return generate_lorem_flickr_url(topic, width, height)
