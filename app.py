import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Event Attendance Dashboard")

# Upload CSV
uploaded_file = st.file_uploader("Upload your event attendance CSV", type=["csv"])

if uploaded_file:
    try:
        # Read CSV
        data = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data")
        st.dataframe(data)

        # Check required columns
        required_columns = ['Event', 'Category', 'Attendance']
        if all(col in data.columns for col in required_columns):

            # ----------------------
            # 1️⃣ Total Attendance per Event
            # ----------------------
            event_attendance = data.groupby('Event')['Attendance'].sum()
            st.subheader("Total Attendance per Event")
            st.dataframe(event_attendance.rename("Total Attendees").reset_index())

            # Most popular event
            most_popular_event = event_attendance.idxmax()
            st.markdown(f"*Most Popular Event:* {most_popular_event} ({event_attendance.max()} attendees)")

            # ----------------------
            # 2️⃣ Event Attendance Bar Chart
            # ----------------------
            st.subheader("Event Attendance Bar Chart")
            fig1, ax1 = plt.subplots()
            event_attendance.plot(kind='bar', color='skyblue', ax=ax1)
            ax1.set_ylabel("Number of Attendees")
            ax1.set_xlabel("Event")
            ax1.set_title("Attendance per Event")
            st.pyplot(fig1)

            # ----------------------
            # 3️⃣ Category-wise Attendance Bar Chart
            # ----------------------
            category_attendance = data.groupby('Category')['Attendance'].sum()
            st.subheader("Category-wise Attendance")
            fig2, ax2 = plt.subplots()
            category_attendance.plot(kind='bar', color='lightgreen', ax=ax2)
            ax2.set_ylabel("Number of Attendees")
            ax2.set_xlabel("Category")
            ax2.set_title("Attendance per Category")
            st.pyplot(fig2)

        else:
            st.warning("CSV must have 'Event', 'Category', and 'Attendance' columns")

    except Exception as e:
        st.error(f"Error reading CSV: {e}")

else:
    st.info("Please upload a CSV file to get started.")