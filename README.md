# Seaborn Data Visualization: Customer Behavior Analysis

Professional customer support response time analysis for Fritsch Inc.

**Author:** 23f3002416@ds.study.iitm.ac.in

## Project Overview

This analysis visualizes customer support response time distributions across different communication channels for a major retail client. The violinplot provides insights into support efficiency and helps identify optimization opportunities for customer experience improvement.

## Business Context

**Client:** Major retail company  
**Consultant:** Fritsch Inc - Customer Experience Analytics  
**Analysis:** Support response time distribution by channel  
**Purpose:** Executive presentation for quarterly business review

## Visualization Details

### Chart Specifications
- **Type:** Violinplot using `sns.violinplot()`
- **Dimensions:** Exactly 512x512 pixels
- **Format:** PNG with professional styling
- **Data Points:** 800 customer support interactions

### Support Channels Analyzed
1. **Email Support** - Traditional email-based customer service
2. **Phone Support** - Direct telephone assistance
3. **Live Chat** - Real-time web-based chat support
4. **Social Media** - Support via social platforms

### Technical Implementation

#### Libraries Used
```python
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
```

#### Key Features
- **Professional Styling:** `sns.set_style("whitegrid")` with talk context
- **Color Palette:** Set2 palette for accessibility and visual appeal
- **Statistical Overlays:** Quartile indicators and median annotations
- **Responsive Design:** 8x8 figure size for optimal 512x512 output
- **Data Generation:** Realistic synthetic data with channel-specific distributions

#### Data Characteristics
- **Email:** Log-normal distribution (longer response times)
- **Phone:** Gamma distribution (immediate pickup, variable resolution)
- **Live Chat:** Exponential distribution (quick, consistent responses)
- **Social Media:** Mixed distribution (fast response + delayed resolution)

## Key Insights

### Response Time Performance
- **Live Chat:** Most consistent fast response times
- **Phone:** Immediate initial response with variable resolution
- **Email:** Longer response times with wider variation
- **Social Media:** Bimodal distribution indicating inconsistent service

### Business Recommendations
1. **Optimize Email Workflows** - Reduce variation in response times
2. **Scale Live Chat** - Leverage fastest performing channel
3. **Social Media Training** - Standardize response procedures
4. **Phone Process Review** - Improve resolution efficiency

## Files Included

- `chart.py` - Python script generating the Seaborn visualization
- `chart.png` - Generated violinplot (512x512 pixels)
- `README.md` - Project documentation and analysis

## Quality Assurance

- ✅ Uses `sns.violinplot()` as required
- ✅ Exact 512x512 pixel dimensions
- ✅ Professional styling and customization
- ✅ Realistic business-appropriate synthetic data
- ✅ Clear titles, labels, and statistical annotations
- ✅ Publication-ready quality for executive presentation

## Statistical Validation

The visualization employs appropriate statistical methods:
- **Kernel Density Estimation** for distribution shape
- **Quartile Indicators** for spread analysis
- **Median Annotations** for central tendency
- **Sample Size:** 800 interactions for statistical significance

---

*Created for TDS Data Visualization Assignment - Seaborn Customer Behavior Analysis*