import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Dataset Query App")

uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    # Read file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully!")

    # Basic info
    st.write("### Dataset Info")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.write("### First 5 Rows")
    st.dataframe(df.head())

    # User query
    query = st.text_input("Ask a question about the data")

    if query:
        q = query.lower()

        if "row" in q:
            st.write("Number of rows:", df.shape[0])

        elif "column" in q:
            st.write("Columns are:")
            st.write(list(df.columns))

        elif "average" in q or "mean" in q:
            numeric_cols = df.select_dtypes(include="number")
            st.write("Average values:")
            st.write(numeric_cols.mean())

        elif "chart" in q or "plot" in q:
            numeric_cols = df.select_dtypes(include="number")
            if not numeric_cols.empty:
                col = numeric_cols.columns[0]
                fig, ax = plt.subplots()
                ax.hist(numeric_cols[col])
                st.pyplot(fig)
            else:
                st.write("No numeric column found for chart.")

        else:
            st.write("Sorry, I didn't understand the question.")
