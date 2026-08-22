import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración básica de la página
st.set_page_config(page_title="Cuadro de Mandos de Vehículos", layout="wide")

# Encabezado principal
st.header("Análisis del Mercado de Venta de Coches")

# Lectura de los datos
@st.cache_data
def load_data():
    return pd.read_csv('vehicles_us.csv')

try:
    car_data = load_data()
    st.write("Vista previa de los datos de anuncios:")
    st.dataframe(car_data.head())

    st.write("---")
    st.subheader("Visualizaciones Interactivas")

    # Opción 1: Histograma
    build_histogram = st.checkbox('Construir un histograma del odómetro')
    if build_histogram:
        st.write('Distribución del kilometraje (odómetro) de los vehículos anunciados:')
        fig_hist = px.histogram(car_data, x="odometer", nbins=50, title="Distribución del Odómetro")
        st.plotly_chart(fig_hist, use_container_width=True)

    # Opción 2: Gráfico de dispersión
    build_scatter = st.checkbox('Construir un gráfico de dispersión (Precio vs Odómetro)')
    if build_scatter:
        st.write('Relación entre el precio de venta y el kilometraje registrado:')
        fig_scatter = px.scatter(car_data, x="odometer", y="price", title="Precio vs Kilometraje", opacity=0.4)
        st.plotly_chart(fig_scatter, use_container_width=True)

except FileNotFoundError:
    st.error("No se encontró el archivo 'vehicles_us.csv'. Asegúrate de que esté en la raíz del proyecto.")