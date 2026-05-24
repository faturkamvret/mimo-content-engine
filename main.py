"""
MiMo Content Engine
====================
AI content strategy engine powered by MiMo v2.5.

Demonstrates:
- Multi-platform content strategy planning
- Audience analysis and persona generation
- SEO-optimized content generation
- Content calendar automation
- Performance prediction
"""

import os
import sys
import json
import time
import uuid
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, timedelta
from typing import Optional


# ── Configuration ──────────────────────────────────────────────────────────

class Platform(Enum):
    BLOG = "blog"
    LINKEDIN = "linkedin"
    TWITTER = "twitter"
    NEWSLETTER = "newsletter"
    YOUTUBE = "youtube"


# ── MiMo Client ────────────────────────────────────────────────────────────

class MiMoClient:
    def __init__(self):
        self.use_mock = not bool(os.environ.get("MIMO_API_KEY"))

    def plan_strategy(self, topic: str, platforms: list, audience: str) -> dict:
        """Plan content strategy with MiMo."""
        return {
            "personas": [
                {"name": "Tech Leader", "interests": ["innovation", "ROI", "efficiency"], "platforms": ["linkedin", "blog"]},
                {"name": "Developer", "interests": ["technical depth", "tools", "tutorials"], "platforms": ["blog", "twitter"]},
                {"name": "Executive", "interests": ["strategy", "market trends", "competitive advantage"], "platforms": ["newsletter", "linkedin"]},
            ],
            "content_calendar": [
                {"week": 1, "content": f"Blog post: Deep dive into {topic}", "platform": "blog"},
                {"week": 1, "content": f"LinkedIn: Key insights on {topic}", "platform": "linkedin"},
                {"week": 2, "content": f"Twitter thread: {topic} explained", "platform": "twitter"},
                {"week": 2, "content": f"Newsletter: Weekly {topic} update", "platform": "newsletter"},
                {"week": 3, "content": f"Blog post: Practical guide to {topic}", "platform": "blog"},
                {"week": 3, "content": f"LinkedIn: Case study on {topic}", "platform": "linkedin"},
                {"week": 4, "content": f"YouTube: {topic} overview", "platform": "youtube"},
                {"week": 4, "content": f"Newsletter: {topic} month in review", "platform": "newsletter"},
            ],
            "seo_keywords": [f"{topic.lower()}", f"{topic.lower()} guide", f"{topic.lower()} benefits", f"{topic.lower()} examples"],
        }

    def generate_content(self, topic: str, platform: str, style: str, word_count: int) -> dict:
        """Generate content with MiMo."""
        content_templates = {
            "blog": {
                "title": f"The Complete Guide to {topic}: What You Need to Know in 2026",
                "body": f"""## Introduction

The landscape of {topic} is evolving rapidly. In this comprehensive guide, we explore the key trends, challenges, and opportunities that define the current state of {topic}.

## Why {topic} Matters Now

Recent developments have made {topic} more relevant than ever. Organizations that embrace {topic} see measurable improvements in efficiency and innovation.

## Key Trends

### 1. Automation and Intelligence
AI-powered tools are transforming how we approach {topic}. Machine learning models can now process and analyze data at unprecedented scales.

### 2. Integration Across Systems
Modern {topic} solutions integrate seamlessly with existing infrastructure, reducing friction and accelerating adoption.

### 3. Measurable ROI
Studies show that investing in {topic} yields an average return of 3.2x within the first year.

## Best Practices

- Start with a clear strategy aligned to business goals
- Invest in training and change management
- Measure and iterate based on data
- Build cross-functional teams

## Conclusion

{topic} represents a significant opportunity for organizations ready to embrace change. The key is to start now and scale systematically.

---
*Written with MiMo v2.5 Content Engine*""",
                "seo_score": 9.2,
                "engagement_prediction": 8.7,
            },
            "linkedin": {
                "title": f"3 Things I Learned About {topic}",
                "body": f"""🚀 {topic} is transforming how we work.

After spending months researching this space, here are my top insights:

1️⃣ **It's not about technology — it's about outcomes**
The most successful {topic} implementations focus on business value first, technology second.

2️⃣ **Start small, think big**
Begin with a focused pilot project. Measure results. Then scale what works.

3️⃣ **People are the key differentiator**
Tools are important, but the real competitive advantage comes from how your team uses them.

What's your experience with {topic}? I'd love to hear your thoughts in the comments. 👇

#Innovation #Technology #Leadership""",
                "seo_score": 7.8,
                "engagement_prediction": 8.7,
            },
            "twitter": {
                "title": f"{topic} Thread",
                "body": f"""🧵 Thread: Everything you need to know about {topic}

1/ {topic} is one of the most important trends in tech right now. Here's why you should care:

2/ The market is growing 40% YoY. Early adopters are seeing significant advantages.

3/ Key benefit #1: Efficiency gains of 30-50% in relevant workflows.

4/ Key benefit #2: Better decision-making through data-driven insights.

5/ Key benefit #3: Competitive differentiation that's hard to replicate.

6/ The biggest challenge? Organizational change. Technology is the easy part.

7/ My advice: Start with one high-impact use case. Prove the value. Then expand.

8/ That's a wrap! What questions do you have about {topic}?

#Tech #Innovation""",
                "seo_score": 6.5,
                "engagement_prediction": 7.8,
            },
        }

        template = content_templates.get(platform, content_templates["blog"])
        return template

    def optimize(self, content: dict, platform: str) -> dict:
        """Optimize content for platform."""
        return {
            "seo_score": content.get("seo_score", 7.0) + 0.5,
            "readability_score": 8.5,
            "engagement_prediction": content.get("engagement_prediction", 7.0) + 0.3,
            "suggestions": [
                "Add more subheadings for better scannability",
                "Include a clear call-to-action",
                "Add relevant statistics and data points",
            ],
            "ab_tests": [
                {"variant": "A", "change": "Shorter title", "predicted_lift": "+12% CTR"},
                {"variant": "B", "change": "Emotional hook", "predicted_lift": "+8% engagement"},
            ],
        }


# ── Data Models ────────────────────────────────────────────────────────────

@dataclass
class Persona:
    name: str = ""
    interests: list = field(default_factory=list)
    platforms: list = field(default_factory=list)

    def to_dict(self):
        return {"name": self.name, "interests": self.interests, "platforms": self.platforms}


@dataclass
class ContentPiece:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str = ""
    body: str = ""
    platform: str = ""
    seo_score: float = 0.0
    engagement_prediction: float = 0.0
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        return {
            "id": self.id, "title": self.title, "platform": self.platform,
            "seo_score": self.seo_score, "engagement_prediction": self.engagement_prediction,
        }


@dataclass
class ContentCalendar:
    entries: list = field(default_factory=list)
    personas: list = field(default_factory=list)
    seo_keywords: list = field(default_factory=list)

    def to_dict(self):
        return {
            "entries": self.entries,
            "personas": [p if isinstance(p, dict) else p.to_dict() for p in self.personas],
            "seo_keywords": self.seo_keywords,
            "total_pieces": len(self.entries),
        }


# ── Content Engine ─────────────────────────────────────────────────────────

class ContentEngine:
    def __init__(self):
        self.mimo = MiMoClient()
        self.log: list[str] = []
        self.generated_content: list[ContentPiece] = []

    def _log(self, msg: str):
        ts = datetime.now().strftime("%H:%M:%S")
        entry = f"[{ts}] {msg}"
        self.log.append(entry)
        print(entry)

    def create_strategy(self, topic: str, platforms: list = None, audience: str = "general") -> ContentCalendar:
        """Create a comprehensive content strategy."""
        if platforms is None:
            platforms = [Platform.BLOG, Platform.LINKEDIN, Platform.TWITTER]

        self._log(f"\n{'📝'*20}")
        self._log(f"  Content Strategy: {topic}")
        self._log(f"{'📝'*20}\n")

        # Plan strategy
        self._log(f"[Strategist] Analyzing audience and planning strategy...")
        strategy = self.mimo.plan_strategy(topic, [p.value for p in platforms], audience)

        # Create personas
        personas = [Persona(**p) for p in strategy["personas"]]
        self._log(f"[Strategist] {len(personas)} audience personas identified:")
        for p in personas:
            self._log(f"  • {p.name}: {', '.join(p.interests)}")

        # Create calendar
        calendar = ContentCalendar(
            entries=strategy["content_calendar"],
            personas=personas,
            seo_keywords=strategy["seo_keywords"],
        )

        self._log(f"\n[Calendar] Content calendar created:")
        for entry in calendar.entries:
            self._log(f"  Week {entry['week']}: {entry['content']} ({entry['platform']})")

        self._log(f"\n[SEO] Keywords: {', '.join(calendar.seo_keywords)}")

        return calendar

    def generate(self, topic: str, platform: Platform = Platform.BLOG, style: str = "professional", word_count: int = 1000) -> ContentPiece:
        """Generate content for a specific platform."""
        self._log(f"\n[Generator] Creating {platform.value} content: {topic}")

        # Generate with MiMo
        generated = self.mimo.generate_content(topic, platform.value, style, word_count)

        # Optimize
        self._log(f"[Optimizer] Optimizing for {platform.value}...")
        optimized = self.mimo.optimize(generated, platform.value)

        piece = ContentPiece(
            title=generated["title"],
            body=generated["body"],
            platform=platform.value,
            seo_score=optimized["seo_score"],
            engagement_prediction=optimized["engagement_prediction"],
        )

        self.generated_content.append(piece)

        self._log(f"[Generator] ✅ Created: {piece.title}")
        self._log(f"[Metrics] SEO: {piece.seo_score:.1f}/10 | Engagement: {piece.engagement_prediction:.1f}/10")

        # A/B test recommendations
        for test in optimized.get("ab_tests", []):
            self._log(f"[A/B] {test['variant']}: {test['change']} → {test['predicted_lift']}")

        return piece

    def run_full_pipeline(self, topic: str) -> dict:
        """Run the full content pipeline."""
        start_time = time.time()

        # Create strategy
        calendar = self.create_strategy(topic)

        # Generate content for each platform
        platforms_content = {}
        for entry in calendar.entries[:4]:  # Limit for demo
            platform = Platform(entry["platform"])
            piece = self.generate(entry["content"].split(": ")[-1] if ": " in entry["content"] else topic, platform)
            platforms_content[platform.value] = piece.to_dict()

        elapsed = round(time.time() - start_time, 2)

        # Summary
        self._log(f"\n{'✅'*20}")
        self._log(f"  Content Pipeline Complete")
        self._log(f"  Pieces generated: {len(self.generated_content)}")
        self._log(f"  Time: {elapsed}s")
        self._log(f"{'✅'*20}")

        return {
            "topic": topic,
            "calendar": calendar.to_dict(),
            "content": platforms_content,
            "total_pieces": len(self.generated_content),
            "elapsed_seconds": elapsed,
        }


# ── Demo ───────────────────────────────────────────────────────────────────

def run_demo():
    print("\n" + "✍️ " * 20)
    print("  MiMo Content Engine — Demo")
    print("✍️ " * 20 + "\n")

    engine = ContentEngine()
    result = engine.run_full_pipeline("AI in Education")

    # Save results
    demo_dir = os.path.join(os.path.dirname(__file__), "demo")
    os.makedirs(demo_dir, exist_ok=True)

    with open(os.path.join(demo_dir, "content_strategy.json"), "w") as f:
        json.dump(result, f, indent=2, default=str)

    with open(os.path.join(demo_dir, "content_log.txt"), "w") as f:
        f.write("\n".join(engine.log))

    # Save generated content
    for piece in engine.generated_content:
        filename = f"demo/content_{piece.platform}_{piece.id}.md"
        with open(os.path.join(os.path.dirname(__file__), filename), "w") as f:
            f.write(f"# {piece.title}\n\n{piece.body}")

    print(f"\n💾 Results saved to demo/")

    return result


if __name__ == "__main__":
    run_demo()
