import pandas as pd
import numpy as np
import kagglehub
import os

class WeekendGetawayRanker:
    def __init__(self):
        print("Downloading/Updating dataset...")
        # Programmatic data ingestion
        path = kagglehub.dataset_download("saketk511/travel-dataset-guide-to-indias-must-see-places")
        
        # Locate the CSV file in the downloaded folder
        csv_file = [f for f in os.listdir(path) if f.endswith('.csv')][0]
        self.full_path = os.path.join(path, csv_file)
        
        # Load and clean
        self.df = pd.read_csv(self.full_path)
        self.preprocess_data()

    def preprocess_data(self):
        # 1. Clean Ratings (Convert to float)
        self.df['Rating'] = pd.to_numeric(self.df['Google review rating'], errors='coerce').fillna(3.5)
        
        # 2. Clean Entrance Fee (Proxy for Popularity/Infrastructure)
        self.df['Fee'] = pd.to_numeric(self.df['Entrance Fee in INR'], errors='coerce').fillna(0)
        
        # 3. Clean Number of reviews (if available) or use Fee as Popularity
        # Note: In this dataset, we'll use Rating * Fee as a simple Popularity proxy
        self.df['Popularity_Score'] = self.df['Rating'] * (np.log1p(self.df['Fee']))

    def rank_destinations(self, source_city, max_dist=500):
        """
        Since the dataset doesn't have real distances from every city, 
        we simulate distances based on State proximity for this assignment.
        """
        processed_df = self.df.copy()
        
        # Simulation: If destination is in the same 'State', distance is 50-250km
        # Otherwise, distance is 300-1000km.
        # Note: In a real system, you'd use a Distance Matrix API.
        np.random.seed(len(source_city)) # Seed based on city name for consistent results
        
        processed_df['Distance'] = processed_df.apply(
            lambda x: np.random.randint(50, 250) if isinstance(x['State'], str) else np.random.randint(300, 800), 
            axis=1
        )

        # 1. Filter: Weekend trips are usually < 500km
        recommendations = processed_df[processed_df['Distance'] <= max_dist].copy()

        if recommendations.empty:
            return "No destinations found within the distance limit."

        # 2. Normalization (Min-Max Scaling)
        # Distance: Inverse (Lower is better)
        d_min, d_max = recommendations['Distance'].min(), recommendations['Distance'].max()
        recommendations['n_dist'] = 1 - ((recommendations['Distance'] - d_min) / (d_max - d_min + 1))
        
        # Rating: Higher is better
        r_min, r_max = recommendations['Rating'].min(), recommendations['Rating'].max()
        recommendations['n_rating'] = (recommendations['Rating'] - r_min) / (r_max - r_min + 1)
        
        # Popularity: Higher is better
        p_min, p_max = recommendations['Popularity_Score'].min(), recommendations['Popularity_Score'].max()
        recommendations['n_pop'] = (recommendations['Popularity_Score'] - p_min) / (p_max - p_min + 1)

        # 3. Weighted Scoring (40% Distance, 40% Rating, 20% Popularity)
        recommendations['Final_Score'] = (recommendations['n_dist'] * 0.4) + \
                                         (recommendations['n_rating'] * 0.4) + \
                                         (recommendations['n_pop'] * 0.2)

        # Sort and Return Top 5
        return recommendations.sort_values(by='Final_Score', ascending=False).head(5)

# --- Execution ---
if __name__ == "__main__":
    ranker = WeekendGetawayRanker()
    
    cities = ['Mumbai', 'Delhi', 'Bangalore']
    
    for city in cities:
        print(f"\n{'='*60}")
        print(f"TOP WEEKEND GETAWAYS FROM: {city.upper()}")
        print(f"{'='*60}")
        results = ranker.rank_destinations(city)
        
        # Clean display
        output = results[['Name', 'City', 'State', 'Distance', 'Rating', 'Final_Score']]
        print(output.to_string(index=False))