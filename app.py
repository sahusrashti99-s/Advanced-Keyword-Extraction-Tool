
import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

from modules.text_preprocessing import clean_text
from modules.keyword_extraction import extract_keywords
from modules.text_statistics import get_statistics
from modules.wordcloud_generator import generate_wordcloud
from modules.pdf_reader import extract_text_from_pdf
from modules.yake_extraction import extract_yake_keywords


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Advanced Keyword Extraction Tool",
    page_icon="🔍",
    layout="wide"
)


# --------------------------------
# LOAD CSS
# --------------------------------

def load_css():
    try:
        with open("assets/style.css") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        st.warning("CSS file not found.")


load_css()


# --------------------------------
# HEADER
# --------------------------------

st.title("🔍 Advanced Keyword Extraction Tool")

st.write(
    "An NLP-based application that identifies important "
    "words and phrases using TF-IDF and YAKE algorithms."
)

st.divider()


# --------------------------------
# PDF UPLOAD
# --------------------------------

st.header("📄 Upload Document")

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

default_text = ""

if uploaded_file is not None:

    try:
        default_text = extract_text_from_pdf(uploaded_file)

        if default_text.strip():
            st.success("PDF uploaded successfully!")
        else:
            st.warning("No readable text found in this PDF.")

    except Exception as e:
        st.error(f"PDF Error: {e}")


# --------------------------------
# TEXT INPUT
# --------------------------------

st.header("📝 Enter Your Text")

text = st.text_area(
    "Enter or paste your text:",
    value=default_text,
    height=220,
    placeholder="Enter your paragraph here..."
)


# --------------------------------
# KEYWORD SETTINGS
# --------------------------------

num_keywords = st.slider(
    "Number of keywords",
    min_value=1,
    max_value=20,
    value=5
)


# --------------------------------
# EXTRACTION BUTTON
# --------------------------------

if st.button("🚀 Extract Keywords", use_container_width=True):

    if text.strip():

        cleaned_text = clean_text(text)

        if not cleaned_text.strip():
            st.warning("Please enter meaningful text.")

        else:

            try:

                # TEXT STATISTICS
                stats = get_statistics(text)

                # TF-IDF EXTRACTION
                tfidf_results = extract_keywords(
                    cleaned_text,
                    num_keywords
                )

                # YAKE EXTRACTION
                yake_results = extract_yake_keywords(
                    text,
                    num_keywords
                )

                if tfidf_results:

                    st.divider()

                    # --------------------------------
                    # TEXT STATISTICS
                    # --------------------------------

                    st.header("📊 Text Statistics")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Total Words",
                        stats["words"]
                    )

                    col2.metric(
                        "Total Characters",
                        stats["characters"]
                    )

                    col3.metric(
                        "Total Sentences",
                        stats["sentences"]
                    )

                    # --------------------------------
                    # TF-IDF RESULTS
                    # --------------------------------

                    st.divider()

                    st.header("🔑 TF-IDF Keywords")

                    tfidf_df = pd.DataFrame(
                        tfidf_results,
                        columns=["Keyword", "TF-IDF Score"]
                    )

                    tfidf_df["TF-IDF Score"] = (
                        tfidf_df["TF-IDF Score"].round(4)
                    )

                    st.dataframe(
                        tfidf_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    # --------------------------------
                    # YAKE RESULTS
                    # --------------------------------

                    st.divider()

                    st.header("🔍 YAKE Keywords")

                    yake_df = pd.DataFrame(
                        yake_results,
                        columns=["Keyword", "YAKE Score"]
                    )

                    yake_df["YAKE Score"] = (
                        yake_df["YAKE Score"].round(4)
                    )

                    st.dataframe(
                        yake_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    # --------------------------------
                    # ALGORITHM COMPARISON
                    # --------------------------------

                    st.divider()

                    st.header("⚖️ Algorithm Comparison")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("TF-IDF Results")
                        st.dataframe(
                            tfidf_df,
                            use_container_width=True,
                            hide_index=True
                        )

                    with col2:
                        st.subheader("YAKE Results")
                        st.dataframe(
                            yake_df,
                            use_container_width=True,
                            hide_index=True
                        )

                    st.info(
                        "TF-IDF generally ranks higher scores as more "
                        "important. YAKE generally ranks lower scores "
                        "as more important. Their scores are not "
                        "directly comparable."
                    )

                    # --------------------------------
                    # INTERACTIVE CHART
                    # --------------------------------

                    st.divider()

                    st.header("📈 TF-IDF Score Visualization")

                    chart = px.bar(
                        tfidf_df,
                        x="Keyword",
                        y="TF-IDF Score",
                        title="Keyword Importance Analysis",
                        text="TF-IDF Score",
                        color="TF-IDF Score",
                        color_continuous_scale="viridis"
                    )

                    st.plotly_chart(
                        chart,
                        use_container_width=True
                    )

                    # --------------------------------
                    # WORD CLOUD
                    # --------------------------------

                    st.divider()

                    st.header("☁️ Keyword Word Cloud")

                    try:

                        wordcloud_fig = generate_wordcloud(
                            cleaned_text
                        )

                        st.pyplot(wordcloud_fig)

                        plt.close(wordcloud_fig)

                    except ValueError:

                        st.info(
                            "Not enough text to generate Word Cloud."
                        )

                    # --------------------------------
                    # DOWNLOAD RESULTS
                    # --------------------------------

                    st.divider()

                    st.header("📥 Download Results")

                    csv_data = tfidf_df.to_csv(index=False)

                    st.download_button(
                        label="Download TF-IDF Results",
                        data=csv_data,
                        file_name="tfidf_keywords.csv",
                        mime="text/csv"
                    )

                    yake_csv = yake_df.to_csv(index=False)

                    st.download_button(
                        label="Download YAKE Results",
                        data=yake_csv,
                        file_name="yake_keywords.csv",
                        mime="text/csv"
                    )

                else:

                    st.warning(
                        "No keywords found. Enter more text."
                    )

            except ValueError as e:

                st.warning(f"Input Error: {e}")

            except Exception as e:

                st.error(f"An unexpected error occurred: {e}")

    else:

        st.warning("Please enter some text first.")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Advanced Keyword Extraction Tool | "
    "Python | NLP | TF-IDF | YAKE | Streamlit"
)
