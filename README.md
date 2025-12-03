# 📝 **AI Story Writer – Intelligent Creative Story Generator**

An advanced AI-powered storytelling application built with **Groq LLaMA models** and **Streamlit**, enabling users to generate rich, coherent, emotional stories with customizable elements like genre, tone, setting, protagonist, creativity, and length. The project includes **automatic story evaluation**, **tone analysis**, **coherence scoring**, and **PDF export with full Unicode support**.

---


# 🚀 **Features**

### ✍️ **1. AI Story Generation (Groq API)**

* Uses **LLaMA 3.1** through **GroqCloud** for ultra-fast story creation.
* Generates up to 1500+ words depending on the chosen length.
* Supports multiple **writing styles**:

  * Mystery
  * Horror
  * Romance
  * Sci-Fi
  * Comedy
  * Inspirational

---

### 🎭 **2. Fully Customizable Output**

Users can personalize their story by selecting:

| Control      | Description                   |
| ------------ | ----------------------------- |
| Topic        | Main idea of the story        |
| Protagonist  | Main character name           |
| Setting      | Optional location             |
| Style        | Genre / mood                  |
| Tone         | Positive / Negative / Neutral |
| Story Length | Short / Medium / Long         |
| Creativity   | Temperature slider 0.1 – 1.2  |

---

### 🧠 **3. AI Evaluation Tools**

#### ✔ **Sentiment/Tone Prediction**

Classifies the generated story as **Positive**, **Negative**, or **Neutral** with a confidence score.

#### ✔ **Coherence Score**

A custom logic model that evaluates:

* flow of ideas
* structure
* narrative consistency

#### ✔ **Polishing Engine**

An optional rewrite engine to improve:

* grammar
* clarity
* rhythm
* storytelling quality

---

### 📄 **4. PDF Export (Unicode Supported)**

* Uses **FPDF** with **DejaVuSans.ttf** to support all languages (English, Hindi, emojis, etc.)
* Download your story as a clean, readable PDF.

---

### 🖥️ **5. Modern Streamlit UI**

* Sidebar-based controls
* Real-time generation spinner
* Auto-scroll story display
* Clean evaluation section
* Save to PDF button

---


---

# 🏗 **Project Architecture**

```
User Input → Prompt Builder → Groq API →
Raw Story → Polishing Engine → Evaluation Models →
PDF Export → Download
```

---

# ⚙️ **Installation**

### **1. Clone the repository**

```bash
git clone https://github.com/Amar0703/ai-story-writer.git
cd ai-story-writer
```

---

### **2. Create virtual environment**

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Mac/Linux:**

```bash
source .venv/bin/activate
```

---

### **3. Install dependencies**

```bash
pip install -r requirements.txt
```

---

### **4. Add the required font**

Place this inside:

```
fonts/DejaVuSans.ttf
```

Download font from:
[https://dejavu-fonts.github.io/](https://dejavu-fonts.github.io/)

---

### **5. Add environment variables**

Create `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

Get your key here:
[https://console.groq.com/keys](https://console.groq.com/keys)

---

### **6. Run the app**

```bash
streamlit run app/streamlit_app.py
```

---

# 🗂 **Project File Structure**

```
AI-STORY-WRITER/
│
├── app/
│   └── streamlit_app.py             # Main front-end UI with Streamlit
│
├── src/
│   ├── prompt_builder.py            # Builds the story prompt
│   ├── story_generator.py           # Calls Groq API to generate the story
│   ├── sentiment_checker.py         # Predicts tone of story
│   ├── coherence_checker.py         # Scores story coherence
│   ├── polish_story.py              # Optional polishing / rewriting module
│   └── train_gpt2.py                # (Optional) fine-tuning script
│
├── fonts/
│   └── DejaVuSans.ttf               # Required for PDF export
│
├── .env                             # Stores API keys
├── requirements.txt                 # Python dependencies
├── README.md                        # Documentation
└── .gitignore
```

---

# 📘 **How It Works (Internals Explained)**

### **1. Prompt Builder**

Creates a structured prompt using:

* topic
* tone
* style
* protagonist
* setting
* creativity
* length

This ensures stable output.

---

### **2. Story Generator (Groq API)**

Uses:

```
client.chat.completions.create(
   model="llama3-8b-8192",
   messages=[{"role": "user", "content": prompt}],
   temperature=temperature,
   max_tokens=max_length
)
```

---

### **3. Tone Prediction**

Simple classification model:

* positive
* negative
* neutral

---

### **4. Coherence Checker**

Heuristic scoring based on:

* keyword transitions
* sentence structure
* repetition detection

---

### **5. PDF Generation**

Uses FPDF + DejaVu font:

```python
pdf.add_font("DejaVu", "", "fonts/DejaVuSans.ttf", uni=True)
```

Exports high-quality PDF.

---

# 🔧 **Troubleshooting**

### ❌ *Error: bytearray has no attribute encode*

Solution: Use:

```python
return bytes(pdf.output(dest="S"))
```

---

### ❌ *Font not found: DejaVuSans.ttf*

Make sure the file is exactly here:

```
fonts/DejaVuSans.ttf
```

---

### ❌ *Groq API key error*

Check `.env` file:

```
GROQ_API_KEY=your_key
```

---

---

# 🚀 **Future Improvements**

* Multi-language story generation
* Theme-based templates
* Add images to PDF
* Cloud deployment (Render / Hugging Face Spaces)
* Character relationship graphs
* Story continuation mode

---

