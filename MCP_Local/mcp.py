# save as streamlit_mcp.py
import os
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch
from ollama import chat
import streamlit as st

# ---------------------------
# Streamlit page config
# ---------------------------
st.set_page_config(page_title="Local MCP", layout="wide")
st.title("Local MCP - Image Caption & AI Analysis")

# ---------------------------
# Folder containing images
# ---------------------------
IMAGE_FOLDER = r"D:\Documents\MCA-2\GenAI\MCP_Local\images"

# ---------------------------
# Load BLIP model
# ---------------------------
@st.cache_resource(show_spinner=True)
def load_blip():
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    return processor, model

processor, model = load_blip()
st.success("BLIP model loaded!")

# ---------------------------
# List images
# ---------------------------
def list_images(folder):
    allowed_extensions = ('.jpg', '.jpeg', '.png')
    return [f for f in os.listdir(folder) if f.lower().endswith(allowed_extensions)]

images = list_images(IMAGE_FOLDER)

if not images:
    st.warning("No images found in the folder!")
    st.stop()

# ---------------------------
# Sidebar: select image
# ---------------------------
img_file = st.sidebar.selectbox("Select an image to process", images)
img_path = os.path.join(IMAGE_FOLDER, img_file)

# Display image
image = Image.open(img_path).convert('RGB')
st.image(image, caption=img_file, width=400)


# ---------------------------
# Streamlit input: custom prompt
# ---------------------------
user_prompt = st.text_area("Enter custom instruction (optional):", "")

if st.button("Generate Caption & AI Response"):
    with st.spinner("Generating caption..."):
        # Generate caption using BLIP
        inputs = processor(image, return_tensors="pt")
        out = model.generate(**inputs)
        caption = processor.decode(out[0], skip_special_tokens=True)
        st.write(f"**Caption:** {caption}")

    with st.spinner("Sending to Ollama for analysis..."):
        # Create prompt
        prompt = f"The caption for image '{img_file}' is: {caption}\n"
        if user_prompt.strip():
            prompt += f"User instruction: {user_prompt}"
        else:
            prompt += "Analyze this creatively or describe it in detail."

        # Get response from Ollama
        try:
            response = chat(
                model="llama3:latest",
                messages=[{"role": "user", "content": prompt}]
            )
            st.write("**AI Response:**")
            st.info(response.message.content)
        except Exception as e:
            st.error(f"Error with Ollama: {e}")
