import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from PIL import Image
import io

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
sns.set_context("talk", font_scale=1.0)

# Create the violinplot
fig, ax = plt.subplots(figsize=(8, 8), dpi=64)

# Create violinplot with professional styling
violin_plot = sns.violinplot(
    data=data,
    x='Channel',
    y='Response_Time_Minutes',
    hue='Channel',  # Fix deprecation warning
    palette='Set2',
    inner='quart',
    linewidth=1.5,
    legend=False,
    ax=ax
)

# Customize the plot
ax.set_title('Customer Support Response Time Distribution by Channel', 
            fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('Support Channel', fontsize=11, fontweight='bold')
ax.set_ylabel('Response Time (Minutes)', fontsize=11, fontweight='bold')

# Rotate x-axis labels for better readability
ax.tick_params(axis='x', labelsize=10)
ax.tick_params(axis='y', labelsize=10)

# Add grid for better readability
ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

# Set y-axis to start from 0
ax.set_ylim(0, None)

# Add subtle background color
ax.set_facecolor('#fafafa')

# Enhance violin plot appearance
for violin in violin_plot.collections:
    violin.set_alpha(0.8)

# Add statistical annotations
medians = data.groupby('Channel')['Response_Time_Minutes'].median().round(1)
for i, (channel, median) in enumerate(medians.items()):
    ax.text(i, median + 10, f'Median: {median}min', 
           ha='center', va='bottom', fontsize=8, 
           bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

# Adjust layout
plt.tight_layout()

# Save to buffer first, then resize to exactly 512x512
buf = io.BytesIO()
plt.savefig(buf, format='png', dpi=64, bbox_inches='tight', 
           facecolor='white', edgecolor='none', pad_inches=0.1)
buf.seek(0)

# Load and resize to exactly 512x512 pixels
img = Image.open(buf)
img_resized = img.resize((512, 512), Image.LANCZOS)
img_resized.save('chart.png')

plt.close()

print("Seaborn violinplot generated successfully!")
print("Chart saved as 'chart.png' with exactly 512x512 pixel dimensions")

# Display some statistics
print("\nDataset Statistics:")
print(f"Total samples: {len(data)}")
print("\nMedian response times by channel:")
for channel, median in medians.items():
    print(f"  {channel}: {median:.1f} minutes")

# Verify final dimensions
final_img = Image.open('chart.png')
print(f"\nFinal image dimensions: {final_img.size}")

plt.show()