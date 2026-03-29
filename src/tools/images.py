from agno.utils.media import download_image


def download_image_tool(url: str, filename: str) -> str:
    """Download an image from a URL and save it locally."""
    download_image(url=url, output_path=filename)
    return f"Image saved to {filename}"