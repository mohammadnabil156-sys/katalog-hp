import streamlit as st
import pandas as pd

st.set_page_config(page_title="Katalog HP", page_icon="📱", layout="centered")
st.title("📱 Katalog Smartphone Terbaru")

try:
    df = pd.read_csv('data_hp1.csv')
    
    # JURUS SAKTI: Menghapus spasi di awal/akhir nama kolom secara otomatis
    df.columns = df.columns.str.strip()
    
    for index, row in df.iterrows():
        with st.container():
            st.subheader(row['nama'])
            
            # Menampilkan foto
            try:
                st.image(row['foto'].strip(), use_container_width=True)
            except:
                st.warning(f"Foto {row['foto']} tidak ketemu.")
            
            col1, col2 = st.columns(2)
            # Sekarang 'kategori' akan terbaca meskipun di CSV ada spasinya
            col1.metric("Harga", f"Rp {row['harga']}")
            col2.info(f"📁 **Kategori:** {row['kategori']}")
            
            st.write(f"🔢 **Stok:** {row['stok']} | ✅ **Status:** {row['status']}")
            st.divider()

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")