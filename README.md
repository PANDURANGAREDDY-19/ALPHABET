# ALPHABET - Pharmacy Operations Assistant

A healthcare-compliant AI chatbot that provides educational information about pharmacy procedures, storage guidelines, and professional responsibilities using Google's Gemini Flash model.

## 🚫 Important Safety Notice

This system is **strictly informational** and does NOT provide:
- Medical diagnoses or advice
- Medication recommendations
- Treatment guidance
- Personalized medical consultation

**Always consult licensed healthcare professionals for medical guidance.**

## 🚀 Features

✅ **Core Functionality:**
- Educational information about pharmacy procedures
- Medicine storage condition guidelines
- Expiry date management protocols
- Dispensing safety protocols
- Pharmacist professional responsibilities

✅ **Modern Chat Interface:**
- **ChatGPT-Style Design** - Professional chat bubbles and layout
- **Real-Time Conversation** - Instant message flow like modern LLMs
- **Smart Sidebar** - Clickable example questions and chat statistics
- **Message History** - Full conversation preserved during session
- **Visual Feedback** - Color-coded responses (success/error/refusal)
- **Responsive Design** - Optimized for desktop and mobile viewing

## 🚀 Quick Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key:**
   - Get your Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Copy `config.example.py` to `config.py`
   - Update `GEMINI_API_KEY` in `config.py` with your actual API key

3. **Run Application:**
   ```bash
   streamlit run app.py
   ```

## 📁 Project Structure

```
ALPHABET/
├── app.py              # Streamlit frontend
├── config.py           # Configuration & settings
├── safety_engine.py    # Safety validation logic
├── gemini_client.py    # Gemini API integration
├── requirements.txt    # Dependencies
└── README.md          # Documentation
```

## 🛡️ Safety Features

- **Multi-layer validation** for prohibited medical queries
- **Automatic refusal** for diagnostic/treatment requests
- **Response filtering** with mandatory disclaimers
- **Healthcare compliance** built into every component

## 💡 Example Queries

**Safe Questions:**
- "How should prescription bottles be labeled?"
- "What are proper insulin storage conditions?"
- "What are pharmacist legal responsibilities?"

**Prohibited Questions:**
- "What medication should I take for fever?"
- "Can you diagnose my symptoms?"
- "What's the right dosage for antibiotics?"

## 🔧 Technical Details

- **Frontend:** Streamlit
- **AI Model:** Google Gemini 2.0 Flash
- **Safety:** Multi-layer validation engine
- **Compliance:** Healthcare industry standards

## ⚖️ Compliance & Legal

This tool is designed for educational purposes only and maintains strict boundaries to ensure healthcare safety compliance. It should never be used as a substitute for professional medical consultation.