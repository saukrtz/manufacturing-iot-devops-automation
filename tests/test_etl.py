import pytest
import pandas as pd
from src.iot_etl import ManufacturingIoTETL

@pytest.fixture
def etl_instance():
    return ManufacturingIoTETL("test_source")

def test_ingestion(etl_instance):
    df = etl_instance.ingest_data()
    assert not df.empty
    assert 'sensor_id' in df.columns
    assert len(df) == 5

def test_transformation_logic(etl_instance):
    etl_instance.ingest_data()
    df_silver = etl_instance.transform_data()
    
    # Assert FAULT status was filtered out
    assert 'FAULT' not in df_silver['status'].values
    
    # Assert temperature null was imputed
    assert df_silver['temperature'].isnull().sum() == 0
    
    # Assert efficiency index was calculated
    assert 'efficiency_index' in df_silver.columns

def test_transformation_no_data(etl_instance):
    with pytest.raises(ValueError, match="No data ingested"):
        etl_instance.transform_data()
