# AERISE Chatbot Website

A responsive college-enquiry chatbot website built with Flask, HTML, CSS and JavaScript.

## Requirements
- Python 3.9 or newer
- Internet connection for the optional Google Fonts stylesheet

## Run locally

1. Extract the ZIP file.
2. Open the `AERISE_Chatbot` folder in VS Code.
3. Open a terminal in that folder.
4. Create and activate a virtual environment (recommended):

   Windows:
   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

6. Start the website:
   ```bash
   python app.py
   ```

7. Open http://127.0.0.1:5000 in your browser.

## Customize college answers
Edit `KNOWLEDGE_BASE` in `app.py`. Replace sample responses with verified college information before publishing.

## Important
This starter uses keyword-based responses, not a generative AI model. It does not contain verified live college records, notices, fees, staff directories or schedules. Do not publish unverified details as official information.
