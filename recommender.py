import numpy as np
import pandas as pd
from typing import List, Dict, Any, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data_provider import load_role_data

class TechStackRecommender:
    def __init__(self):
        """Initializes the recommender by loading the simulated role skills dataset."""
        self.df = load_role_data()
        
    def _comma_tokenizer(self, text: str) -> List[str]:
        """
        Custom tokenizer that splits comma-separated strings into individual clean skill tags.
        This preserves spaces in multi-word skills like 'machine learning' or 'rest api'.
        """
        if not isinstance(text, str):
            return []
        return [s.strip().lower() for s in text.split(",") if s.strip()]

    def recommend(self, user_skills: List[str], top_n: int = 3) -> Dict[str, Any]:
        """
        Recommends top technical career paths using the 4-step pipeline:
        1. Ingestion: Standardizes and validates user skill inputs.
        2. Scoring: Uses TF-IDF vector mapping and Cosine Similarity to calculate overlap.
        3. Sorting: Sorts the roles based on alignment scores in descending order.
        4. Filtering: Retains the top-N matches, handling cold-start fallback if necessary.
        
        Args:
            user_skills (List[str]): List of skills input by the user (minimum 3).
            top_n (int): Number of top recommendations to return. Default is 3.
            
        Returns:
            Dict[str, Any]: A dictionary containing a list of recommendations and fallback status.
        """
        # --- STEP 1: INGESTION ---
        # Normalize and filter out empty inputs
        cleaned_skills = [s.strip().lower() for s in user_skills if s.strip()]
        
        # Enforce minimum skill limit
        if len(cleaned_skills) < 3:
            raise ValueError("Ingestion Error: A minimum of 3 non-empty skills is required to run recommendations.")
        
        # Combine user skills into a single comma-separated string to represent the user document
        user_skills_doc = ", ".join(cleaned_skills)
        
        # --- STEP 2: SCORING ---
        # Extract skills for each role in our database
        corpus = self.df["skills"].tolist()
        
        # Initialize TF-IDF Vectorizer with custom comma-tokenizer to prevent splitting multi-word skills
        vectorizer = TfidfVectorizer(tokenizer=self._comma_tokenizer, token_pattern=None, lowercase=False)
        
        # Fit vectorizer on the corpus (dataset roles) and transform both the corpus and the user's skills
        tfidf_matrix = vectorizer.fit_transform(corpus)
        user_vector = vectorizer.transform([user_skills_doc])
        
        # Compute Cosine Similarity between user profile vector and all role profile vectors
        # cosine_similarity returns a 2D array, we flatten it to 1D
        scores = cosine_similarity(user_vector, tfidf_matrix).flatten()
        
        # --- COLD-START FALLBACK ---
        # Check if all similarity scores are 0 (e.g. user entered unknown skills)
        if np.all(scores == 0.0):
            return self._handle_cold_start(top_n)
            
        # --- STEP 3: SORTING ---
        # Associate roles with scores and sort in descending order
        role_scores = list(zip(self.df["role"], scores))
        # Sort primarily by score descending, secondarily by role name alphabetically for stable ordering
        sorted_roles = sorted(role_scores, key=lambda x: (-x[1], x[0]))
        
        # --- STEP 4: FILTERING ---
        # Slice the sorted list to get the top N recommendations
        top_recommendations = sorted_roles[:top_n]
        
        # Format the final recommendations
        formatted_recommendations = [
            {
                "role": role,
                "score": float(score),
                "is_fallback": False
            }
            for role, score in top_recommendations
        ]
        
        return {
            "recommendations": formatted_recommendations,
            "is_fallback": False
        }

    def _handle_cold_start(self, top_n: int) -> Dict[str, Any]:
        """
        Handles the Cold-Start fallback mechanism by returning a default set of
        trending roles if the user's skills don't match anything in our data system.
        """
        # Defined default trending technical roles
        trending_roles = ["Data Scientist", "Backend Developer", "DevOps Engineer"]
        
        formatted_recommendations = [
            {
                "role": role,
                "score": 0.0,
                "is_fallback": True
            }
            for role in trending_roles[:top_n]
        ]
        
        return {
            "recommendations": formatted_recommendations,
            "is_fallback": True
        }

if __name__ == "__main__":
    # Test the recommender directly with sample skills
    print("Initializing Recommender Engine...")
    recommender = TechStackRecommender()
    
    # Test 1: Standard input
    print("\n--- Test Case 1: Standard Input (Python, Machine Learning, Statistics) ---")
    res1 = recommender.recommend(["Python", "Machine Learning", "Statistics"])
    print(res1)
    
    # Test 2: Cold Start fallback
    print("\n--- Test Case 2: Cold Start (Gardening, Painting, Cooking) ---")
    res2 = recommender.recommend(["Gardening", "Painting", "Cooking"])
    print(res2)
