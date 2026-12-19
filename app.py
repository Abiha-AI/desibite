"""
DesiBite - Pakistani Food Nutrition Explorer  (the website / GUI)

Run it with:   python -m streamlit run app.py

This file only draws the website. The nutrition logic lives in backend.py
(the three functions YOU write) and the photo recognition lives in recognizer.py.

Look and feel: hand-painted signboard / truck-art style.
"""
import io
from html import escape

import streamlit as st
from PIL import Image

import backend

NO_MATCH = "None of these, I'll choose myself"
DAILY_KCAL = 2000  # reference day used for the "% of a day" line

# ------------------------------------------------------------------ style
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Rozha+One&family=Hind:wght@400;500;600;700&family=Noto+Nastaliq+Urdu:wght@500&display=swap');

:root {
  --board: #0E6B6B;
  --ink: #0B3B3A;
  --yellow: #F6C324;
  --pink: #E4488C;
  --red: #D6302B;
  --paper: #F5F7F2;
  --white: #FFFFFF;
  --line: #CBD9D2;
}

.stApp { background: var(--paper); color: var(--ink); font-family: 'Hind', sans-serif; }
.stApp p, .stApp label, .stApp li { font-family: 'Hind', sans-serif; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stAppDeployButton"], #MainMenu, footer { display: none !important; }
.block-container { max-width: 720px; padding: 1.2rem 1rem 3rem; }
:focus-visible { outline: 3px solid var(--pink) !important; outline-offset: 2px; }

/* ---- signboard header ---- */
.board { border: 3px solid var(--ink); border-radius: 8px; overflow: hidden; margin-bottom: 1.4rem; background: var(--board); }
.board-body { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 0.6rem 1.5rem; padding: 1.3rem 1.4rem 1.1rem; }
.board-name { font-family: 'Rozha One', serif; font-size: 3.4rem; line-height: 1; color: var(--yellow);
  text-shadow: -2px -2px 0 var(--ink), 2px -2px 0 var(--ink), -2px 2px 0 var(--ink), 2px 2px 0 var(--ink), 4px 5px 0 var(--red); }
.board-sub { margin: 0.9rem 0 0; color: #EAF7F3; font-size: 1.05rem; max-width: 24rem; line-height: 1.45; }
.board-urdu { font-family: 'Noto Nastaliq Urdu', serif; font-size: 1.5rem; color: #FFFFFF; padding-bottom: 0.2rem; }
.board-strip { height: 14px; border-top: 3px solid var(--ink);
  background: repeating-linear-gradient(90deg, var(--yellow) 0 18px, var(--pink) 18px 36px, var(--red) 36px 54px, #FFFFFF 54px 72px); }

/* ---- tabs ---- */
[role="tablist"] { gap: 8px; border-bottom: 0 !important; box-shadow: none !important; }
[data-testid="stTab"] { background: var(--white) !important; border: 2px solid var(--ink) !important; border-radius: 6px !important; padding: 6px 18px !important; height: auto !important; }
[data-testid="stTab"] p { font-weight: 600; color: var(--ink) !important; }
[data-testid="stTab"][aria-selected="true"] { background: var(--yellow) !important; }
[data-testid="stTab"]::after, [data-testid="stTab"]::before { display: none !important; }

/* ---- inputs ---- */
[data-testid="stFileUploaderDropzone"] { background: var(--white); border: 2px dashed var(--board); border-radius: 8px; }
[data-testid="stFileUploaderDropzone"] button { border: 2px solid var(--ink); border-radius: 6px; font-weight: 600; }
[data-testid="stSelectbox"] [role="group"] { background: var(--white) !important; border: 2px solid var(--ink) !important; border-radius: 6px !important; }
[data-testid="stExpander"] details { background: var(--white); border: 2px solid var(--line); border-radius: 8px; }

/* ---- keep text dark even when the phone is in dark mode ---- */
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p,
[data-testid="stRadio"] label, [data-testid="stRadio"] label p,
[data-testid="stSelectbox"] label, [data-testid="stSelectbox"] p,
[data-testid="stSelectbox"] input, [data-testid="stSelectbox"] [role="group"] *,
[data-testid="stFileUploader"] label, [data-testid="stFileUploader"] small,
[data-testid="stFileUploaderDropzone"] *, [data-testid="stCaptionContainer"],
[data-testid="stAlert"] p { color: var(--ink) !important; -webkit-text-fill-color: var(--ink) !important; }
[data-testid="stSelectbox"] input { opacity: 1 !important; }
[data-testid="stFileUploaderDropzone"] button { background: var(--white) !important; }

/* ---- result tag ---- */
.tag { background: var(--white); border: 3px solid var(--ink); border-radius: 10px; padding: 1.1rem 1.2rem 1rem;
  box-shadow: 6px 6px 0 var(--ink); margin: 1rem 6px 1.2rem 0; position: relative; }
.tag.small { box-shadow: 4px 4px 0 var(--ink); padding: 1.5rem 1rem 0.9rem; margin-right: 4px; }
.tag-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; }
.tag-name { font-family: 'Rozha One', serif; font-size: 1.55rem; line-height: 1.15; }
.tag.small .tag-name { font-size: 1.2rem; }
.tag-portion { font-weight: 600; margin-top: 0.3rem; }
.tag-serving { color: #3F5F5C; font-size: 0.95rem; }
.tag-kcal { text-align: right; flex-shrink: 0; }
.tag-kcal .num { font-family: 'Rozha One', serif; font-size: 3rem; line-height: 1; display: block; }
.tag.small .tag-kcal .num { font-size: 2.2rem; }
.tag-kcal .unit { font-weight: 600; }
.tag-day { margin: 0.8rem 0 0.9rem; padding-top: 0.7rem; border-top: 2px dashed var(--line); font-size: 0.98rem; }
.bar-row { display: grid; grid-template-columns: 5.2rem 1fr 4rem; align-items: center; gap: 0.6rem; margin: 0.45rem 0; }
.tag.small .bar-row { grid-template-columns: 4.2rem 1fr 3.4rem; }
.bar-label { font-weight: 600; }
.bar-track { height: 16px; background: #E8EFEA; border: 2px solid var(--ink); border-radius: 4px; overflow: hidden; }
.bar-fill { height: 100%; }
.bar-fill.protein { background: var(--board); }
.bar-fill.carbs { background: var(--yellow); }
.bar-fill.fat { background: var(--pink); }
.bar-grams { text-align: right; font-variant-numeric: tabular-nums; font-weight: 600; }
.tag-source { margin-top: 0.8rem; font-size: 0.88rem; color: #3F5F5C; }
.sticker { position: absolute; top: -16px; left: 12px; background: var(--yellow); border: 2px solid var(--ink); border-radius: 4px;
  padding: 1px 10px; font-weight: 700; transform: rotate(3deg); }
.verdict { border-left: 8px solid var(--pink); background: var(--white); padding: 0.7rem 1rem; margin: 0.4rem 0 1rem; font-weight: 600; }
.note { color: #3F5F5C; font-size: 0.9rem; margin-top: 1.5rem; padding-top: 0.8rem; border-top: 2px solid var(--line); }
"""


# ---------------------------------------------------------------- helpers
def portion_picker(key):
    """Small / Medium / Large selector. The names come from backend.PORTION_FACTORS."""
    options = list(backend.PORTION_FACTORS.keys())
    default = 1 if len(options) > 1 else 0
    return st.radio("Portion size", options, index=default, horizontal=True, key=key)


def bars_html(protein, carbs, fat, scale=None):
    """Three painted bars. scale=(p, c, f) lets two dishes share one scale."""
    if scale is None:
        total = (protein + carbs + fat) or 1
        scale = (total, total, total)
    rows = []
    for label, css, grams, top in (
        ("Protein", "protein", protein, scale[0]),
        ("Carbs", "carbs", carbs, scale[1]),
        ("Fat", "fat", fat, scale[2]),
    ):
        width = 0 if not top else max(2, min(100, grams / top * 100))
        rows.append(
            f'<div class="bar-row"><span class="bar-label">{label}</span>'
            f'<div class="bar-track"><div class="bar-fill {css}" style="width:{width:.0f}%"></div></div>'
            f'<span class="bar-grams">{grams:.1f} g</span></div>'
        )
    return "".join(rows)


def show_result(df, dish, portion):
    """The price-tag card for one dish."""
    info = backend.get_nutrition(df, dish, portion)
    if not info:
        st.error("get_nutrition() in backend.py has not returned anything yet. Finish it and save the file.")
        return

    pct = round(info["calories"] / DAILY_KCAL * 100)
    html = (
        '<div class="tag">'
        '<div class="tag-top"><div>'
        f'<div class="tag-name">{escape(str(dish))}</div>'
        f'<div class="tag-portion">{escape(str(portion))} portion</div>'
        f'<div class="tag-serving">Based on {escape(str(info.get("serving", "1 serving")))}</div>'
        '</div><div class="tag-kcal">'
        f'<span class="num">{info["calories"]:.0f}</span><span class="unit">kcal</span>'
        '</div></div>'
        f'<div class="tag-day">About {pct}% of a {DAILY_KCAL:,} kcal day</div>'
        + bars_html(info["protein"], info["carbs"], info["fat"])
        + f'<div class="tag-source">Source: {escape(str(info.get("source", "not listed")))}</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def photo_section(df, image_bytes):
    """Photo flow: recognise the dish, let the user confirm it, then show nutrition."""
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    st.image(image)

    dishes = sorted(df["dish"].unique())
    guesses = None
    try:
        import recognizer  # imported here so the rest of the site works without it

        with st.spinner("Looking at your meal..."):
            guesses = recognizer.recognize_dish(image_bytes, tuple(dishes))
    except Exception:
        st.warning("Photo recognition isn't available right now. Choose the dish below instead.")

    dish = None
    if guesses:
        labels = [f"{name}  ({prob * 100:.0f}%)" for name, prob in guesses]
        choice = st.radio("Which one is it?", labels + [NO_MATCH], key="photo_guess")
        if choice != NO_MATCH:
            dish = guesses[labels.index(choice)][0]

    if dish is None:
        dish = st.selectbox("Choose the dish", dishes, key="photo_manual_dish")

    portion = portion_picker("photo_portion")
    show_result(df, dish, portion)


def compare_section(df):
    """Two dishes side by side, on one shared scale."""
    dishes = sorted(df["dish"].unique())
    col_a, col_b = st.columns(2)
    dish1 = col_a.selectbox("First dish", dishes, index=0, key="cmp_a")
    dish2 = col_b.selectbox("Second dish", dishes, index=min(1, len(dishes) - 1), key="cmp_b")
    portion = portion_picker("cmp_portion")

    if dish1 == dish2:
        st.info("Pick two different dishes to compare.")
        return

    table = backend.compare(df, dish1, dish2, portion)
    if table is None:
        st.error("compare() in backend.py has not returned anything yet. Finish it and save the file.")
        return

    # rows of the table: calories, protein, carbs, fat. One column per dish.
    values = [table.iloc[:, i].tolist() for i in range(2)]
    scale = tuple(max(values[0][r], values[1][r]) for r in (1, 2, 3))
    lighter = 0 if values[0][0] <= values[1][0] else 1

    for slot, name in zip(st.columns(2), (dish1, dish2)):
        i = 0 if name == dish1 else 1
        cal, pro, carb, fat = values[i]
        sticker = '<div class="sticker">Lighter</div>' if i == lighter else ""
        slot.markdown(
            '<div class="tag small">' + sticker
            + '<div class="tag-top">'
            + f'<div class="tag-name">{escape(str(name))}</div>'
            + f'<div class="tag-kcal"><span class="num">{cal:.0f}</span><span class="unit">kcal</span></div>'
            + '</div><div class="tag-day"></div>'
            + bars_html(pro, carb, fat, scale)
            + '</div>',
            unsafe_allow_html=True,
        )

    winner = (dish1, dish2)[lighter]
    st.markdown(
        f'<div class="verdict">{escape(str(winner))} has fewer calories at a {escape(portion.lower())} portion.</div>',
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------------- page
def main():
    st.set_page_config(page_title="DesiBite", page_icon="🍛", layout="centered")
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

    st.markdown(
        '<div class="board"><div class="board-body"><div>'
        '<div class="board-name">DesiBite</div>'
        '<p class="board-sub">Photograph your plate. Get the calories, protein, carbs and fat.</p>'
        '</div><div class="board-urdu" lang="ur" dir="rtl">دیسی بائٹ</div></div>'
        '<div class="board-strip"></div></div>',
        unsafe_allow_html=True,
    )

    df = backend.load_data()
    if df is None or len(df) == 0:
        st.error("The nutrition data hasn't loaded. Finish load_data() in backend.py, save, and rerun.")
        st.stop()

    tab_photo, tab_pick, tab_compare = st.tabs(["Photo", "Pick a dish", "Compare"])

    with tab_photo:
        uploaded = st.file_uploader(
            "Meal photo (take one on your phone or choose from your gallery)",
            type=["jpg", "jpeg", "png"],
            key="photo_upload",
        )
        with st.expander("Use the live camera instead"):
            shot = st.camera_input("Camera", key="photo_camera")
        source = uploaded or shot
        if source is not None:
            photo_section(df, source.getvalue())

    with tab_pick:
        dishes = sorted(df["dish"].unique())
        dish = st.selectbox("Dish", dishes, key="pick_dish")
        portion = portion_picker("pick_portion")
        show_result(df, dish, portion)

    with tab_compare:
        compare_section(df)

    st.markdown(
        '<div class="note">DesiBite is a hackathon prototype. Values are approximate estimates '
        'per standard serving and are not medical advice.</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()