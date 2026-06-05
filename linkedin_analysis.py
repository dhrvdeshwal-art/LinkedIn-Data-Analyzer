import pandas as pd
import matplotlib.pyplot as plt

# 1. LinkedIn Data Load karna
def analyze_linkedin_performance(file_path):
    try:
        df = pd.read_csv(file_path)
        print("--- LinkedIn Performance Report ---")
        
        # 2. Basic Calculations
        avg_likes = df['Likes'].mean()
        total_impressions = df['Impressions'].sum()
        
        print(f"Total Impressions: {total_impressions}")
        print(f"Average Likes per post: {avg_likes:.2f}")
        
        # 3. Performance Summary
        best_post = df.loc[df['Likes'].idxmax()]
        print(f"\nTop performing post was about: {best_post['Post_Type']} with {best_post['Likes']} likes.")
        
    except Exception as e:
        print(f"Error: {e}")

# Run function
analyze_linkedin_performance('linkedin_data.csv')