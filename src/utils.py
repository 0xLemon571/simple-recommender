import numpy as np
import pandas as pd

# Generate data
def generate_dummy_data(num_users=100,num_items=50,num_interactions=1000):
    """Generate dummy implicit feedback data."""
    np.random.seed(42) # for reproducibility

    user_ids = np.arange(1, num_users + 1)
    item_ids = np.arange(1, num_items + 1)
    
    # Generate random interations
    interactions=pd.DataFrame({
        'user_id':np.random.choice(user_ids,num_interactions),
        'item_id':np.random.choice(item_ids,num_interactions),
        'event_type':np.random.choice(['click','purchase'],num_interactions,p=(0.7,0.3))
    })

    # Add a 'strength' for implicit feedback
    # Purchases are stronger feedback than clicks
    interactions['event_strength'] = interactions['event_type'].apply(lambda x: 3 if x == 'purchase' else 1)

    # Ensure all user_ids and item_ids are integers
    interactions['user_id'] = interactions['user_id'].astype(int)
    interactions['item_id'] = interactions['item_id'].astype(int)

    # Generate dummy item metadata
    item_names = [f"Product {i}" for i in item_ids]
    items_metadata = pd.DataFrame({
        'item_id': item_ids,
        'item_name': item_names
    })

    return interactions, items_metadata


# Load data
def load_data():
    """Load data from the CSVs or generates dummy data if files don't exist."""
    try:
        interactions_df = pd.read_csv('data/raw_events.csv')
        items_metadata_df = pd.read_csv('data/items_metadata.csv')
        print("Loaded data from CSV files.")
    except FileNotFoundError:
        print("CSV files not found. Generating dummy data...")
        interactions_df, items_metadata_df = generate_dummy_data()
        interactions_df.to_csv('data/raw_events.csv', index=False)
        items_metadata_df.to_csv('data/items_metadata.csv', index=False)
        print("Dummy data generated and saved to 'data/' folder.")
    return interactions_df, items_metadata_df

if __name__ == '__main__':
    # This block runs only when utils.py is executed directly
    interactions, metadata = load_data()
    print("\nInteractions Sample:")
    print(interactions.head())
    print("\nMetadata Sample:")
    print(metadata.head())
