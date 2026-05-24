# Example: Custom Content Strategy
from content_engine import ContentEngine, Platform

def example_product_launch():
    """Create content strategy for a product launch."""
    engine = ContentEngine()

    calendar = engine.create_strategy(
        topic="New AI Developer Tools",
        platforms=[Platform.LINKEDIN, Platform.BLOG, Platform.TWITTER, Platform.NEWSLETTER],
        audience="developers",
    )

    # Generate blog post
    blog = engine.generate(
        "Introducing Our New AI Developer Tools",
        platform=Platform.BLOG,
        style="technical",
        word_count=2000,
    )

    print(f"Blog: {blog.title}")
    print(f"SEO Score: {blog.seo_score}")

if __name__ == "__main__":
    example_product_launch()
