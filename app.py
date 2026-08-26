import streamlit as st
from PIL import Image, ImageEnhance
import io

st.set_page_config(page_title="DTF Prep Tool", layout="centered")

st.title("🖨️ DTF Image Prep Tool")
st.write("Limpia fondos sucios, ajusta brillo y exporta a 300 DPI.")

uploaded_file = st.file_uploader("Sube tu imagen (PNG o JPG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    input_image = Image.open(uploaded_file).convert("RGBA")
    st.image(input_image, caption="Imagen Original", use_container_width=True)
    
    st.markdown("---")
    st.subheader("1. Limpieza de Fondo Sucio")
    
    # Control deslizante para eliminar tonos claros/grises del fondo
    umbral_limpieza = st.slider("Sensibilidad para borrar fondo (Eliminar grises/claros)", 100, 255, 200)
    
    img_work = input_image.copy()
    datas = img_work.getdata()
    newData = []
    
    for item in datas:
        # Si el píxel es muy claro o grisáceo (cercano al fondo sucio), se vuelve transparente
        if item[0] > umbral_limpieza and item[1] > umbral_limpieza and item[2] > umbral_limpieza:
            newData.append((255, 255, 255, 0))
        else:
            newData.append(item)
            
    img_work.putdata(newData)
    
    # Ajustes de contraste para resaltar el diseño principal
    brillo = st.slider("Ajustar Brillo", 0.5, 1.5, 1.0)
    contraste = st.slider("Ajustar Contraste", 0.5, 1.5, 1.0)
    
    enhancer_b = ImageEnhance.Brightness(img_work)
    img_processed = enhancer_b.enhance(brillo)
    
    enhancer_c = ImageEnhance.Contrast(img_processed)
    img_processed = enhancer_c.enhance(contraste)
    
    st.image(img_processed, caption="Imagen Procesada", use_container_width=True)
    
    st.markdown("---")
    st.subheader("2. Exportar")
    
    buffer = io.BytesIO()
    img_processed.save(buffer, format="PNG", dpi=(300, 300))
    byte_data = buffer.getvalue()
    
    st.download_button(
        label="⬇️ Descargar PNG Transparente 300 DPI",
        data=byte_data,
        file_name="diseno_dtf_300dpi.png",
        mime="image/png"
    )
    
