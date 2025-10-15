import io
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Excel → Markdown Table", page_icon="📄", layout="centered")
st.title("📄 Excel → Markdown Table")

uploaded = st.file_uploader("Upload an Excel file", type=["xlsx", "xls"])

if uploaded:
    try:
        # Read workbook & let user pick a sheet
        xls = pd.ExcelFile(uploaded)
        sheet = st.selectbox("Choose a sheet", xls.sheet_names, index=0)

        # Read selected sheet
        df = pd.read_excel(xls, sheet_name=sheet, dtype=object)

        # Optional cleanups
        with st.expander("↕️ Options"):
            include_index = st.checkbox("Include row index", value=False)
            fill_na = st.checkbox("Replace empty cells with ''", value=True)
            max_rows = st.number_input("Limit rows (0 = all)", min_value=0, value=0, step=1)

        if fill_na:
            df = df.fillna("")

        if max_rows and max_rows > 0:
            df = df.head(int(max_rows))

        # Convert to Markdown
        md_table = df.to_markdown(index=include_index)

        st.subheader("Rendered Markdown table")
        st.markdown(md_table)

        st.subheader("Markdown source")
        st.code(md_table, language="markdown")

        st.download_button(
            "⬇️ Download as .md",
            data=md_table.encode("utf-8"),
            file_name=f"{sheet}.md",
            mime="text/markdown",
        )

        st.caption(f"Rows: {len(df)} · Columns: {len(df.columns)}")
    except Exception as e:
        st.error(f"Couldn't read that Excel file. Details: {e}")
else:
    st.info("Upload an .xlsx/.xls to begin.")
