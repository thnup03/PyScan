import streamlit as st
import pandas as pd
from analyzer.csv_analyzer import analyze_csv
from analyzer.log_parser import analyze_log_txt

st.title("PyScanPro Web Analyzer")
st.write("Upload a '.csv', '.log', or '.txt' file.")

file = st.file_uploader("Upload your file", type=["csv", "log", "txt"])

if file:
    file_name = file.name.lower()

    # CSV Handling 
    if file_name.endswith(".csv"):
        results = analyze_csv(file)
        st.subheader("CSV File Analysis Result")
        st.json(results)

        # Reset pointer and preview CSV
        file.seek(0)
        try:
            df = pd.read_csv(file)
            st.subheader("Data Preview")
            st.dataframe(df.head())

            # Missing values chart
            if "missing_values" in results:
                st.subheader("Missing Values per Column")
                missing_series = pd.Series(results["missing_values"])
                st.bar_chart(missing_series)

            # Numeric column summary
            num_cols = df.select_dtypes(include="number").columns.tolist()
            if num_cols:
                st.subheader("Numeric Columns Summary")
                st.write(df[num_cols].describe())

        except Exception as e:
            st.error(f"Could not preview CSV: {e}")

    #LOG / TXT Handling 
    elif file_name.endswith(".log") or file_name.endswith(".txt"):
        results = analyze_log_txt(file)
        st.subheader("Log/TXT File Analysis Results")
        st.json(results)

        # Bar chart for log counts
        counts_series = pd.Series({
            "ERROR": results.get("error_count", 0),
            "WARNING": results.get("warning_count", 0),
            "INFO": results.get("info_count", 0)
        })
        st.subheader("Log Severity Counts")
        st.bar_chart(counts_series)

        # Preview first 10 lines
        file.seek(0)
        try:
            prelog = file.read().decode("utf-8", errors="replace").splitlines()[:10]
            st.subheader("Log/TXT File Preview")
            st.text("\n".join(prelog))
        except Exception as e:
            st.error(f"Could not preview log/txt file: {e}")

    #Unsupported File
    else:
        st.error("Incorrect file type")
