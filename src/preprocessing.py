import numpy as np
import pandas as pd


def select_year_month_from_weather_data(weather_data: pd.DataFrame, year: int, month: int) -> pd.DataFrame:
    weather_data["time"] = pd.to_datetime(weather_data["time"], errors="coerce") # Coerce error sets invalid parsing to NaT
    data_for_year_month = weather_data[(weather_data["time"].dt.year == year) & (weather_data["time"].dt.month == month)]

    return data_for_year_month

def select_year_month_from_taxi_data(taxi_data: pd.DataFrame, year: int, month: int) -> pd.DataFrame:
    taxi_data["tpep_pickup_datetime"] = pd.to_datetime(taxi_data["tpep_pickup_datetime"], errors="coerce")
    data_for_year_month = taxi_data[
        (taxi_data["tpep_pickup_datetime"].dt.year == year) &
        (taxi_data["tpep_pickup_datetime"].dt.month == month) &
        (taxi_data["tpep_dropoff_datetime"].dt.year == year) &
        (taxi_data["tpep_dropoff_datetime"].dt.month == month)  
    ]
    return data_for_year_month

def ensure_consistent_time_format(taxi_data: pd.DataFrame, weather_data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    taxi_data["tpep_pickup_datetime"] = pd.to_datetime(taxi_data["tpep_pickup_datetime"], errors="coerce")
    taxi_data["tpep_dropoff_datetime"] = pd.to_datetime(taxi_data["tpep_dropoff_datetime"], errors="coerce")
    weather_data["time"] = pd.to_datetime(weather_data["time"], errors="coerce")

    taxi_data["hour"] = taxi_data["tpep_pickup_datetime"].dt.floor("h")
    weather_data["hour"] = weather_data["time"].dt.floor("h")

    return taxi_data, weather_data

def clean_dataset(dataset: pd.DataFrame) -> pd.DataFrame:
    return dataset.dropna().drop_duplicates()