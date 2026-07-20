from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contextlib import asynccontextmanager
import backend.router as router  


@asynccontextmanager
async def lifespan(app: FastAPI):
    print(" Starting server. Preparing geographic graph...")
    router.load_graph()
    print("Graph ready to receive routing requests.")
    yield
    print(" Shutting down server.")

app = FastAPI(
    title="Fast-Route API", 
    description="API of optimization of geographic routes with OSMnx and NetworkX",
    lifespan=lifespan
)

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
    algorithm: str = "dijkstra"

@app.post("/calculate-route")
async def calculate_route(data: RouteRequest):
    if not (-13.0 <= data.start_lat <= -11.0) or not (-78.0 <= data.start_lon <= -76.0):
        raise HTTPException(status_code=400, detail="Coordinates outside the allowed range for Metropolitan Lima.")

    result = router.calculate_shortest_path(
        start_lat=data.start_lat,
        start_lon=data.start_lon,
        end_lat=data.end_lat,
        end_lon=data.end_lon,
        algorithm=data.algorithm
    )
    
    if result["status"] == "error":
        raise HTTPException(status_code=404, detail=result["message"])
        
    return result