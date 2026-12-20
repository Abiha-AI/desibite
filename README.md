<div align="center">

# 🍛 DesiBite — دیسی بائٹ

**Photograph your plate. Get the calories, protein, carbs and fat.**

A Pakistani food nutrition explorer powered by zero-shot CLIP image recognition and Streamlit — styled like a hand-painted truck-art signboard.

<p>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
<img src="https://img.shields.io/badge/CLIP_Zero_Shot-0E6B6B?style=for-the-badge&logo=huggingface&logoColor=white" alt="CLIP" />
<img src="https://img.shields.io/badge/PyTorch_(CPU)-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
<img src="https://img.shields.io/badge/License-MIT-D6302B?style=for-the-badge" alt="MIT License" />
</p>

</div>

<!-- Live Demo: replace the URL below with your deployed Streamlit link once deployed. -->
<p align="center">
<a href="https://desibite.streamlit.app">
<img src="https://img.shields.io/badge/🚀_Live_Demo-Open_on_Streamlit-F6C324?style=for-the-badge&logoColor=0B3B3A" alt="Live Demo" />
</a>
</p>

> ⏱️ **First-load note:** On Streamlit's free tier, the app may need a minute to wake up if it has been sleeping. The first time CLIP runs, it also downloads the model weights (`openai/clip-vit-base-patch32`) from Hugging Face — after that they are cached.

---

## 📸 Screenshots

<!-- HOW TO MAKE THESE PICTURES SHOW UP:

1. Create a folder named `assets` in this repository (next to app.py).
2. Add your screenshots inside that folder with these exact names:

    - laptop-view.png     (wide screenshot from your laptop, showing a nutrition result)
    - phone-photo.png     (phone screenshot of the Photo tab result)
    - phone-compare.png   (phone screenshot of the Compare tab)

3. They will appear below automatically. Until then, GitHub shows alt text instead.
-->

<p align="center">
  <img src="assets/laptop-view.png.JPG" alt="DesiBite nutrition result on laptop" width="900" />
</p>

<p align="center">
  <img src="assets/phone-photo.png.jpeg" alt="DesiBite on phone — photo nutrition result" width="270" />
  &nbsp;&nbsp;
  <img src="assets/phone-compare.png.jpeg" alt="DesiBite on phone — dish comparison" width="270" />
</p>

---

## ✨ Features

- **📷 Meal photo recognition (zero-shot CLIP)**: upload a JPG/PNG meal photo or use your device's live camera. CLIP compares the photo against text prompts for every dish in `food.csv` and returns its top 3 guesses with confidence percentages.
- **✅ Human-in-the-loop confirmation**: you confirm which guess is right before seeing nutrition numbers. If none match (or if recognition is unavailable), you can pick the dish manually from a dropdown.
- **⚖️ Three portion sizes**: Small (`0.75×`), Medium (`1.0×`) and Large (`1.5×`) multipliers scale calories and macros instantly.
- **🏷️ Nutrition result card**: shows calories, % of a reference 2,000 kcal day, painted protein / carbs / fat bars, serving size and the data source.
- **🥊 Side-by-side dish comparison**: compare any two different dishes on a shared macro-bar scale, see which one gets the **"Lighter"** sticker, and read a plain-language verdict.
- **🎨 Desi signboard design**: truck-art inspired teal/yellow/pink/red palette, Urdu header (**دیسی بائٹ**) with Noto Nastaliq font, and custom CSS that keeps text readable even when your phone is in dark mode.
- **➕ Easy to extend**: add a new row to `food.csv` and both the dropdowns and the CLIP text prompts pick it up automatically. No model retraining required.

---

## 🍽️ Dishes Currently in the Database

Values below are for a **Medium** portion (standard serving in `food.csv`).

| Dish | Standard Serving | Calories | Protein | Carbs | Fat |
| --- | ---: | ---: | ---: | ---: | ---: |
| Beef Biryani | 1 plate / 350g | 515 kcal | 25.2 g | 44.8 g | 23.8 g |
| Chicken Karahi | 1 bowl / 250g | 350 kcal | 30.0 g | 10.0 g | 20.0 g |
| Daal Tadka | 1 bowl / 200g | 290 kcal | 17.0 g | 38.0 g | 9.0 g |
| Seekh Kebab | 2 pieces / 150g | 277 kcal | 16.7 g | 20.0 g | 16.7 g |
| Garlic Naan | 1 piece / 110g | 270 kcal | 5.2 g | 34.3 g | 12.4 g |
| Halwa Puri | 1 puri + halwa / 180g | 550 kcal | 10.3 g | 64.8 g | 27.8 g |
| Potato Samosa | 85g serving | 260 kcal | 5.0 g | 30.0 g | 12.0 g |
| Gulab Jamun | 2 pieces / 100g | 306 kcal | 7.0 g | 43.0 g | 13.0 g |
| Doodh Patti Chai | 1 cup / 200ml | 159 kcal | 5.9 g | 20.0 g | 6.7 g |

**Data sources (`source` column in `food.csv`):** USDA FoodData Central, MyNetDiary, HealthifyMe Nutrifacts, Kaggle Indian food nutrition dataset, Arise App, and nutrition labels.

---

## 🧠 How It Works

```javascript
 Meal photo (upload / camera)
            │
            ▼
 ┌─────────────────────────────────────────────────────────┐
 │  recognizer.py — CLIP (openai/clip-vit-base-patch32)     │
 │  Builds prompts: "a photo of {dish}, a Pakistani dish"   │
 │  for every dish in food.csv → softmax probabilities     │
 └─────────────────────────────────────────────────────────┘
            │
            ▼
 Top 3 dish guesses + confidence %  ──►  User confirms (or picks manually)
            │
            ▼
 ┌─────────────────────────────────────────────────────────┐
 │  backend.py — portion scaling & nutrition lookup        │
 │  Small ×0.75 | Medium ×1.0 | Large ×1.5                 │
 └─────────────────────────────────────────────────────────┘
            │
            ▼
 Result tag card (kcal + macros)   or   2-dish comparison on a shared scale
```

**Why CLIP zero-shot?** CLIP was pre-trained on millions of image–text pairs. Instead of collecting and training on a custom labeled food dataset, we match a photo against natural-language prompts. That makes prototyping fast and keeps the dish list data-driven.

**Caching for speed:**

- `@st.cache_resource` loads the CLIP model and processor once per app session instead of re-downloading/re-loading on every click.
- `@st.cache_data` caches recognition results for the same image bytes and dish list.
- If `recognizer.py` or the model fails to load (for example, on a memory-limited server), the app shows a warning and still works via manual dish selection.

---

## 🛠️ Tech Stack

| Layer | Technology |
| --- | --- |
| UI / Web App | [Streamlit](https://streamlit.io/) with custom CSS, light-theme `.streamlit/config.toml` |
| Vision Model | OpenAI CLIP (`openai/clip-vit-base-patch32`) via [Hugging Face Transformers](https://huggingface.co/) |
| Deep Learning Runtime | [PyTorch](https://pytorch.org/) (CPU wheels configured in `requirements.txt`) |
| Data Handling | [pandas](https://pandas.pydata.org/) + `food.csv` |
| Image Loading | [Pillow](https://pillow.readthedocs.io/) |

---

## 📁 Project Structure

```text
desibite/
├── .streamlit/
│   └── config.toml      # Light theme colors so the truck-art palette stays consistent
├── app.py               # Streamlit UI: Photo, Pick a dish and Compare tabs + styling
├── backend.py           # load_data(), get_nutrition() and compare() logic
├── recognizer.py        # Zero-shot CLIP wrapper (top-k dish predictions)
├── food.csv             # Dish names, serving sizes, nutrition values and sources
├── requirements.txt     # Python dependencies (uses CPU-only PyTorch extra index)
├── LICENSE              # MIT License
└── README.md            # You are here
```

---

## 🚀 Run Locally

### Prerequisites

- **Python 3.10+** recommended (3.9+ also works)
- `pip` and `git`

### 1. Clone and enter the repository

> Run all commands **from inside the `desibite` folder** — `backend.py` reads `food.csv` using a relative path.

```bash
git clone https://github.com/Abiha-AI/desibite.git
cd desibite
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt` includes `--extra-index-url https://download.pytorch.org/whl/cpu`, which installs CPU-only PyTorch builds and avoids downloading large GPU/CUDA packages.

### 4. Start the app

```bash
python -m streamlit run app.py
```

Open **http://localhost:8501** in your browser.

### Optional: test the backend logic directly

```bash
python backend.py
```

This prints the first rows of `food.csv`, sample nutrition for one dish, and a two-dish comparison table.

---

## 📱 Open It on Your Phone

You have two options:

### Option A — Deploy it online (best for sharing and live camera)

1. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
2. Click **Create app** → **Deploy a public app from GitHub**.
3. Select repository `Abiha-AI/desibite`, branch `main`, and main file path `app.py`.
4. Click **Deploy**. Once it's live, open the public `https://...streamlit.app` URL on any phone — the built-in camera capture works best over HTTPS.

### Option B — View your laptop's local server on your phone (same Wi-Fi)

1. On your laptop (inside the `desibite` folder), run:

```bash
   python -m streamlit run app.py --server.address=0.0.0.0
```

2. Find your laptop's local IP address:

- **Windows:** run `ipconfig` and look for **IPv4 Address** (e.g. `192.168.1.20`).
- **macOS:** run `ipconfig getifaddr en0` (or check Wi-Fi details in System Settings).

3. Connect your phone to the **same Wi-Fi network** and open `http://<your-laptop-IP>:8501` in your phone browser (for example `http://192.168.1.20:8501`).
4. If it doesn't load on Windows, allow Python through **Windows Defender Firewall** on private networks.

> 📸 **Camera note:** Mobile browsers often block live camera access on plain `http://192.168...` addresses because they are not secure contexts. Uploading a photo from your phone gallery still works; for live camera on a phone, use the deployed HTTPS link (Option A) or test on `localhost`.

---

## ⚠️ Disclaimer

DesiBite is a **hackathon prototype**. Nutrition values are approximate estimates for standard servings, and portion multipliers (`0.75×`, `1.0×`, `1.5×`) are simple scaling factors — not exact weight measurements. Photo recognition confidence scores are model similarities, not guarantees. This project is **not medical or dietary advice**.

---

## 🔮 Future Improvements

- [ ] Expand `food.csv` with more Pakistani dishes, regional foods and restaurant-specific portions
- [ ] Estimate portion size/weight from an image reference (e.g. plate size or hand reference) instead of fixed multipliers
- [ ] Multi-dish detection for plates with rice, curry, naan and sides together
- [ ] Improve CLIP prompts (prompt ensembling / descriptive dish attributes) to reduce confusion between similar curries
- [ ] Urdu / English language toggle for the interface
- [ ] Unit tests for `backend.py` and a sample gallery of test meal photos

---

## 👥 Team & Credits

DesiBite was built by a **6-member team** for the **PalAngels Midterm Hackathon** — led by **Abiha Jaffery**.

| Team Member | Role |
|---|---|
| **Abiha Jaffery** ([@Abiha-AI](https://github.com/Abiha-AI)) | **Team Leader** — project coordination & development |
| **Laiba Abdul Samad** ([@laiba](https://github.com/laibaabdulsammad-cpu)| Presentation slides & pitch deck design |
| **Rabia Iftikhar** | Nutrition data collection & sources research |
| **Noor Fatima** | Food image research & sourcing |
| **Saira Khalid** | App testing & quality assurance |
| **Aliza Zahid** | Live pitch & demo presentation to the judges |

Huge thanks to the whole team — every role, from gathering verified nutrition data to testing and presenting, made DesiBite possible.

📫 **Team Leader contact:** [LinkedIn](https://www.linkedin.com/in/abiha-jaffery/) · [GitHub](https://github.com/Abiha-AI)
## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">
<sub>Built with 🍛, curiosity and chai in Lahore 🇵🇰</sub>
</div>
