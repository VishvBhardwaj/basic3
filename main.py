import cv2
import numpy as np
import streamlit as st

st.set_page_config(page_title="OpenCV Image Editor", layout="wide")
st.title("OpenCV Image Editor")

# 1. Load image (supports both file uploader and your local default image)
uploaded_file = st.file_uploader(
    "Upload an image (or leave empty to use default)",
    type=["png", "jpg", "jpeg"],
)

if uploaded_file is not None:
  # Convert uploaded bytes to OpenCV BGR format
  file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
  img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
else:
  img = cv2.imread(
      r"C:\Users\Vishu Bhardwaj\Downloads\Gemini_Generated_Image_14iw4614iw4614iw.png"
  )

if img is None:
  st.error(
      "Image not found! Please upload an image above or check your file path."
  )
  st.stop()

h, w, _ = img.shape

# 2. Menu inside a bordered box
with st.container(border=True):
  st.subheader("Main Menu")
  choice = st.radio(
      "Choose an operation:",
      ["Original Image", "1. Crop Image", "2. Change Color (Grayscale)", "3. Flip Image"],
      horizontal=True,
  )

# 3. Process based on selected option
result_img = img.copy()

if choice == "1. Crop Image":
  with st.container(border=True):
    st.write("Adjust crop boundaries:")
    col1, col2 = st.columns(2)
    with col1:
      y_range = st.slider("Height (Y-axis)", 0, h, (100, min(300, h)))
    with col2:
      x_range = st.slider("Width (X-axis)", 0, w, (100, min(300, w)))

  result_img = img[y_range[0] : y_range[1], x_range[0] : x_range[1]]

elif choice == "2. Change Color (Grayscale)":
  result_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

elif choice == "3. Flip Image":
  flip_dir = st.selectbox(
      "Flip direction:",
      options=[("Horizontal (1)", 1), ("Vertical (0)", 0), ("Both (-1)", -1)],
      format_func=lambda x: x[0],
  )
  result_img = cv2.flip(img, flip_dir[1])

# 4. Display Original vs. Edited side-by-side in bordered boxes
col_left, col_right = st.columns(2)

with col_left:
  with st.container(border=True):
    st.subheader("Original")
    # Convert BGR to RGB for proper colors in Streamlit
    st.image(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), use_container_width=True)

with col_right:
  with st.container(border=True):
    st.subheader("Output")
    if len(result_img.shape) == 2:
      # Grayscale image (2D array)
      st.image(result_img, use_container_width=True)
    else:
      # Color image (3D BGR array -> convert to RGB)
      st.image(
          cv2.cvtColor(result_img, cv2.COLOR_BGR2RGB), use_container_width=True
      )

# 5. Download button for the edited image
_, buffer = cv2.imencode(".png", result_img)
st.download_button(
    label="Download Edited Image",
    data=buffer.tobytes(),
    file_name="edited_image.png",
    mime="image/png",
)
