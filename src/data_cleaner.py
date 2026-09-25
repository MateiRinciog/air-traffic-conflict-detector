from src.data_fetcher import data_fetch
import pandas as pd

def clean_data():
    aircraft_states = data_fetch()
    aircraft_states_filter = aircraft_states.iloc[: , [0, 1, 5, 6, 7, 8, 9, 10, 11]]
    
    cleaned_data = aircraft_states_filter.copy()
    cleaned_data = cleaned_data.dropna(subset = [0 , 5, 6, 7, 9, 10, 11])
    cleaned_data[1] = cleaned_data[1].str.strip().str.upper()
    cleaned_data = cleaned_data.drop_duplicates(subset = [0])
    cleaned_data = cleaned_data[cleaned_data[8] == False]
    
    return cleaned_data

print(clean_data())