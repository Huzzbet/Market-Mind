import unittest
from datetime import datetime, timezone, timedelta

from update_feed import classify_card, editorial_priority


class FeedClassificationTests(unittest.TestCase):
    def test_daily_narrative_is_world_and_economy(self):
        card = {"tag": "DAILY CROSS-ASSET NARRATIVE", "title": "Rates and equities"}
        self.assertEqual(classify_card(card), ["economy", "world"])

    def test_stock_card_without_catalyst_is_not_an_opportunity(self):
        card = {"tag": "STOCK INTELLIGENCE / AUSTRALIA", "title": "BHP · No verified fresh catalyst",
                "catalystVerified": False}
        self.assertEqual(classify_card(card), ["stocks"])

    def test_stock_card_with_verified_catalyst_can_enter_research_opportunities(self):
        card = {"tag": "STOCK INTELLIGENCE / AUSTRALIA", "title": "BHP · Results and guidance",
                "catalystVerified": True}
        self.assertEqual(classify_card(card), ["opportunities", "stocks"])

    def test_ai_infrastructure_news_is_thematic_not_automatically_an_opportunity(self):
        card = {"tag": "NEWS / MARKET INTELLIGENCE",
                "title": "Data centre investment drives semiconductor demand"}
        channels = classify_card(card)
        self.assertIn("world", channels)
        self.assertIn("trends", channels)
        self.assertNotIn("opportunities", channels)

    def test_editorial_priority_rewards_fresh_verified_catalyst(self):
        now = datetime.now(timezone.utc)
        fresh = {"tag": "STOCK INTELLIGENCE / AUSTRALIA", "source": "Reuters",
                 "sourcePublishedAt": now.isoformat(), "catalystVerified": True, "link": "https://example.com"}
        stale = {"tag": "STOCK INTELLIGENCE / AUSTRALIA", "source": "Market Mind",
                 "sourcePublishedAt": (now - timedelta(hours=35)).isoformat(), "catalystVerified": False}
        self.assertGreater(editorial_priority(fresh, now), editorial_priority(stale, now))


if __name__ == "__main__":
    unittest.main()
