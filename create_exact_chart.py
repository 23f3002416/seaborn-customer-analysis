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
channels = ['Email', 'Phone', 'Live Chat', 'Social Media']
channel_data = []

for channel in channels:
    if channel == 'Email':
        times = np.random.lognormal(mean=3.2, sigma=0.8, size=n_samples//4)
    elif channel == 'Phone':
        times = np.random.gamma(shape=2, scale=15, size=n_samples//4)
    elif channel == 'Live Chat':
        times = np.random.exponential(scale=12, size=n_samples//4)
    else:  # Social Media
        times = np.concatenate([
            np.random.exponential(scale=8, size=n_samples//8),
            np.random.gamma(shape=3, scale=20, size=n_samples//8)
        ])
    
    times = np.clip(times * 60, 1, 480)
    channel_df = pd.DataFrame({
        'Channel': channel,
        'Response_Time_Minutes': times
    })
    channel_data.append(channel_df)

data = pd.concat(channel_data, ignore_index=True)

# Create plot
sns.set_style("whitegrid")
sns.set_context("talk", font_scale=1.0)

# Create figure with specific size that will result in 512x512
fig, ax = plt.subplots(figsize=(8, 8), dpi=64)

# Create violinplot
violin_plot = sns.violinplot(
    data=data,
    x='Channel',
    y='Response_Time_Minutes',
    hue='Channel',
    palette='Set2',
    inner='quart',
    linewidth=1.5,
    legend=False,
    ax=ax
)

# Customize
ax.set_title('Customer Support Response Time Distribution by Channel', 
            fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('Support Channel', fontsize=11, fontweight='bold')
ax.set_ylabel('Response Time (Minutes)', fontsize=11, fontweight='bold')
ax.tick_params(axis='x', labelsize=10)
ax.tick_params(axis='y', labelsize=10)
ax.grid(True, alpha=0.3)
ax.set_ylim(0, None)
ax.set_facecolor('#fafafa')

for violin in violin_plot.collections:
    violin.set_alpha(0.8)

# Add medians
medians = data.groupby('Channel')['Response_Time_Minutes'].median().round(1)
for i, (channel, median) in enumerate(medians.items()):
    ax.text(i, median + 10, f'Median: {median}min', 
           ha='center', va='bottom', fontsize=8, 
           bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

# Remove margins to get exact size
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

# Save to memory buffer first
buf = io.BytesIO()
plt.savefig(buf, format='png', dpi=64, bbox_inches='tight', 
           facecolor='white', edgecolor='none', pad_inches=0.1)
buf.seek(0)

# Load image and resize to exactly 512x512
img = Image.open(buf)
img_resized = img.resize((512, 512), Image.LANCZOS)

# Save final image
img_resized.save('chart.png')

plt.close()

print("Chart created with exactly 512x512 pixels!")

# Verify
final_img = Image.open('chart.png')
print(f"Final image size: {final_img.size}")