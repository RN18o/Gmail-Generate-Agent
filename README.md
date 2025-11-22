# 📧 AI Email Generator

An intelligent email generation application powered by Google's Gemini AI. This tool automatically generates professional emails with customizable tone and content based on user requirements.

## Overview

The AI Email Generator is a three-stage pipeline that:
1. **Extracts** key information from natural language requests
2. **Generates** professional emails with personalized content
3. **Improves** the email for optimal quality and tone

## Features

- 🤖 AI-powered email generation using Google Gemini
- 🎯 Multi-stage processing pipeline for high-quality output
- 🎨 Multiple tone options (Professional, Friendly, Formal, Casual, Corporate)
- 💾 Download generated emails as text files
- 🔄 Chat history tracking
- ✨ Automatic subject line generation
```

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- pip or poetry package manager

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Gmail_generate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   Or with Poetry:
   ```bash
   poetry install
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_api_key_here
   MODEL_NAME=gemini-2.5-flash
   ```

## Usage

### Run the Application

```bash
streamlit run Frontend.py
```

The application will open in your browser at `http://localhost:8501`

### Example Usage

Try this example prompt:
> "Write an offer letter email for an AI Engineer to Rohit Sharma with package of 25 LPA at Microsoft. HR name is Anjali."

Then:
1. Select your preferred tone from the dropdown
2. Click "Submit" to generate the email
3. Download the generated email using the download button

## Configuration

### Environment Variables
- `GEMINI_API_KEY` - Your Google Gemini API key (required)
- `MODEL_NAME` - AI model to use (default: "gemini-2.5-flash")
.

---

**Built with ❤️ using LangChain and Google Gemini AI**
