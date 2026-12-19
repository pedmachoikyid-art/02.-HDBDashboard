# HDB Resale Price Dashboard - a simple Streamlit app for beginners.

# Import the two packages we need: streamlit (the web page) and pandas (the data).
import streamlit as st
import pandas as pd

# Make the page use the full width of the browser window, and set the browser tab title.
st.set_page_config(page_title="HDB Resale Price Dashboard", layout="wide")

# Paint the page a gentle pastel lavender with dark purple text (small bit of CSS).
lavender_style = """
<style>
.stApp { background-color: #F1ECFA; }
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label { color: #3E2C5F; }
</style>
"""
st.markdown(lavender_style, unsafe_allow_html=True)

# Show the big title at the top of the page.
st.title("HDB Resale Price Dashboard")

# Four different shades of lavender, one for each chart (light to dark).
bar_color = "#C3B1E1"
line_color = "#A78BD4"
scatter_color = "#8D6CC6"
area_color = "#7453B0"

# Read the CSV file into a pandas table called all_flats (read_csv loads a CSV file).
all_flats = pd.read_csv("hdb_data_fromJan2017onwards.csv")

# Build the list of flat types for the dropdown, starting with "All Flat Types".
flat_type_choices = ["All Flat Types"]
unique_flat_types = all_flats["flat_type"].unique()  # unique() gives each value once
sorted_flat_types = sorted(unique_flat_types)
for one_flat_type in sorted_flat_types:
    flat_type_choices.append(one_flat_type)

# Build the list of towns for the dropdown, starting with "All Towns".
town_choices = ["All Towns"]
unique_towns = all_flats["town"].unique()
sorted_towns = sorted(unique_towns)
for one_town in sorted_towns:
    town_choices.append(one_town)

# Put the two dropdowns side by side in two columns.
dropdown_left, dropdown_right = st.columns(2)
selected_flat_type = dropdown_left.selectbox("Flat type", flat_type_choices)
selected_town = dropdown_right.selectbox("Town", town_choices)

# Start with every flat, then keep only the flats that match each dropdown.
filtered_flats = all_flats
if selected_flat_type != "All Flat Types":
    flat_type_matches = filtered_flats["flat_type"] == selected_flat_type  # True/False for each row
    filtered_flats = filtered_flats[flat_type_matches]  # keep only the True rows
if selected_town != "All Towns":
    town_matches = filtered_flats["town"] == selected_town
    filtered_flats = filtered_flats[town_matches]

# If no flats are left, show a friendly message and stop the page here.
if len(filtered_flats) == 0:
    st.info("No flats match this flat type and town. Please try a different choice.")
    st.stop()

# Work out the numbers for the three summary cards.
number_of_flats = len(filtered_flats)  # len() counts the rows
median_price = filtered_flats["resale_price"].median()  # median() gives the middle value

# Group the flats by town and find each town's median price (groupby makes one group per town).
flats_grouped_by_town = filtered_flats.groupby("town")
median_price_by_town = flats_grouped_by_town["resale_price"].median()
most_expensive_town = median_price_by_town.idxmax()  # idxmax() gives the name with the highest value

# Show the three summary cards side by side.
card_one, card_two, card_three = st.columns(3)
card_one.metric("Number of Flats Sold", f"{number_of_flats:,}", border=True)
card_two.metric("Median Resale Price", f"S${median_price:,.0f}", border=True)
card_three.metric("Most Expensive Town", most_expensive_town, border=True)

# Turn the town medians into a table (reset_index turns the town names into a normal column).
median_price_by_town_table = median_price_by_town.reset_index()
median_price_by_town_table = median_price_by_town_table.rename(columns={"resale_price": "median_resale_price"})

# Group the flats by month and find each month's median price.
flats_grouped_by_month = filtered_flats.groupby("month")
median_price_by_month = flats_grouped_by_month["resale_price"].median()
median_price_by_month_table = median_price_by_month.reset_index()
median_price_by_month_table = median_price_by_month_table.rename(columns={"resale_price": "median_resale_price"})

# Take 1,000 random flats for the scatter chart (or all flats if there are fewer than 1,000).
if number_of_flats > 1000:
    sample_of_flats = filtered_flats.sample(n=1000, random_state=1)  # sample() picks random rows
else:
    sample_of_flats = filtered_flats

# Count how many flats were sold in each month (value_counts counts each month, sort_index puts months in order).
flats_sold_per_month = filtered_flats["month"].value_counts()
flats_sold_per_month = flats_sold_per_month.sort_index()
flats_sold_per_month_table = flats_sold_per_month.reset_index()
flats_sold_per_month_table.columns = ["month", "flats_sold"]

# Make a 2 x 2 grid: two columns, one for each row of charts.
top_left, top_right = st.columns(2)
bottom_left, bottom_right = st.columns(2)

# Chart 1: bar chart of median price by town, highest first.
top_left.subheader("Median Resale Price by Town")
top_left.bar_chart(
    median_price_by_town_table,
    x="town",
    y="median_resale_price",
    sort="-median_resale_price",
    color=bar_color,
    x_label="Town",
    y_label="Median resale price (S$)",
)

# Chart 2: line chart of median price for each month.
top_right.subheader("Median Resale Price by Month")
top_right.line_chart(
    median_price_by_month_table,
    x="month",
    y="median_resale_price",
    color=line_color,
    x_label="Month",
    y_label="Median resale price (S$)",
)

# Chart 3: scatter chart of floor area against resale price.
bottom_left.subheader("Floor Area vs Resale Price")
bottom_left.scatter_chart(
    sample_of_flats,
    x="floor_area_sqm",
    y="resale_price",
    color=scatter_color,
    x_label="Floor area (sqm)",
    y_label="Resale price (S$)",
)

# Chart 4: area chart of how many flats were sold each month.
bottom_right.subheader("Flats Sold per Month")
bottom_right.area_chart(
    flats_sold_per_month_table,
    x="month",
    y="flats_sold",
    color=area_color,
    x_label="Month",
    y_label="Number of flats sold",
)

# Find the 10 most expensive flats (nlargest picks the rows with the biggest resale_price).
ten_most_expensive_flats = filtered_flats.nlargest(10, "resale_price")

# Show them in a table below the charts.
st.subheader("10 Most Expensive Flats Sold")
st.dataframe(ten_most_expensive_flats, hide_index=True, width="stretch")
