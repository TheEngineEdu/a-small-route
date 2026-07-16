from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Fast-Route API", description="Own API for optimized route calculation")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RouteRequest(BaseModel):
    start_lat: float
    start_lon: float
    end_lat: float
    end_lon: float

@app.post("/calculate-route")
async def calculate_route(data: RouteRequest):
    mock_route = [
        [data.start_lat, data.start_lon],
        [data.end_lat, data.end_lon]
    ]
    return {
        "status": "success",
        "distance_meters": 1250.0,
        "coordinates": mock_route
    }