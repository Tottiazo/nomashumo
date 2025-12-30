import streamlit as st
from datetime import datetime
import time

# 1. CONFIGURACIÓN DE LA PÁGINA (ESTO DEBE IR PRIMERO)
st.set_page_config(page_title="Vida Sin Humo Pro", page_icon="🚭", layout="centered")

# 2. LOGO Y CONFIGURACIÓN EN LA BARRA LATERAL
url_logo = "https://cdn-icons-png.flaticon.com/512/2555/2555001.png"
st.sidebar.image(url_logo, width=120)
st.sidebar.title("Configuración")

with st.sidebar:
    st.subheader("Tus Datos")
    fecha_u = st.date_input("Día del último cigarro", datetime(2024, 1, 1))
    hora_u = st.time_input("Hora exacta")
    precio_paq = st.number_input("Precio del paquete (€)", value=5.50)
    cig_dia = st.number_input("Cigarros al día", value=20, step=1)
    
    st.write("---")
    st.info("💡 Consejo: Instala esta web como App en tu móvil usando el menú del navegador.")

# 3. LÓGICA DE CÁLCULO
fecha_inicio = datetime.combine(fecha_u, hora_u)
ahora = datetime.now()
dif = ahora - fecha_inicio
segundos_totales = dif.total_seconds()

if segundos_totales < 0:
    st.title("🚭 Vida Sin Humo")
    st.warning("Esa fecha aún no ha llegado. ¡Selecciona cuándo dejaste de fumar!")
else:
    dias = dif.days
    horas, rem = divmod(dif.seconds, 3600)
    minutos, segundos = divmod(rem, 60)
    
    # Cálculos económicos y de salud
    cigarros_no_fumados = int((segundos_totales / 86400) * cig_dia)
    dinero_ahorrado = (cigarros_no_fumados / 20) * precio_paq

    # 4. DISEÑO DE LA PANTALLA PRINCIPAL
    st.title("🚭 Mi Vida Sin Humo")
    
    # Métricas de impacto rápido
    col1, col2 = st.columns(2)
    col1.metric("Tiempo Libre", f"{dias}d {horas}h {minutos}m")
    col2.metric("Dinero Ahorrado", f"{dinero_ahorrado:.2f} €")

    st.success(f"💪 Has evitado fumar **{cigarros_no_fumados}** cigarrillos.")

    # 5. BARRAS DE PROGRESO DE SALUD
    st.subheader("🏥 Recuperación de tu cuerpo")
    
    # Lista de hitos (Tiempo en días, Nombre del hito)
    hitos = [
        (1, "Pulmones: Limpieza inicial"),
        (7, "Gusto y Olfato: Mejora notable"),
        (30, "Respiración: Aumento de capacidad"),
        (90, "Circulación: Sangre más fluida"),
        (365, "Corazón: Riesgo reducido al 50%")
    ]

    for dias_hitos, nombre in hitos:
        progreso = min(dias / dias_hitos, 1.0)
        label = f"✅ {nombre}" if progreso >= 1.0 else f"⏳ {nombre} ({int(progreso*100)}%)"
        st.write(label)
        st.progress(progreso)

    # 6. BOTÓN DE PÁNICO
    st.write("---")
    if st.button("🆘 ¡TENGO GANAS DE FUMAR!"):
        st.error("¡ALTO! Bebe un vaso de agua fría y respira hondo 10 veces.")
        st.balloons()
        st.write("👉 **El deseo solo dura 5 minutos.** ¡No te rindas ahora!")

    # 7. NOTIFICACIÓN TOAST (SUENA/VIBRA AL CARGAR)
    if dias >= 1:
        st.toast(f"¡Increíble! Ya llevas {dias} días ganando vida.", icon="🔥")

# Bucle para actualizar el tiempo real cada minuto (opcional para que no consuma mucho)
time.sleep(1)