
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# --------------------------------------------------
# CONFIGURACIÓN GENERAL
# --------------------------------------------------

st.set_page_config(
    page_title="Estimación del precio de venta de vehículos usados",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

RUTA_MODELO = Path(__file__).parent / "modelo_random_forest.joblib"


# --------------------------------------------------
# ESTILOS VISUALES
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FB;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    .hero {
        background: linear-gradient(120deg, #172554 0%, #312E81 55%, #6D28D9 100%);
        padding: 2rem 2.2rem;
        border-radius: 18px;
        color: white;
        margin-bottom: 1.5rem;
    }

    .hero h1 {
        color: white;
        font-size: 2.1rem;
        margin-bottom: 0.4rem;
    }

    .hero p {
        color: #E0E7FF;
        font-size: 1rem;
        margin-bottom: 0;
    }

    .section-title {
        color: #1E293B;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 0.5rem;
        margin-bottom: 0.3rem;
    }

    .section-description {
        color: #64748B;
        font-size: 0.9rem;
        margin-bottom: 1rem;
    }

    div[data-testid="stForm"] {
        background-color: white;
        padding: 1.5rem;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #4F46E5, #7C3AED);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.2rem;
        font-weight: 700;
        width: 100%;
        min-height: 3rem;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        color: white;
        border: none;
        background: #4338CA;
    }

    .result-card {
        background: white;
        border: 1px solid #DDD6FE;
        border-left: 6px solid #6D28D9;
        border-radius: 16px;
        padding: 1.5rem;
        margin-top: 1.5rem;
    }

    .result-label {
        color: #64748B;
        font-size: 0.95rem;
        font-weight: 600;
    }

    .result-price {
        color: #4F46E5;
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0.3rem 0;
    }

    .footer {
        color: #94A3B8;
        font-size: 0.8rem;
        text-align: center;
        margin-top: 2.5rem;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 1rem;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CARGA DEL MODELO
# --------------------------------------------------

@st.cache_resource
def cargar_modelo():
    return joblib.load(RUTA_MODELO)


# --------------------------------------------------
# ENCABEZADO
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🚗 AndesRetail | Valoración de vehículos</h1>
    <p>
        Estima el precio de un vehículo usado mediante un modelo
        de Machine Learning entrenado con datos históricos.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Características del vehículo</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Ingresa la información del vehículo para obtener una estimación de su precio.'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# FORMULARIO DE ENTRADA
# --------------------------------------------------

with st.form("formulario_vehiculo"):

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("#### 🚘 Información general")

        manufacturer = st.selectbox(
            "Fabricante",
            [
                "CHEVROLET", "FORD", "HYUNDAI",
                "MERCEDES-BENZ", "Otros fabricantes", "TOYOTA"
            ]
        )

        prod_year = st.number_input(
            "Año de fabricación",
            min_value=1990,
            max_value=2026,
            value=2020,
            step=1
        )

        category = st.selectbox(
            "Categoría del vehículo",
            [
                "Cabriolet", "Coupe", "Goods wagon", "Hatchback",
                "Jeep", "Limousine", "Microbus", "Minivan",
                "Pickup", "Sedan", "Universal"
            ]
        )

        leather = st.selectbox(
            "Interior en cuero",
            ["Yes", "No"],
            format_func=lambda x: "Sí" if x == "Yes" else "No"
        )

        fuel_type = st.selectbox(
            "Tipo de combustible",
            [
                "CNG", "Diesel", "Hybrid", "LPG",
                "Petrol", "Plug-in Hybrid"
            ],
            format_func=lambda x: {
                "CNG": "Gas natural comprimido (CNG)",
                "Diesel": "Diésel",
                "Hybrid": "Híbrido",
                "LPG": "Gas licuado (LPG)",
                "Petrol": "Gasolina",
                "Plug-in Hybrid": "Híbrido enchufable"
            }[x]
        )

        mileage = st.number_input(
            "Kilometraje (km)",
            min_value=0,
            max_value=1000000,
            value=50000,
            step=1000
        )

        cylinders = st.selectbox(
            "Número de cilindros",
            [2, 3, 4, 5, 6, 8, 10, 12],
            index=2
        )

    with col2:
        st.markdown("#### ⚙️ Especificaciones")

        gearbox = st.selectbox(
            "Tipo de caja de cambios",
            ["Automatic", "Manual", "Tiptronic", "Variator"],
            format_func=lambda x: {
                "Automatic": "Automática",
                "Manual": "Manual",
                "Tiptronic": "Tiptronic",
                "Variator": "Variador"
            }[x]
        )

        drive_wheels = st.selectbox(
            "Tracción",
            ["4x4", "Front", "Rear"],
            format_func=lambda x: {
                "4x4": "4x4",
                "Front": "Delantera",
                "Rear": "Trasera"
            }[x]
        )

        doors = st.selectbox(
            "Número de puertas",
            ["2-3", "4-5", ">5"],
            format_func=lambda x: {
                "2-3": "2 a 3 puertas",
                "4-5": "4 a 5 puertas",
                ">5": "Más de 5 puertas"
            }[x]
        )

        wheel = st.selectbox(
            "Posición del volante",
            ["Left wheel", "Right wheel"],
            format_func=lambda x: {
                "Left wheel": "Izquierda",
                "Right wheel": "Derecha"
            }[x]
        )

        color = st.selectbox(
            "Color",
            [
                "Black", "Blue", "Grey", "Otros colores",
                "Silver", "White"
            ],
            format_func=lambda x: {
                "Black": "Negro",
                "Blue": "Azul",
                "Grey": "Gris",
                "Otros colores": "Otros colores",
                "Silver": "Plateado",
                "White": "Blanco"
            }[x]
        )

        engine_capacity = st.number_input(
            "Capacidad del motor (litros)",
            min_value=0.5,
            max_value=10.0,
            value=2.0,
            step=0.1,
            format="%.1f"
        )

        has_turbo = st.selectbox(
            "¿Tiene motor turbo?",
            [0, 1],
            format_func=lambda x: "Sí" if x == 1 else "No"
        )

    st.markdown("---")

    submitted = st.form_submit_button(
        "✨ Estimar precio del vehículo"
    )


# --------------------------------------------------
# PREDICCIÓN
# --------------------------------------------------

if submitted:

    try:
        modelo = cargar_modelo()

        # Construir el registro con los nombres y el orden
        # de las variables utilizadas durante el entrenamiento.
        datos_vehiculo = pd.DataFrame([{
            "Manufacturer": manufacturer,
            "Prod. year": int(prod_year),
            "Category": category,
            "Leather interior": leather,
            "Fuel type": fuel_type,
            "Mileage": int(mileage),
            "Cylinders": int(cylinders),
            "Gear box type": gearbox,
            "Drive wheels": drive_wheels,
            "Doors": doors,
            "Wheel": wheel,
            "Color": color,
            "Engine_capacity": float(engine_capacity),
            "Has_Turbo": int(has_turbo)
        }])

        columnas_esperadas = [
            "Manufacturer", "Prod. year", "Category",
            "Leather interior", "Fuel type", "Mileage",
            "Cylinders", "Gear box type", "Drive wheels",
            "Doors", "Wheel", "Color", "Engine_capacity",
            "Has_Turbo"
        ]

        datos_vehiculo = datos_vehiculo[columnas_esperadas]

        # El pipeline realiza internamente el preprocesamiento.
        precio_estimado = float(modelo.predict(datos_vehiculo)[0])

        st.markdown("""
        <div class="result-card">
            <div class="result-label">Precio estimado del vehículo</div>
        """, unsafe_allow_html=True)

        st.markdown(
            f'<div class="result-price">USD {precio_estimado:,.2f}</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
            <div style="color:#64748B; font-size:0.85rem;">
                Estimación generada por el modelo Random Forest de AndesRetail.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("#### Resumen del vehículo")

        resumen_col1, resumen_col2, resumen_col3 = st.columns(3)

        resumen_col1.metric("Fabricante", manufacturer)
        resumen_col2.metric("Año", str(int(prod_year)))
        resumen_col3.metric("Kilometraje", f"{int(mileage):,} km")

        # Descargar el resultado de la predicción.
        resultado = datos_vehiculo.copy()
        resultado["Precio estimado (USD)"] = precio_estimado

        st.download_button(
            label="⬇️ Descargar resultado en CSV",
            data=resultado.to_csv(index=False).encode("utf-8-sig"),
            file_name="prediccion_vehiculo.csv",
            mime="text/csv"
        )

        st.info(
            "Esta cifra es una estimación generada por el modelo. "
            "No constituye una cotización comercial ni garantiza "
            "el precio real de venta del vehículo."
        )

    except FileNotFoundError:
        st.error(
            "No se encontró el archivo del modelo. "
            "Verifica que modelo_random_forest.joblib esté "
            "en la misma carpeta que app.py."
        )

    except Exception as error:
        st.error(f"No fue posible generar la predicción: {error}")


# --------------------------------------------------
# PIE DE PÁGINA
# --------------------------------------------------

st.markdown("""
<div class="footer">
    Trabajo final · Proyecto académico de Análisis de datos con inteligencia artificial
    <br>
    Modelo predictivo: Random Forest Regressor
    <br>
    Valeria Zuluaga Alzate
</div>
""", unsafe_allow_html=True)
