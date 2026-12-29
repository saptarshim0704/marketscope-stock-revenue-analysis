"""Question 7: Sharing Your Assignment Notebook."""

import nbformat
import streamlit as st

from utils import NOTEBOOK_PATH, SCREENSHOTS_DIR
from utils.ui import render_metric_card, render_question_banner

render_question_banner(
    "Question 7",
    2,
    "Sharing Your Assignment Notebook",
    "Prepare, execute, verify, and share the completed Jupyter Notebook (.ipynb) and screenshots for Coursera peer review.",
)

if NOTEBOOK_PATH.exists():
    nb = nbformat.read(NOTEBOOK_PATH, as_version=4)
    code_cells = [c for c in nb.cells if c.cell_type == "code"]
    executed_cells = [c for c in code_cells if c.execution_count is not None]
    errors = [
        o for c in code_cells for o in c.outputs if o.get("output_type") == "error"
    ]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric_card("Total Cells", f"{len(nb.cells)}", f"{len(code_cells)} code cells")
    with c2:
        render_metric_card("Executed Cells", f"{len(executed_cells)} / {len(code_cells)}", "Sequential order")
    with c3:
        render_metric_card("Execution Errors", f"{len(errors)}", "Zero cell errors" if not errors else "Check notebook")
    with c4:
        size_kb = NOTEBOOK_PATH.stat().st_size / 1024
        render_metric_card("Notebook Size", f"{size_kb:,.0f} KB", "Outputs & charts embedded")

    st.download_button(
        label="Download Stock_Revenue_Analysis.ipynb",
        data=NOTEBOOK_PATH.read_bytes(),
        file_name="Stock_Revenue_Analysis.ipynb",
        mime="application/x-ipynb+json",
    )
else:
    st.warning("Stock_Revenue_Analysis.ipynb was not found in the workspace root yet.")

st.subheader("Instructions for Opening & Running the Notebook")
tab_local, tab_colab, tab_coursera = st.tabs(
    ["Jupyter Notebook (Local)", "Google Colab", "Coursera Submission Steps"]
)

with tab_local:
    st.markdown(
        """
        1. Open a terminal in the project folder and activate the virtual environment:
           ```powershell
           .\\.venv\\Scripts\\Activate.ps1
           ```
        2. Launch Jupyter Notebook:
           ```powershell
           jupyter notebook Stock_Revenue_Analysis.ipynb
           ```
        3. Click **Kernel -> Restart & Run All** to execute every cell cleanly and save (`Ctrl + S`).
        """
    )

with tab_colab:
    st.markdown(
        """
        1. Open Google Colab using your own Google account (`colab.research.google.com`).
        2. Click **File -> Upload notebook** and choose `Stock_Revenue_Analysis.ipynb`.
        3. Click **Runtime -> Run all** to re-execute all cells in Colab's environment.
        4. If sharing via Colab/Drive, use **Share -> Anyone with the link (Viewer)** using your Google account.
        """
    )

with tab_coursera:
    st.markdown(
        """
        1. **Screenshots (Questions 1–6):** Upload the captured PNG screenshots from the `screenshots/` folder to each corresponding Coursera peer-review question.
        2. **Notebook Sharing Link (Question 7):**
           - Sign in to your own **GitHub** account (or **IBM Watson Studio / Skills Network** account).
           - Create a public repository (for example, `stock-revenue-analysis`) and upload `Stock_Revenue_Analysis.ipynb`.
           - Open the uploaded `.ipynb` file on GitHub, verify all outputs and headings render properly, and copy that exact URL from your browser address bar.
           - Paste your verified URL into the Question 7 submission box on Coursera.
        """
    )

st.subheader("Captured Screenshot Evidence (`screenshots/`)")
if SCREENSHOTS_DIR.exists():
    pngs = sorted(SCREENSHOTS_DIR.glob("*.png"))
    if pngs:
        cols = st.columns(2)
        for idx, png in enumerate(pngs):
            with cols[idx % 2]:
                st.image(str(png), caption=png.name, width="stretch")
    else:
        st.info("No PNG screenshots found in `screenshots/` yet.")
else:
    st.info("`screenshots/` folder not found yet.")
