import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 My Data Analysis Dashboard")

st.write("Upload your own CSV dataset")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:

    df = pd.read_csv(file)

    st.subheader("Dataset")
    st.dataframe(df)

    st.subheader("Dataset Information")

    st.write("Total Rows:", df.shape[0])
    st.write("Total Columns:", df.shape[1])

    st.subheader("Statistical Analysis")

    st.write(df.describe())

    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    if len(numeric_columns) > 0:

        column = st.selectbox("Select a column for analysis",numeric_columns)

        st.write("Average:", df[column].mean())
        st.write("Maximum:", df[column].max())
        st.write("Minimum:", df[column].min())

        st.subheader("Data Visualization")

        fig, ax = plt.subplots()

        df[column].plot(kind="bar", ax=ax)

        ax.set_title(column + " Analysis")
        ax.set_xlabel("Records")
        ax.set_ylabel(column)

        st.pyplot(fig)

    else:
        st.warning("No numeric columns found.")

    st.success("Dataset analysis completed!")
