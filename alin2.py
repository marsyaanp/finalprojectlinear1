import streamlit as st
from PIL import Image
import numpy as np
import os

st.set_page_config(page_title="Matrix & Convolution Image Lab", layout="wide")

# ===================== LANGUAGE =====================
lang = st.sidebar.selectbox("Language / Bahasa", ["English", "Indonesia"])

TEXT = {
    "English": {
        "title": "Matrix & Convolution Image Processing Web App",
        "desc": "This web application demonstrates image processing using affine matrices and convolution filters.",
        "upload": "Upload Image",
        "page": "Select Page",
        "geo": "Geometric Transformations",
        "filter": "Image Filtering (Convolution)",
        "bg": "Background Removal",
        "team": "Developer Team",
        "original": "Original Image",
        "result": "Result Image"
    },
    "Indonesia": {
        "title": "Aplikasi Web Pengolahan Citra (Matriks & Konvolusi)",
        "desc": "Aplikasi web ini mendemonstrasikan pengolahan citra menggunakan matriks afin dan filter konvolusi.",
        "upload": "Unggah Gambar",
        "page": "Pilih Halaman",
        "geo": "Transformasi Geometrik",
        "filter": "Filter Citra (Konvolusi)",
        "bg": "Penghapusan Latar Belakang",
        "team": "Anggota Kelompok",
        "original": "Gambar Asli",
        "result": "Hasil"
    }
}

# ===================== UTILITY =====================
def pil_to_np(img):
    return np.array(img.convert("RGBA"))

def np_to_pil(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype("uint8"))

# ===================== CONVOLUTION =====================
def pad_channel(ch, p):
    return np.pad(ch, ((p, p), (p, p)), mode="edge")

def convolve_channel(ch, kernel):
    k = kernel.shape[0]
    p = k // 2
    padded = pad_channel(ch, p)
    out = np.zeros_like(ch, dtype=float)
    for i in range(ch.shape[0]):
        for j in range(ch.shape[1]):
            out[i, j] = np.sum(padded[i:i+k, j:j+k] * kernel)
    return out

def convolve_image(img, kernel):
    out = img.copy().astype(float)
    for c in range(3):
        out[:, :, c] = convolve_channel(img[:, :, c], kernel)
    return np.clip(out, 0, 255)

# ===================== KERNEL =====================
BLUR = (1 / 9) * np.ones((3, 3))
SHARPEN = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])

# ===================== UI =====================
st.title(TEXT[lang]["title"])
st.write(TEXT[lang]["desc"])

page = st.sidebar.selectbox(
    TEXT[lang]["page"],
    [
        TEXT[lang]["geo"],
        TEXT[lang]["filter"],
        TEXT[lang]["bg"],
        TEXT[lang]["team"]
    ]
)

uploaded = st.sidebar.file_uploader(
    TEXT[lang]["upload"],
    type=["png", "jpg", "jpeg"]
)

# ===================== FILTER PAGE =====================
if page == TEXT[lang]["filter"] and uploaded:
    img = Image.open(uploaded).convert("RGBA")
    col1, col2 = st.columns(2)

    col1.image(img, caption=TEXT[lang]["original"], use_container_width=True)

    choice = st.selectbox("Filter", ["Blur", "Sharpen"])
    kernel = BLUR if choice == "Blur" else SHARPEN

    out = convolve_image(pil_to_np(img), kernel)
    col2.image(np_to_pil(out), caption=TEXT[lang]["result"], use_container_width=True)

# ===================== BACKGROUND REMOVAL =====================
elif page == TEXT[lang]["bg"] and uploaded:
    img = Image.open(uploaded).convert("RGBA")
    arr = pil_to_np(img)

    threshold = st.slider("Threshold", 0, 255, 200)
    mask = (
        (arr[:, :, 0] > threshold) &
        (arr[:, :, 1] > threshold) &
        (arr[:, :, 2] > threshold)
    )
    arr[mask, 3] = 0

    st.image(np_to_pil(arr), caption=TEXT[lang]["bg"], use_container_width=True)

# ===================== DEVELOPER TEAM =====================
elif page == TEXT[lang]["team"]:
    st.header(TEXT[lang]["team"])

    members = [
        ("Asyifa Putri", "004202400099", "images/asyifa.jpg"),
        ("Chisya Allyna", "004202400033", "images/chisya.jpg"),
        ("Fladesya Khaluna", "004202400026", "images/fladesya.jpg"),
        ("Marsya Nastasa", "004202400093", "images/marsya.jpg"),
    ]

    cols = st.columns(len(members))
    for col, m in zip(cols, members):
        with col:
            if os.path.exists(m[2]):
                st.image(m[2], use_container_width=True)
            st.markdown(f"**{m[0]}**")
            st.markdown(f"Student ID: {m[1]}")

# ===================== FOOTER =====================
st.markdown("---")
st.caption("Enhanced Progress Report 2 — Matrix & Convolution Image Processing Web App")
