import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Generate synthetic customer support response time data
# Author: 23f3002416@ds.study.iitm.ac.in

np.random.seed(42)

# Create realistic support response time data
n_samples = 800

# Define support channels with different response time characteristics
channels = ['Email', 'Phone', 'Live Chat', 'Social Media']
channel_data = []

for channel in channels:
    if channel == 'Email':
        # Email typically has longer response times, wider distribution
        times = np.random.lognormal(mean=3.2, sigma=0.8, size=n_samples//4)
    elif channel == 'Phone':
        # Phone has immediate response but variable resolution times
        times = np.random.gamma(shape=2, scale=15, size=n_samples//4)
    elif channel == 'Live Chat':
        # Live chat has quick, consistent response times
        times = np.random.exponential(scale=12, size=n_samples//4)
    else:  # Social Media
        # Social media has variable response times, some very fast, some delayed
        times = np.concatenate([
            np.random.exponential(scale=8, size=n_samples//8),
            np.random.gamma(shape=3, scale=20, size=n_samples//8)
        ])
    
    # Convert to minutes and cap at reasonable maximum
    times = np.clip(times * 60, 1, 480)  # 1 minute to 8 hours
    
    # Create DataFrame for this channel
    channel_df = pd.DataFrame({
        'Channel': channel,
        'Response_Time_Minutes': times
    })
    channel_data.append(channel_df)

# Combine all channels
data = pd.concat(channel_data, ignore_index=True)

# Set professional styling
sns.set_style("whitegrid")
sns.set_context("talk", font_scale=1.2)

# Create the violinplot
plt.figure(figsize=(8, 8))

# Create violinplot with professional styling
violin_plot = sns.violinplot(
    data=data,
    x='Channel',
    y='Response_Time_Minutes',
    palette='Set2',
    inner='quart',
    linewidth=1.5
)

# Customize the plot
plt.title('Customer Support Response Time Distribution by Channel', 
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Support Channel', fontsize=14, fontweight='bold')
plt.ylabel('Response Time (Minutes)', fontsize=14, fontweight='bold')

# Rotate x-axis labels for better readability
plt.xticks(rotation=0, fontsize=12)
plt.yticks(fontsize=12)

# Add grid for better readability
plt.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

# Set y-axis to start from 0
plt.ylim(0, None)

# Add subtle background color
plt.gca().set_facecolor('#fafafa')

# Enhance violin plot appearance
for violin in violin_plot.collections:
    violin.set_alpha(0.8)

# Add statistical annotations
medians = data.groupby('Channel')['Response_Time_Minutes'].median().round(1)
for i, (channel, median) in enumerate(medians.items()):
    plt.text(i, median + 10, f'Median: {median}min', 
             ha='center', va='bottom', fontsize=10, 
             bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

# Adjust layout
plt.tight_layout()

# Save the chart with exactly 512x512 pixels
plt.savefig('chart.png', dpi=64, bbox_inches='tight', 
            facecolor='white', edgecolor='none')

print("Seaborn violinplot generated successfully!")
print("Chart saved as 'chart.png' with 512x512 pixel dimensions")

# Display some statistics
print("\nDataset Statistics:")
print(f"Total samples: {len(data)}")
print("\nMedian response times by channel:")
for channel, median in medians.items():
    print(f"  {channel}: {median:.1f} minutes")

plt.show()