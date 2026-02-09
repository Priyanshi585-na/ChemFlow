from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt

class BarChart(FigureCanvas):
    def __init__(self, labels, values, title=""):
        self.colors = [
            "#00f0ff", "#ff6600", "#0066ff", "#00ff88", 
            "#ff3399", "#ffcc00", "#9d4edd", "#06ffa5", 
            "#ff006e", "#4cc9f0"
        ]
        
        self.figure = Figure(figsize=(8, 5), facecolor='#0a0e1a')
        super().__init__(self.figure)
        
        ax = self.figure.add_subplot(111)
        
        ax.set_facecolor('#0f1628')
        
        bar_colors = self.colors[:len(labels)] if len(labels) <= len(self.colors) else self.colors * (len(labels) // len(self.colors) + 1)
        bars = ax.bar(labels, values, color=bar_colors, edgecolor='#00f0ff', linewidth=1.5, alpha=0.9)
        
        ax.set_title(title, color='#00f0ff', fontsize=14, fontweight='bold', pad=20)
        
        ax.set_ylabel("Metric", color='#8fa5c7', fontsize=11, fontweight='bold')
        ax.set_xlabel("Equipment Type", color='#8fa5c7', fontsize=11, fontweight='bold')
        
        ax.tick_params(axis='x', colors='#8fa5c7', labelsize=9, rotation=45)
        ax.tick_params(axis='y', colors='#8fa5c7', labelsize=9)
        
        for spine in ax.spines.values():
            spine.set_color('#1a2332')
            spine.set_linewidth(1)
        
        ax.grid(True, color='#1a2332', linestyle='--', linewidth=0.5, alpha=0.3, axis='y')
        ax.set_axisbelow(True)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom', color='#e8f0ff', fontsize=9, fontweight='bold')
        
        self.figure.tight_layout()


class LineChart(FigureCanvas):
    def __init__(self, labels, values, title=""):
        self.figure = Figure(figsize=(8, 5), facecolor='#0a0e1a')
        super().__init__(self.figure)
        
        ax = self.figure.add_subplot(111)
        
        ax.set_facecolor('#0f1628')
        
        ax.plot(labels, values, 
               color='#00f0ff', 
               linewidth=3, 
               marker='o', 
               markersize=8,
               markerfacecolor='#ff6600',
               markeredgecolor='#00f0ff',
               markeredgewidth=2,
               alpha=0.9)
        
        ax.fill_between(range(len(labels)), values, alpha=0.2, color='#00f0ff')
        
        ax.set_title(title, color='#00f0ff', fontsize=14, fontweight='bold', pad=20)
        
        ax.set_ylabel("Metric", color='#8fa5c7', fontsize=11, fontweight='bold')
        ax.set_xlabel("Upload", color='#8fa5c7', fontsize=11, fontweight='bold')
         
        ax.tick_params(axis='x', colors='#8fa5c7', labelsize=9, rotation=45)
        ax.tick_params(axis='y', colors='#8fa5c7', labelsize=9)
        
        for spine in ax.spines.values():
            spine.set_color('#1a2332')
            spine.set_linewidth(1)
        
        
        ax.grid(True, color='#1a2332', linestyle='--', linewidth=0.5, alpha=0.3)
        ax.set_axisbelow(True)
        
        
        if len(labels) > 0:
            step = max(1, len(labels) // 10)
            ax.set_xticks(range(0, len(labels), step))
            ax.set_xticklabels([labels[i] if i < len(labels) else '' for i in range(0, len(labels), step)])
        
        self.figure.tight_layout()
