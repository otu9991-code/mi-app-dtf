import streamlit as st
from PIL import Image, ImageEnhance
import io

st.set_page_config(page_title="DTF Prep Tool", layout="centered")

st.title("🖨️ DTF Image Prep Tool")
st.write("Ajusta resolución a 300 DPI y prepara tus imágenes para impresión.")

uploaded_file = st.file_uploader("Sube tu imagen (PNG o JPG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    input_image = Image.open(uploaded_file)
    st.image(input_image, caption="Imagen Original", use_column_width=True)
    
    st.subheader("Opciones de Edición DTF")
    
    # Brillo y Contraste
    brillo = st.slider("Ajustar Brillo", 0.5, 1.5, 1.0)
    contraste = st.slider("Ajustar Contraste", 0.5, 1.5, 1.0)
    
    enhancer_b = ImageEnhance.Brightness(input_image)
    img_processed = enhancer_b.enhance(brillo)
    
    enhancer_c = ImageEnhance.Contrast(img_processed)
    img_processed = enhancer_c.enhance(contraste)
    
    st.image(img_processed, caption="Imagen Procesada", use_column_width=True)
    
    # Preparar PNG 300 DPI
    img_byte_arr = io.BytesIO()
    # Convertir a RGB o RGBA según corresponda
    if img_processed.mode in ("RGBA", "P"):
        img_processed.save(img_byte_arr, format='PNG', dpi=(300, 300))
    else:
        img_processed.convert("RGB").save(img_byte_arr, format='PNG', dpi=(300, 300))
        
    img_byte_arr = img_byte_arr.getvalue()
    
    st.download_button(
        label="⬇️ Descargar PNG 300 DPI para DTF",
        data=img_byte_arr,
        file_name="imagen_dtf_300dpi.png",
        mime="image/png"
    )
    
