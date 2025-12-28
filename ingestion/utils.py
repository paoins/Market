import json
import os
from datetime import datetime


def save_raw_json(data, folder_name, file_name):
    # Create the folder , if it exists , stop
    os.makedirs(folder_name, exist_ok=True)

    # 2. Build the full name:
    destination = os.path.join(folder_name, file_name)

    
    # 3. Save it
    print(f"Saving data to {destination}...")
    with open(destination, "w") as file_to_write:
        json.dump(data, file_to_write)
