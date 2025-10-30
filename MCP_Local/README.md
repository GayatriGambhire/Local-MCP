# PicStory - Local AI Image Describer

## 📘 Project Overview
**PicStory** is a locally running AI application that analyzes images and generates meaningful descriptions, stories, or creative texts based on what it sees.  
This project combines **computer vision and **natural language processing (NLP)** to make image understanding more human-like and creative.

The system works completely **offline**, which means all processing is done locally on your machine — ensuring **data privacy**, **fast performance**, and **no dependency on external APIs**.  
The goal of this project is to explore how AI can interpret visual scenes not just factually (what is in the image) but also creatively (what story or emotion it conveys).

Users can upload or select any image, and the system will:
- Identify the objects, actions, or context shown in the image  
- Generate a caption using the **BLIP** model  
- Use **Ollama’s Llama3** model to create a more expressive response — such as a short story, poem, or quote inspired by the image  

This makes **PicStory** a fun and educational project that shows how AI can understand visuals and express them in natural, creative language.

---

##  Technologies Used
- **Python**
- **Streamlit** – for building the interactive web interface
- **BLIP (Salesforce/blip-image-captioning-base)** – for generating image captions
- **Ollama (Llama3 model)** – for creative AI responses such as stories, poems, or quotes
- **PIL (Pillow)** – for image handling
- **Torch** – for running deep learning models locally

---

##  How It Works
1. User selects or uploads an image from the local folder.  
2. The **BLIP model** generates a caption describing the image (e.g., “A group of students working on computers”).  
3. The caption, along with any optional user prompt, is sent to **Ollama (Llama3)**.  
4. Llama3 analyzes the caption and generates creative text — a **story, quote, or poem** based on what’s happening in the image.  
5. The results are displayed on the Streamlit interface instantly.

---

##  Features
- Works **100% offline** — no internet or API calls needed  
- Generates both **factual captions** and **creative responses**  
- Interactive and easy-to-use web interface built with Streamlit  
- Supports multiple image types (`.jpg`, `.jpeg`, `.png`)  
- Great for exploring the link between **visual understanding** and **language generation**

---

## 💻 How to Run Locally
1. Clone or download this repository  
2. Install all dependencies:
   ```bash
   pip install -r requirements.txt
