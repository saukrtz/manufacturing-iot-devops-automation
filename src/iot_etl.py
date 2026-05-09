import pandas as pd
import numpy as np
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ManufacturingIoTETL:
    """
    Production-grade ETL for Manufacturing IoT Sensor Data.
    Handles Bronze to Silver transformations.
    """
    def __init__(self, data_source: str):
        self.data_source = data_source
        self.raw_df = None
        self.processed_df = None

    def ingest_data(self):
        """Simulates ingestion of raw sensor data."""
        logger.info(f"Ingesting data from {self.data_source}")
        # Simulated raw data
        data = {
            'sensor_id': ['SN-001', 'SN-002', 'SN-001', 'SN-003', 'SN-002'],
            'timestamp': [datetime.now()] * 5,
            'temperature': [75.5, 82.1, 74.8, np.nan, 81.5],
            'pressure': [101.2, 98.5, 101.5, 105.2, 99.0],
            'status': ['OPERATIONAL', 'OPERATIONAL', 'OPERATIONAL', 'FAULT', 'OPERATIONAL']
        }
        self.raw_df = pd.DataFrame(data)
        return self.raw_df

    def transform_data(self):
        """Cleans and transforms data (Silver Layer)."""
        if self.raw_df is None:
            raise ValueError("No data ingested. Call ingest_data() first.")

        logger.info("Starting Silver transformation...")
        
        # 1. Handle missing values (Imputation)
        df = self.raw_df.copy()
        df['temperature'] = df['temperature'].fillna(df['temperature'].mean())
        
        # 2. Feature Engineering: Efficiency Index
        df['efficiency_index'] = (df['temperature'] / df['pressure']) * 100
        
        # 3. Filtering: Remove Faulty records for Silver layer (to be handled in an error-DLQ)
        self.processed_df = df[df['status'] != 'FAULT'].copy()
        
        logger.info(f"Transformation complete. {len(self.processed_df)} records processed.")
        return self.processed_df

    def save_data(self, output_path: str):
        """Saves the processed data."""
        if self.processed_df is None:
            raise ValueError("No data to save.")
        
        logger.info(f"Saving Silver data to {output_path}")
        # In a real scenario, this would write to Delta Lake or Parquet
        self.processed_df.to_csv(output_path, index=False)

if __name__ == "__main__":
    etl = ManufacturingIoTETL("factory_sensors_v1")
    etl.ingest_data()
    etl.transform_data()
    etl.save_data("silver_iot_data.csv")
