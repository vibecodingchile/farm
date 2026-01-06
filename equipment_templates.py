
BRANDS = [
    "Interheat",
    "Growket–Symaga",
    "Kromschroeder",
    "Tigsa–PGSaludables",
]

METRICS_CATALOG = {
    "temp_c": {"label": "Temperatura", "unit": "°C"},
    "hum_pct": {"label": "Humedad", "unit": "%"},
    "co2_ppm": {"label": "CO₂", "unit": "ppm"},
    "nh3_ppm": {"label": "NH₃ / Amoníaco", "unit": "ppm"},
    "water_lpm": {"label": "Flujo de agua", "unit": "L/min"},
    "silo_level_pct": {"label": "Nivel de silo", "unit": "%"},
    "feed_motor_current_a": {"label": "Corriente motor", "unit": "A"},
    "gas_pressure_bar": {"label": "Presión de gas", "unit": "bar"},
}

TEMPLATES = {
    "Interheat": {
        "categories": ["Climatización", "Calefacción"],
        "metrics": ["temp_c", "hum_pct"],
        "checklist": [
            "Revisión sensores",
            "Verificación relés",
            "Chequeo setpoints",
        ],
    },
    "Growket–Symaga": {
        "categories": ["Alimentación", "Silos"],
        "metrics": ["silo_level_pct", "feed_motor_current_a"],
        "checklist": [
            "Revisión espiral",
            "Chequeo motor",
            "Inspección atascos",
        ],
    },
    "Kromschroeder": {
        "categories": ["Gas", "Quemadores"],
        "metrics": ["gas_pressure_bar"],
        "checklist": [
            "Revisión presión gas",
            "Chequeo válvulas",
            "Prueba de seguridad",
        ],
    },
    "Tigsa–PGSaludables": {
        "categories": ["Sanidad", "Bioseguridad"],
        "metrics": [],
        "checklist": [
            "Control stock insumos",
            "Registro tratamientos",
            "Chequeo bioseguridad",
        ],
    },
}
