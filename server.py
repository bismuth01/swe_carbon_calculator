from typing import Union

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel

from utils import random_emission_factor
from data_struct import Factors

class InputDetails(BaseModel):
    city: str
    electricity: float
    waste: float
    transport: float

app = FastAPI()

origin = ["*"]

app.add_middleware(CORSMiddleware, allow_origins=origin, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

CITY_EMISSION_FACTORS = {}

@app.get('/')
def status():
    return {"status": "Running"}

@app.get('/test_factors')
def test_factors():
    electricity_factor = random_emission_factor()
    waste_factor = random_emission_factor()
    transport_factor = random_emission_factor()

    return { "electricity": electricity_factor,
            "waste": waste_factor,
            "transport": transport_factor
            }

@app.get('/emission_factors')
def get_emission_factors():
    return CITY_EMISSION_FACTORS

@app.post('/emissions')
def calculate_emissions(inputDetails: InputDetails):
    if not inputDetails.city in CITY_EMISSION_FACTORS:
        electricity_factor = random_emission_factor()
        waste_factor = random_emission_factor()
        transport_factor = random_emission_factor()

        CITY_EMISSION_FACTORS[inputDetails.city] = Factors(electricity_factor=electricity_factor, waste_factor=waste_factor, transport_factor=transport_factor)

    return { "electricity": CITY_EMISSION_FACTORS[inputDetails.city].electricity_factor * inputDetails.electricity,
            "waste": CITY_EMISSION_FACTORS[inputDetails.city].waste_factor * inputDetails.waste,
            "transport": CITY_EMISSION_FACTORS[inputDetails.city].transport_factor * inputDetails.transport
            }