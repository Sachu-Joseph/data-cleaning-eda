"""Run the complete project: generate -> clean -> EDA."""
import os
import generate_data, data_cleaning, eda

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs/charts", exist_ok=True)
    generate_data.generate()
    data_cleaning.run()
    eda.run()
