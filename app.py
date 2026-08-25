import streamlit as st
from rembg import remove
from PIL import Image
import io
import os
import subprocess

st.set_page_config(page_title="DTF Prep Tool", layout="centered")

st.title("🖨️ DTF Image Prep Tool")
st.write("Quita fondos, ajusta resolución a 300 DPI y vectoriza fácilmente.")

uploaded_file = st.file_uploader("Sube tu imagen (PNG o JPG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    input_image = Image.open(uploaded_file)
    st.image(input_image, caption="Imagen Original", use_column_width=True)
    
    st.subheader("1. Eliminar Fondo")
    if st.button("Quitar Fondo"):
        with st.spinner("Procesando..."):
            output_image = remove(input_image)
            st.session_state['no_bg'] = output_image
            st.success("¡Fondo eliminado!")

    if 'no_bg' in st.session_state:
        st.image(st.session_state['no_bg'], caption="Sin Fondo (PNG Transparente)", use_column_width=True)
        
        # Preparar PNG 300 DPI
        img_byte_arr = io.BytesIO()
        st.session_state['no_bg'].save(img_byte_arr, format='PNG', dpi=(300, 300))
        img_byte_arr = img_byte_arr.getvalue()
        
        st.download_button(
            label="⬇️ Descargar PNG 300 DPI",
            data=img_byte_arr,
            file_name="imagen_dtf_300dpi.png",
            mime="image/png"
        )
        
        st.markdown("---")
        st.subheader("2. Vectorizar (SVG)")
        if st.button("Convertir a Vector"):
            with st.spinner("Vectorizando..."):
                # Convertir a blanco y negro temporal para Potrace
                bw_img = st.session_state['no_bg'].convert("L").point(lambda p: 255 if p > 128 else 0)
                bw_img.save("temp.bmp")
                
                # Ejecutar Potrace
                subprocess.run(["potrace", "temp.bmp", "-s", "-o", "output.svg"])
                
                if os.path.exists("output.svg"):
                    with open("output.svg", "rb") as svg_file:
                        svg_data = svg_file.read()
                    
                    st.download_button(
                        label="⬇️ Descargar SVG Vectorial",
                        data=svg_data,
                        file_name="imagen_vectorial.svg",
                        mime="image/svg+xml"
                    )
                    os.remove("temp.bmp")
                    os.remove("output.svg")
