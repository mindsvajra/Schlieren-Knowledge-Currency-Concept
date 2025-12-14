import streamlit as st
import cv2
import numpy as np
from skimage.filters import sobel
from skimage.measure import shannon_entropy
import imagehash
from PIL import Image

# --- README / Description (displayed in app) ---
st.title("Schlieren Knowledge Currency Platform (Concept)")

st.markdown("""
**This is an incomplete conceptual prototype.**

A local demo exploring the idea of rewarding novel contributions in schlieren photography of fluid flows.

Users upload images → compute perceptual hash for uniqueness → analyze edge complexity & entropy as "novelty score" → mock reward in "Knowledge Coins" (with PoW placeholder).

No persistence, no real blockchain, no leaderboard. Purely philosophical/technical experiment.

Inspired by the beauty of invisible flows made visible.
""")

st.info("Upload schlieren images of convection, shock waves, heat plumes, etc. for best 'rewards'.")

# Session state for "database" of hashes
if 'uploaded_hashes' not in st.session_state:
    st.session_state.uploaded_hashes = []

# Upload
uploaded_file = st.file_uploader("Upload a Schlieren Image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    # Load image
    image = Image.open(uploaded_file)
    img_cv = cv2.imdecode(np.frombuffer(uploaded_file.getvalue(), np.uint8), cv2.IMREAD_COLOR)
    img_gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

    col1, col2 = st.columns(2)
    with col1:
        st.image(image, caption="Original Uploaded Image", use_column_width=True)

    # 1. Perceptual hash for uniqueness
    phash = imagehash.phash(image)
    hash_str = str(phash)

    # Check duplicates (simple hamming distance < 10)
    is_duplicate = False
    for existing in st.session_state.uploaded_hashes:
        if phash - existing < 10:
            is_duplicate = True
            break

    if is_duplicate:
        st.warning(f"Similar image already uploaded (pHash: {hash_str})")
    else:
        st.success(f"Unique image! pHash: {hash_str}")
        st.session_state.uploaded_hashes.append(phash)

    # 2. Edge detection & entropy for "novelty"
    edges = sobel(img_gray)
    entropy = shannon_entropy(img_gray)

    with col2:
        st.image(edges, caption="Edge Detection (Sobel)", clamp=True, use_column_width=True)

    st.write(f"Image Entropy (information density): **{entropy:.4f}**")
    st.write(f"Edge intensity mean: **{np.mean(edges):.4f}**")

    # Mock novelty score (higher entropy + edges = more "novel")
    novelty_score = entropy * np.mean(edges) * 1000  # arbitrary scaling
    st.metric("Novelty Score", f"{novelty_score:.2f}")

    # Mock reward
    coins = int(novelty_score / 50)  # arbitrary
    st.success(f"Mock Knowledge Coins Rewarded: **{coins} KC** 🌊")

    # Placeholder for PoW
    st.code("""
    # TODO (concept): Simple Proof-of-Work
    """)

    st.caption("All data is session-only. Refresh to reset.")


