# Schlieren Knowledge Currency Platform (Concept)

**An incomplete, local-only prototype exploring the alchemical intersection of fluid dynamics, perceptual hashing, and mock knowledge economies.**

Schlieren photography reveals the invisible — density gradients in air, heat rising from skin, shock diamonds from a bullet's wake. These images are direct evidence of hidden flows shaping the world.

This project asks a simple, heretical question:  
What if novel contributions to visualizing the unseen were rewarded like scarce digital assets?

### Features (what exists)
- Upload schlieren images (PNG/JPG)
- Compute perceptual hash (pHash) for basic uniqueness detection
- Analyze edge complexity (Sobel) and Shannon entropy as proxy for "visual novelty"
- Issue arbitrary "Knowledge Coins" based on a mock scoring formula
- Purely local Streamlit app — no database, no persistence, no blockchain
- Deliberately incomplete (PoW is a commented placeholder)

### Why "(Concept)"?
This is not a product, not a token, not a dApp.  
It is a provocation wrapped in code.

A thought experiment: in a world drowning in derivative images, could technical novelty in observing physical reality become a form of currency?  
The answer here is "no" — but the question remains sharp.

### Run locally
```bash
pip install streamlit opencv-python numpy scikit-image pillow imagehash
streamlit run app.py