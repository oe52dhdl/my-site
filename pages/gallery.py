from pathlib import Path
import streamlit as st

st.title("갤러리")
image_dir = Path(__file__).parent.parent / "images"
images = sorted(p for p in image_dir.iterdir() if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg"}) if image_dir.is_dir() else []
columns = st.columns(3)
for index, image in enumerate(images):
    columns[index % 3].image(str(image), caption=image.name, use_container_width=True)
if not images:
    st.info("images 폴더에 PNG 또는 JPG 이미지를 넣어 주세요.")