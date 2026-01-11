import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Load all CSV files
print("Loading data...")
traffic_data = pd.read_csv('website_traffic_data.csv')
keyword_data = pd.read_csv('keyword.csv')
search_volume = pd.read_csv('search_volume.csv')
keyword_difficulty = pd.read_csv('keyword_difficulty.csv')

# Standardize column names
traffic_data.columns = traffic_data.columns.str.strip()
keyword_data.columns = keyword_data.columns.str.strip()
search_volume.columns = search_volume.columns.str.strip()
keyword_difficulty.columns = keyword_difficulty.columns.str.strip()

# Rename columns to use underscores for easier access
traffic_data.rename(columns={
    'Keyword ID': 'keyword_ID',
    'Last Seen': 'last_seen',
    'Search Volume': 'Search_Volume',
    'Traffic (%)': 'Traffic_Percent',
    'Traffic Cost': 'Traffic_Cost',
    'Traffic Cost (%)': 'Traffic_Cost_Percent',
    'Number of Results': 'Number_of_Results',
    'Keyword Difficulty': 'Keyword_difficulty',
    'Previous position': 'previous_positions',
    'Position': 'positions',
    'Keyword': 'keyword',
    'Title': 'title'
}, inplace=True)

keyword_data.rename(columns={'Keyword ID': 'keyword_ID', 'Keyword': 'keyword'}, inplace=True)
search_volume.rename(columns={'Keyword ID': 'keyword_ID', 'Search Volume': 'search_volume'}, inplace=True)
keyword_difficulty.rename(columns={
    'Keyword ID': 'keyword_ID',
    'Avg Difficulty': 'avg_difficulty',
    'Difficulty Level': 'difficulty_level'
}, inplace=True)

# Merge data for comprehensive analysis
print("Merging datasets...")
full_data = traffic_data.copy()

# Data Overview
print("\n" + "="*60)
print("ADWORDS DATA ANALYSIS REPORT")
print("="*60)
print(f"\nGenerated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"\nTotal Keywords Analyzed: {traffic_data['keyword_ID'].nunique()}")
print(f"Total Records: {len(traffic_data)}")
print(f"Date Range: {traffic_data['last_seen'].min()} to {traffic_data['last_seen'].max()}")

# Key Metrics Summary
print("\n" + "-"*60)
print("KEY PERFORMANCE METRICS")
print("-"*60)
print(f"Total Traffic: {traffic_data['Traffic'].sum():,.0f}")
print(f"Total Traffic Cost: ${traffic_data['Traffic_Cost'].sum():,.2f}")
print(f"Average CPC: ${traffic_data['CPC'].mean():.2f}")
print(f"Average Position: {traffic_data['positions'].mean():.2f}")
print(f"Average Competition Score: {traffic_data['Competition'].mean():.2f}")

# Top 10 Keywords by Traffic
print("\n" + "-"*60)
print("TOP 10 KEYWORDS BY TRAFFIC")
print("-"*60)
top_traffic = traffic_data.nlargest(10, 'Traffic')[['keyword', 'Traffic', 'CPC', 'positions']]
print(top_traffic.to_string(index=False))

# Top 10 Keywords by Traffic Cost
print("\n" + "-"*60)
print("TOP 10 KEYWORDS BY TRAFFIC COST")
print("-"*60)
top_cost = traffic_data.nlargest(10, 'Traffic_Cost')[['keyword', 'Traffic_Cost', 'Traffic', 'CPC']]
print(top_cost.to_string(index=False))

# Visualization 1: Traffic vs CPC Scatter Plot
print("\nGenerating Visualization 1: Traffic vs CPC Analysis...")
plt.figure(figsize=(12, 6))
plt.scatter(traffic_data['CPC'], traffic_data['Traffic'], alpha=0.6, c=traffic_data['Competition'], cmap='viridis', s=100)
plt.colorbar(label='Competition Score')
plt.xlabel('Cost Per Click (CPC)', fontsize=12)
plt.ylabel('Traffic', fontsize=12)
plt.title('Traffic vs CPC (colored by Competition Score)', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('traffic_vs_cpc.png', dpi=300, bbox_inches='tight')
print("✓ Saved: traffic_vs_cpc.png")
plt.close()

# Visualization 2: Top 15 Keywords by Traffic
print("Generating Visualization 2: Top Keywords by Traffic...")
plt.figure(figsize=(12, 8))
top_15_traffic = traffic_data.nlargest(15, 'Traffic')
plt.barh(range(15), top_15_traffic['Traffic'].values, color='skyblue')
plt.yticks(range(15), top_15_traffic['keyword'].values)
plt.xlabel('Traffic', fontsize=12)
plt.title('Top 15 Keywords by Traffic', fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('top_keywords_traffic.png', dpi=300, bbox_inches='tight')
print("✓ Saved: top_keywords_traffic.png")
plt.close()

# Visualization 3: Traffic Cost Distribution
print("Generating Visualization 3: Traffic Cost Distribution...")
plt.figure(figsize=(12, 6))
top_15_cost = traffic_data.nlargest(15, 'Traffic_Cost')
colors = plt.cm.Reds(np.linspace(0.4, 0.9, 15))
plt.bar(range(15), top_15_cost['Traffic_Cost'].values, color=colors)
plt.xticks(range(15), top_15_cost['keyword'].values, rotation=45, ha='right')
plt.ylabel('Traffic Cost ($)', fontsize=12)
plt.title('Top 15 Keywords by Traffic Cost', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('top_keywords_cost.png', dpi=300, bbox_inches='tight')
print("✓ Saved: top_keywords_cost.png")
plt.close()

# Visualization 4: Position Distribution
print("Generating Visualization 4: Position Distribution Analysis...")
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Current positions
axes[0].hist(traffic_data['positions'], bins=20, color='steelblue', edgecolor='black', alpha=0.7)
axes[0].set_xlabel('Position', fontsize=11)
axes[0].set_ylabel('Frequency', fontsize=11)
axes[0].set_title('Current Position Distribution', fontsize=12, fontweight='bold')
axes[0].grid(axis='y', alpha=0.3)

# Position change
position_change = traffic_data['previous_positions'] - traffic_data['positions']
axes[1].hist(position_change, bins=20, color='coral', edgecolor='black', alpha=0.7)
axes[1].set_xlabel('Position Change (Previous - Current)', fontsize=11)
axes[1].set_ylabel('Frequency', fontsize=11)
axes[1].set_title('Position Change Distribution', fontsize=12, fontweight='bold')
axes[1].axvline(x=0, color='red', linestyle='--', linewidth=2, label='No Change')
axes[1].legend()
axes[1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('position_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: position_analysis.png")
plt.close()

# Visualization 5: Competition vs Keyword Difficulty
print("Generating Visualization 5: Competition vs Keyword Difficulty...")
plt.figure(figsize=(12, 6))
plt.scatter(traffic_data['Competition'], traffic_data['Keyword_difficulty'], 
           alpha=0.6, s=traffic_data['Traffic']/2, c=traffic_data['CPC'], cmap='plasma')
plt.colorbar(label='CPC ($)')
plt.xlabel('Competition Score', fontsize=12)
plt.ylabel('Keyword Difficulty', fontsize=12)
plt.title('Competition vs Keyword Difficulty (bubble size = Traffic)', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('competition_difficulty_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: competition_difficulty_analysis.png")
plt.close()

# Visualization 6: Traffic % Pie Chart (Top 10)
print("Generating Visualization 6: Traffic Distribution...")
plt.figure(figsize=(10, 10))
top_10_traffic = traffic_data.nlargest(10, 'Traffic')
others_traffic = traffic_data.nsmallest(len(traffic_data) - 10, 'Traffic')['Traffic'].sum()
labels = list(top_10_traffic['keyword'].values) + ['Others']
sizes = list(top_10_traffic['Traffic'].values) + [others_traffic]
colors = plt.cm.Set3(range(11))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors)
plt.title('Traffic Distribution (Top 10 + Others)', fontsize=14, fontweight='bold')
plt.axis('equal')
plt.tight_layout()
plt.savefig('traffic_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: traffic_distribution.png")
plt.close()

# Visualization 7: CPC vs Position
print("Generating Visualization 7: CPC vs Position Analysis...")
plt.figure(figsize=(12, 6))
position_bins = pd.cut(traffic_data['positions'], bins=[0, 3, 5, 10, 20, 100])
avg_cpc_by_position = traffic_data.groupby(position_bins)['CPC'].mean()
avg_traffic_by_position = traffic_data.groupby(position_bins)['Traffic'].mean()

fig, ax1 = plt.subplots(figsize=(12, 6))
x_pos = range(len(avg_cpc_by_position))
ax1.bar(x_pos, avg_cpc_by_position.values, alpha=0.7, color='steelblue', label='Avg CPC')
ax1.set_xlabel('Position Range', fontsize=12)
ax1.set_ylabel('Average CPC ($)', fontsize=12, color='steelblue')
ax1.tick_params(axis='y', labelcolor='steelblue')
ax1.set_xticks(x_pos)
ax1.set_xticklabels([str(x) for x in avg_cpc_by_position.index], rotation=45, ha='right')

ax2 = ax1.twinx()
ax2.plot(x_pos, avg_traffic_by_position.values, color='coral', marker='o', linewidth=2, markersize=8, label='Avg Traffic')
ax2.set_ylabel('Average Traffic', fontsize=12, color='coral')
ax2.tick_params(axis='y', labelcolor='coral')

plt.title('Average CPC and Traffic by Position Range', fontsize=14, fontweight='bold')
fig.tight_layout()
plt.savefig('cpc_traffic_by_position.png', dpi=300, bbox_inches='tight')
print("✓ Saved: cpc_traffic_by_position.png")
plt.close()

# ROI Analysis
print("\n" + "-"*60)
print("ROI ANALYSIS")
print("-"*60)
traffic_data['ROI'] = (traffic_data['Traffic'] - traffic_data['Traffic_Cost']) / traffic_data['Traffic_Cost'] * 100
top_roi = traffic_data.nlargest(10, 'ROI')[['keyword', 'Traffic', 'Traffic_Cost', 'ROI']]
print("\nTop 10 Keywords by ROI:")
print(top_roi.to_string(index=False))

# Efficiency Score (Traffic per Dollar Spent)
traffic_data['Efficiency'] = traffic_data['Traffic'] / (traffic_data['Traffic_Cost'] + 1)  # +1 to avoid division by zero
top_efficient = traffic_data.nlargest(10, 'Efficiency')[['keyword', 'Traffic', 'Traffic_Cost', 'Efficiency']]
print("\nTop 10 Most Efficient Keywords (Traffic per $):")
print(top_efficient.to_string(index=False))

# Recommendations
print("\n" + "="*60)
print("STRATEGIC RECOMMENDATIONS")
print("="*60)

low_position_high_traffic = traffic_data[(traffic_data['positions'] > 5) & (traffic_data['Traffic'] > traffic_data['Traffic'].median())]
print(f"\n1. OPTIMIZATION OPPORTUNITY: {len(low_position_high_traffic)} keywords with position >5 but high traffic")
print("   → Consider increasing bids to improve positions")

high_cost_low_traffic = traffic_data[(traffic_data['Traffic_Cost'] > traffic_data['Traffic_Cost'].median()) & 
                                     (traffic_data['Traffic'] < traffic_data['Traffic'].median())]
print(f"\n2. BUDGET REVIEW: {len(high_cost_low_traffic)} keywords with high cost but low traffic")
print("   → Consider pausing or reducing bids")

low_competition_high_volume = traffic_data[(traffic_data['Competition'] < 0.5) & 
                                           (traffic_data['Search_Volume'] > traffic_data['Search_Volume'].median())]
print(f"\n3. EXPANSION OPPORTUNITY: {len(low_competition_high_volume)} keywords with low competition + high search volume")
print("   → Potential for market expansion")

print("\n" + "="*60)
print("ANALYSIS COMPLETE!")
print("="*60)
print("\nGenerated files:")
print("  1. traffic_vs_cpc.png")
print("  2. top_keywords_traffic.png")
print("  3. top_keywords_cost.png")
print("  4. position_analysis.png")
print("  5. competition_difficulty_analysis.png")
print("  6. traffic_distribution.png")
print("  7. cpc_traffic_by_position.png")
print("\nAll visualizations saved successfully!")
