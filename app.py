import streamlit as st
from PIL import Image, ImageEnhance
import io

st.set_page_config(page_title="DTF Prep Tool", layout="centered")

st.title("🖨️ DTF Image Prep Tool")
st.write("Quita fondos claros/blancos, ajusta brillo y exporta a 300 DPI para impresión.")

uploaded_file = st.file_uploader("Sube tu imagen (PNG o JPG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Abrir la imagen en formato RGBA (con canal de transparencia)
    input_image = Image.open(uploaded_file).convert("RGBA")
    st.image(input_image, caption="Imagen Original", use_container_width=True)
    
    st.markdown("---")
    st.subheader("1. Opciones de Fondo y Color")
    
    # Opción para convertir el fondo blanco/claro en transparente
    quitar_blanco = st.checkbox("Quitar fondo blanco / claro automáticamente")
    tolerancia = st.slider("Sensibilidad de eliminación (Tolerancia de blanco)", 1, 255, 200)
    
    img_work = input_image.copy()
    
    if quitar_blanco:
        datas = img_work.getdata()
        newData = []
        for item in datas:
            # Si los valores R, G, B superan la tolerancia, lo hacemos transparente (Alpha = 0)
            if item[0] > tolerancia and item[1] > tolerancia and item[2] > tolerancia:
                newData.append((255, 255, 255, 0))
            else:
                newData.append(item)
        img_work.putdata(newData)
    
    # Ajustes visuales adicionales
    brillo = st.slider("Ajustar Brillo", 0.5, 1.5, 1.0)
    contraste = st.slider("Ajustar Contraste", 0.5, 1.5, 1.0)
    
    enhancer_b = ImageEnhance.Brightness(img_work)
    img_processed = enhancer_b.enhance(brillo)
    
    enhancer_c = ImageEnhance.Contrast(img_processed)
    img_processed = enhancer_c.enhance(contraste)
    
    st.image(img_processed, caption="Imagen Procesada (Transparente)", use_container_width=True)
    
    st.markdown("---")
    st.subheader("2. Exportar Archivo")
    
    # Generar el buffer de descarga PNG con 300 DPI
    buffer = io.BytesIO()
    img_processed.save(buffer, format="PNG", dpi=(300, 300))
    byte_data = buffer.getvalue()
    
    st.download_button(
        label="⬇️ Descargar PNG Transparente 300 DPI",
        data=byte_data,
        file_name="diseno_dtf_300dpi.png",
        mime="image/png"
    )
    
