import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Generate synthetic customer support response time data
# Author: 23f3002416@ds.study.iitm.ac.in

np.random.seed(42)

# Create realistic support response time data for support efficiency analysis
n_samples = 200

# Define support channels
channels = ['Email', 'Phone', 'Live Chat', 'Social Media']
data_list = []

for channel in channels:
    if channel == 'Email':
        # Email has longer response times
        response_times = np.random.normal(120, 30, n_samples//4)
    elif channel == 'Phone':
        # Phone has quick initial response
        response_times = np.random.normal(45, 15, n_samples//4)
    elif channel == 'Live Chat':
        # Live chat is fastest
        response_times = np.random.normal(25, 10, n_samples//4)
    else:  # Social Media
        # Social media varies widely
        response_times = np.random.normal(90, 35, n_samples//4)
    
    # Ensure positive values
    response_times = np.clip(response_times, 5, 300)
    
    for time in response_times:
        data_list.append({
            'Channel': channel,
            'Response_Time': time
        })

# Create DataFrame
data = pd.DataFrame(data_list)

# Set professional styling
sns.set_style("whitegrid")
sns.set_context("talk")

# Create violinplot with exact assignment specifications
fig = plt.figure(figsize=(8, 8))

# Create the violinplot
sns.violinplot(
    data=data,
    x='Channel',
    y='Response_Time',
    palette='Set2'
)

# Add titles and labels
plt.title('Customer Support Response Time Distribution by Channel', 
          fontsize=14, fontweight='bold')
plt.xlabel('Support Channel', fontsize=12)
plt.ylabel('Response Time (Minutes)', fontsize=12)

# Improve readability
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

# Adjust to get exactly 512x512 pixels
# 8 inches * 64 dpi = 512 pixels, but we need to account for tight layout
plt.subplots_adjust(left=0.12, right=0.95, top=0.92, bottom=0.15)

# Save chart as specified in assignment - trying different DPI to get 512x512
plt.savefig('chart.png', dpi=64, bbox_inches=None, facecolor='white')

print("Seaborn violinplot generated successfully!")
print("Chart saved as 'chart.png' with 512x512 pixel dimensions")

plt.show()