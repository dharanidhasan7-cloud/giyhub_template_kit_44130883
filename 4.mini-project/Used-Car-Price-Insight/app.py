
import streamlit as st
import pandas as pd
import os

from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get Groq API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# CarWise AI - Price Explanation Function

def generate_price_explanation(
    selected_car,
    verdict,
    median_price,
    comparable_cars
):
    try:
        client = Groq(api_key=GROQ_API_KEY)

        # Send only necessary car information
        car_details = {
            "brand": str(selected_car["brand"]),
            "model": str(selected_car["model"]),
            "year": int(selected_car["year"]),
            "km_driven": int(selected_car["km_driven"]),
            "fuel": str(selected_car["fuel"]),
            "asking_price": float(selected_car["price_lakhs"]),
            "median_price": float(median_price),
            "verdict": verdict
        }

        comparable_details = comparable_cars[
            ["year", "km_driven", "fuel", "price_lakhs"]
        ].to_dict(orient="records")

        
        prompt = f"""
        You are CarWise AI, a professional used car price analyst.

        Analyze the selected car using the provided data.

        Selected Car:
        {car_details}

        Comparable Cars:
        {comparable_details}

        Explain the following:

        1. State clearly whether the asking price is LOW, FAIR, or HIGH.
        2. Compare the asking price with the comparable median price.
        3. Explain what the comparable car data tells the buyer.
        4. Give a practical recommendation about negotiating.

        Response format:
        - Price Verdict
        - Price Comparison
        - Data Analysis
        - Buyer Recommendation

        Use simple language that a first-time car buyer can understand.

        IMPORTANT RULES:
        - The verdict is calculated by Pandas and is final.
        - Never change the provided verdict.
        - Use only the supplied car and comparable data.
        - Do not invent market prices or vehicle defects.
        - Do not claim that the car is mechanically good or bad.
        - Clearly state that this is an estimated price insight,
          not a professional vehicle valuation.
        """


        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are CarWise AI, a professional "
                        "used car price insight assistant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Unable to generate AI explanation: {e}"
    
# CarWise AI - Negotiation Points

def generate_negotiation_points(
    selected_car,
    median_price,
    comparable_cars
):
    try:
        client = Groq(api_key=GROQ_API_KEY)

        car_details = {
            "brand": str(selected_car["brand"]),
            "model": str(selected_car["model"]),
            "year": int(selected_car["year"]),
            "km_driven": int(selected_car["km_driven"]),
            "asking_price": float(selected_car["price_lakhs"]),
            "median_price": float(median_price)
        }

        comparable_details = comparable_cars[
            ["year", "km_driven", "price_lakhs"]
        ].to_dict(orient="records")

        prompt = f"""
        Generate exactly 3 negotiation points.

        Selected Car:
        {car_details}

        Comparable Cars:
        {comparable_details}

        Generate exactly three numbered suggestions.

        1. Compare asking price with median price.
        2. Consider vehicle age and kilometres driven.
        3. Suggest a reasonable negotiation strategy.

        Do not invent defects or market prices.
        Use simple professional language.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are CarWise AI, a professional "
                        "used car negotiation assistant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Unable to generate negotiation points: {e}"


# CarWise AI - Pre-purchase Checklist

def generate_purchase_checklist(selected_car):

    try:
        client = Groq(api_key=GROQ_API_KEY)

        # Get selected car information
        brand = selected_car["brand"]
        model = selected_car["model"]
        year = int(selected_car["year"])
        fuel = selected_car["fuel"]

        # Calculate vehicle age
        vehicle_age = 2026 - year

        prompt = f"""
        Generate a pre-purchase checklist for this used car.

        Car Brand: {brand}
        Car Model: {model}
        Manufacturing Year: {year}
        Vehicle Age: {vehicle_age} years
        Fuel Type: {fuel}

        Create a checklist tailored to this vehicle.

        Include:
        1. Engine and mechanical checks.
        2. Fuel-specific checks.
        3. Age-related maintenance checks.
        4. Tyres, brakes and suspension.
        5. Documents and service history.

        Give 8 to 10 practical checklist points.

        Use simple language and bullet points.

        Important:
        Do not claim that the vehicle has any defects.
        These are inspection recommendations only.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are CarWise AI, a professional "
                        "used car inspection assistant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Unable to generate checklist: {e}"



# Page configuration
st.set_page_config(
    page_title="Used Car Price Insight Assistant",
    page_icon="🚗",
    layout="wide"
)

# Application heading
st.title("🚗 Used Car Price Insight Assistant")
st.write("Find out whether a used car's asking price is fair!")



# Load CSV dataset
try:
    
    # Display example dataset
    st.subheader("📋 Example CSV Dataset")

    sample_df = pd.read_csv("data/used_cars.csv")

    st.write("Here is a preview of the sample used car dataset:")
    st.dataframe(sample_df.head(10), width="stretch")

    st.caption("Showing the first 10 rows of the sample dataset.")
    # Download sample dataset
    with open("data/used_cars.csv", "rb") as sample_file:
        sample_csv = sample_file.read()

    st.download_button(
        label="📥 Download Sample CSV",
        data=sample_csv,
        file_name="used_cars.csv",
        mime="text/csv"
)
    st.subheader("📂 Upload Used Cars Dataset")
    uploaded_file = st.file_uploader(
        "Choose your used_cars.csv file",
        type=["csv"]
    )

    
    if uploaded_file is not None:
        try:
          df = pd.read_csv(uploaded_file)

        except pd.errors.EmptyDataError:
            st.error("The uploaded CSV file is empty!")
            st.stop()

        except Exception as e:
            st.error(f"Unable to read CSV file: {e}")
            st.stop()

        st.success("Uploaded dataset successfully!")

    else:
        st.info("Please upload a CSV file to continue.")
        st.stop()
    
    
    # Validate dataset
    if df.empty:
        st.error("The uploaded CSV file is empty.")
        st.stop()

    required_columns = [
        "car_id",
        "brand",
        "model",
        "year",
        "km_driven",
        "fuel",
        "owners",
        "price_lakhs"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(
            f"Missing required columns: {missing_columns}"
        )
        st.stop()

    # Validate numeric columns
    numeric_columns = [
        "car_id",
        "year",
        "km_driven",
        "owners",
        "price_lakhs"
    ]

    invalid_columns = []

    for col in numeric_columns:
        converted = pd.to_numeric(df[col], errors="coerce")

        if converted.isna().any():
            invalid_columns.append(col)
        else:
            df[col] = converted

    if invalid_columns:
        st.error(
            f"Invalid or missing numeric values in: {invalid_columns}"
        )
        st.stop()

    # Validate positive and sensible values

    if (df["price_lakhs"] <= 0).any():
        st.error("Car price must be greater than zero.")
        st.stop()

    if (df["km_driven"] < 0).any():
        st.error("Kilometres driven cannot be negative.")
        st.stop()

    if (df["owners"] <= 0).any():
        st.error("Number of owners must be at least 1.")
        st.stop()

    if (df["year"] < 1900).any() or (df["year"] > 2026).any():
        st.error("Invalid manufacturing year.")
        st.stop()

    if (df["car_id"] <= 0).any():
        st.error("Car ID must be greater than zero.")
        st.stop()



    st.success("Dataset loaded successfully!")

    # Display dataset
    st.subheader("Used Cars Dataset")
    st.dataframe(df, width="stretch")

    # Display dataset information
    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Cars", len(df))
    col2.metric("Total Brands", df["brand"].nunique())
    col3.metric(
        "Average Price",
        f"₹{df['price_lakhs'].mean():.2f} Lakhs"
    )

    # Car Selection
    st.header("🔍 Select Your Car")

    selected_brand = st.selectbox(
        "Select Brand",
        sorted(df["brand"].unique())
    )

    # Filter models based on selected brand
    brand_cars = df[df["brand"] == selected_brand]

    selected_model = st.selectbox(
        "Select Model",
        sorted(brand_cars["model"].unique())
    )

    # Filter cars based on brand and model
    model_cars = brand_cars[
        brand_cars["model"] == selected_model
    ]

    selected_car_id = st.selectbox(
        "Select Car ID",
        model_cars["car_id"].tolist()
    )

    selected_car = model_cars[
        model_cars["car_id"] == selected_car_id
    ].iloc[0]

    st.subheader("Selected Car Details")

    st.write("Brand:", selected_car["brand"])
    st.write("Model:", selected_car["model"])
    st.write("Year:", selected_car["year"])
    st.write("Kilometres:", selected_car["km_driven"])
    st.write("Fuel:", selected_car["fuel"])
    st.write("Asking Price:", selected_car["price_lakhs"], "Lakhs")

    # Find Comparable Cars

    st.header("🔎 Comparable Cars")

    comparable_cars = df[
        (df["model"] == selected_car["model"]) &
        (df["year"].between(
            selected_car["year"] - 2,
            selected_car["year"] + 2
        )) &
        (df["km_driven"].between(
            selected_car["km_driven"] - 20000,
            selected_car["km_driven"] + 20000
        )) &
        (df["car_id"] != selected_car["car_id"])
    ]

    st.write(
        "Number of comparable cars:",
        len(comparable_cars)
    )

    if len(comparable_cars) >= 3:

        st.success("Enough comparable cars found!")

        # Display comparable cars
        st.dataframe(
            comparable_cars,
            width="stretch"
        )

        # Calculate median price
        median_price = comparable_cars["price_lakhs"].median()

        st.metric(
            "Comparable Median Price",
            f"₹{median_price:.2f} Lakhs"
        )

        # Calculate 10% price range

        lower_limit = median_price * 0.90
        upper_limit = median_price * 1.10

        # Get selected car asking price

        asking_price = selected_car["price_lakhs"]

        # Generate price verdict using Pandas rule

        st.subheader("💰 Price Verdict")

        if asking_price < lower_limit:

            verdict = "LOW"
            st.success("🟢 LOW - Good price!")

        elif asking_price > upper_limit:

            verdict = "HIGH"
            st.error("🔴 HIGH - Price is above market comparison!")

        else:

            verdict = "FAIR"
            st.success("🟢 FAIR - Price is within the expected range!")

        # Display price comparison

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Asking Price",
            f"₹{asking_price:.2f} Lakhs"
        )

        col2.metric(
            "Median Price",
            f"₹{median_price:.2f} Lakhs"
        )

        col3.metric(
            "Difference",
            f"₹{asking_price - median_price:.2f} Lakhs"
        )

        st.write(
            f"Acceptable price range: "
            f"₹{lower_limit:.2f} - ₹{upper_limit:.2f} Lakhs"
        )

        # Price Comparison Chart

        st.subheader("📊 Price Comparison Chart")

        chart_data = pd.concat([
            comparable_cars[["car_id", "price_lakhs"]],
            pd.DataFrame([{
                "car_id": selected_car["car_id"],
                "price_lakhs": asking_price
            }])
        ], ignore_index=True)

        chart_data["car_id"] = chart_data["car_id"].astype(str)

        chart_data = chart_data.rename(
            columns={
                "car_id": "Car ID",
                "price_lakhs": "Price (Lakhs)"
            }
        )

        st.bar_chart(
            chart_data.set_index("Car ID")
        )


        # CarWise AI Price Explanation

        st.header("🤖 CarWise AI Analysis")

        if st.button("Generate AI Price Explanation"):

            with st.spinner("CarWise AI is analyzing the car..."):

                explanation = generate_price_explanation(
                    selected_car,
                    verdict,
                    median_price,
                    comparable_cars
                )

                st.subheader("AI Price Explanation")
                st.write(explanation)


        # CarWise AI Pre-purchase Checklist

        st.subheader("📋 Pre-purchase Checklist")

        if st.button("Generate Pre-purchase Checklist"):

            with st.spinner("CarWise AI is preparing your checklist..."):

                checklist = generate_purchase_checklist(
                    selected_car
                )

                st.markdown("### Your Car Inspection Checklist")
                st.write(checklist)

        # CarWise AI Negotiation Points

        st.subheader("🤝 AI Negotiation Assistant")

        if st.button("Generate 3 Negotiation Points"):

            with st.spinner("CarWise AI is preparing negotiation strategies..."):

                negotiation = generate_negotiation_points(
                    selected_car,
                    median_price,
                    comparable_cars
                )

                st.markdown("### Your Negotiation Strategies")
                st.write(negotiation)


    else:
        st.warning(
            "Not enough data to generate a price verdict. "
            "At least 3 comparable cars are required."
        )



except FileNotFoundError:
    st.error("CSV file not found! Check the data folder.")
