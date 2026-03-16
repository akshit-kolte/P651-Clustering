
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# To make sure `df` is available, for a standalone script, you'd load it here.
# For this demonstration, we'll assume df is pre-loaded or load a dummy.

# In a real scenario, you would either load your df from a file (e.g., CSV, Parquet)
# or pass it from your main script.
# For this demonstration, we'll assume df exists globally or re-create a minimal one.
# If you run this script standalone, uncomment and modify the following line:
# df = pd.read_csv('your_processed_data.csv') # Or load from joblib or another format

# If df is not globally available when this script runs standalone, it will error.
# For the purpose of this example, we assume it runs in an environment where df is defined.

# For standalone execution example, let's create a dummy df if it doesn't exist
# This part would be removed if `df` is loaded from a file.
if 'df' not in globals():
    st.warning("DataFrame 'df' not found in global scope. Creating a dummy DataFrame for demonstration.")
    data = {
        'Birth Rate': [0.02, 0.05, 0.043, 0.027],
        'Business Tax Rate': [0.41, 0.41, 0.41, 0.41],
        'CO2 Emissions': [87931.0, 9542.0, 1617.0, 4276.0],
        'Country': ['Algeria', 'Angola', 'Benin', 'Botswana'],
        'GDP': [5.4e10, 9.1e9, 2.3e9, 5.7e9],
        'Life Expectancy Female': [75.0, 52.0, 62.0, 69.0],
        'cluster': [0, 2, 2, 2]
    }
    df = pd.DataFrame(data)

# Streamlit title
st.title('World Development Clustering Analysis')

st.write("## Data Overview")
st.write(df.head())

# Display descriptive statistics
st.write("## Descriptive Statistics")
st.write(df.describe())

# Display cluster distribution
st.write("## Cluster Distribution")
fig_count, ax_count = plt.subplots(figsize=(8, 6))
sns.countplot(x='cluster', data=df, palette='viridis', ax=ax_count)
ax_count.set_title('Distribution of Countries Across Clusters')
ax_count.set_xlabel('Cluster')
ax_count.set_ylabel('Number of Countries')
st.pyplot(fig_count)

# Interactive Scatter Plot
st.write("## Interactive Cluster Visualization")

# Get numerical columns for feature selection
numerical_cols = df.select_dtypes(include=['number']).columns.tolist()
# Exclude 'cluster' from selectable features for axes, as it's used for hue
if 'cluster' in numerical_cols:
    numerical_cols.remove('cluster')

# Ensure default selections are valid even if columns are missing in a dummy df
default_x = 'GDP'
default_y = 'Life Expectancy Female'

x_axis_idx = numerical_cols.index(default_x) if default_x in numerical_cols else 0
y_axis_idx = numerical_cols.index(default_y) if default_y in numerical_cols else (1 if len(numerical_cols) > 1 else 0)

x_axis = st.selectbox('Select feature for X-axis', numerical_cols, index=x_axis_idx)
y_axis = st.selectbox('Select feature for Y-axis', numerical_cols, index=y_axis_idx)

# Create scatter plot
fig_scatter, ax_scatter = plt.subplots(figsize=(10, 8))
sns.scatterplot(x=df[x_axis], y=df[y_axis], hue=df['cluster'], palette='viridis', s=100, alpha=0.7, ax=ax_scatter)
ax_scatter.set_title(f'Clusters based on {x_axis} vs {y_axis}')
ax_scatter.set_xlabel(x_axis)
ax_scatter.set_ylabel(y_axis)
st.pyplot(fig_scatter)
