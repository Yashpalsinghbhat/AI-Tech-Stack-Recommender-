import unittest
import os
import pandas as pd
from data_provider import load_role_data, DATA_FILE
from recommender import TechStackRecommender

class TestTechStackRecommender(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initialize recommender (this generates raw_skills.csv if not exists)
        cls.recommender = TechStackRecommender()

    def test_data_file_creation(self):
        """Test that raw_skills.csv is generated successfully."""
        self.assertTrue(os.path.exists(DATA_FILE), "raw_skills.csv should be created.")

    def test_load_role_data(self):
        """Test that data loads as a DataFrame with required columns."""
        df = load_role_data()
        self.assertIsInstance(df, pd.DataFrame)
        self.assertIn("role", df.columns)
        self.assertIn("skills", df.columns)
        self.assertGreaterEqual(len(df), 5)  # Needs at least 5-6 roles

    def test_recommender_standard(self):
        """Test recommender output for standard matching skills."""
        user_skills = ["Python", "Machine Learning", "Statistics"]
        res = self.recommender.recommend(user_skills)
        
        self.assertIn("recommendations", res)
        self.assertIn("is_fallback", res)
        self.assertFalse(res["is_fallback"], "Should not be in fallback mode for standard skills.")
        
        recs = res["recommendations"]
        self.assertEqual(len(recs), 3, "Should return exactly top 3 recommendations.")
        
        # Data Scientist should be ranked #1 due to Python, Machine Learning, Statistics
        top_role = recs[0]["role"]
        self.assertEqual(top_role, "Data Scientist")
        self.assertGreater(recs[0]["score"], 0.0)

    def test_recommender_validation(self):
        """Test that providing fewer than 3 skills raises a ValueError."""
        with self.assertRaises(ValueError):
            self.recommender.recommend(["Python", "SQL"])

    def test_recommender_cold_start(self):
        """Test that providing completely unknown skills triggers the Cold-Start fallback."""
        unknown_skills = ["Gardening", "Painting", "Cooking"]
        res = self.recommender.recommend(unknown_skills)
        
        self.assertIn("recommendations", res)
        self.assertIn("is_fallback", res)
        self.assertTrue(res["is_fallback"], "Should trigger fallback mode.")
        
        recs = res["recommendations"]
        self.assertEqual(len(recs), 3)
        for rec in recs:
            self.assertEqual(rec["score"], 0.0)
            self.assertTrue(rec["is_fallback"])

if __name__ == "__main__":
    unittest.main()
