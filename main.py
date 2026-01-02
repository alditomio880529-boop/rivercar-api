from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="RiverCar API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def inicio():
    return {"estado": "RiverCar API activa"}

@app.get("/consulta/placa/{placa}")
def consultar_placa(placa: str):
    return {
        "placa": placa.upper(),
        "tipo_vehiculo": "Automóvil",
        "soat": "VIGENTE",
        "aseguradora": "RIMAC",
        "revision_tecnica": "VIGENTE",
        "papeletas": "NO",
        "fuente": "Consulta pública demo"
    }

@app.get("/consulta/dni/{dni}")
def consultar_dni(dni: str):
    return {
        "dni": dni,
        "licencia": "A-I",
        "estado": "VIGENTE",
        "restricciones": "NINGUNA",
        "fuente": "Consulta pública demo"
    }
