import matplotlib.pyplot as plt
import numpy as np
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
accuracy = [72, 78, 84, 89, 93]
loss = [0.65, 0.48, 0.35, 0.22, 0.14]
categories = ['Model A', 'Model B', 'Model C', 'Model D']
scores = [0.81, 0.87, 0.79, 0.92]
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle('AI Training Week 1 - Model Metrics', fontsize=14, fontweight='bold')
axes[0, 0].plot(months, accuracy, marker='o', color='blue', linewidth=2)
axes[0, 0].set_title('Training Accuracy Over Time')
axes[0, 0].set_ylabel('Accuracy (%)')
axes[0, 0].grid(True, linestyle='--', alpha=0.6)
axes[0, 1].bar(categories, scores, color=['#4CAF50', '#2196F3', '#FF9800', '#9C27B0'])
axes[0, 1].set_title('Model Comparison')
axes[0, 1].set_ylabel('F1 Score')
np.random.seed(42)
x = np.random.rand(30) * 10
y = 2.5 * x + np.random.randn(30) * 3
axes[1, 0].scatter(x, y, color='red', alpha=0.7)
axes[1, 0].set_title('Feature Correlation')
axes[1, 0].set_xlabel('Feature X')
axes[1, 0].set_ylabel('Target Y')
axes[1, 1].plot(months, loss, marker='s', color='darkred')
axes[1, 1].fill_between(months, loss, color='red', alpha=0.1)
axes[1, 1].set_title('Validation Loss')
axes[1, 1].set_ylabel('Loss')
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('training_charts.png', dpi=300)
plt.show()
