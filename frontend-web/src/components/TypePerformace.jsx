import { Chart as ChartJS, BarElement, CategoryScale, LinearScale, Tooltip, Legend, Filler } from "chart.js";
import { Bar } from "react-chartjs-2";

ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend, Filler);

const TypePerformanceChart = ({ history, parameter, metric }) => {
  const CHEMFLOW_COLORS = [
    "#00f0ff", 
    "#ff6600",
    "#0066ff",
    "#00ff88", 
    "#ff3399", 
    "#ffcc00", 
    "#9d4edd", 
    "#06ffa5",
    "#ff006e", 
    "#4cc9f0", 
  ];

  if (history.length === 0) {
    return (
      <div className="chart-empty-state">
        <div className="empty-icon">📊</div>
        <p className="empty-message">No data available</p>
      </div>
    );
  }

  const latest = history[0];
  const typeStats = latest.type_stats;

  if (!typeStats || Object.keys(typeStats).length === 0) {
    return (
      <div className="chart-empty-state">
        <div className="empty-icon">🔍</div>
        <p className="empty-message">No type-based stats found</p>
      </div>
    );
  }

  const labels = Object.keys(typeStats);
  const values = labels.map((type) => typeStats[type]?.[parameter]?.[metric]);

  const colors = CHEMFLOW_COLORS.slice(0, labels.length);

  const data = {
    labels,
    datasets: [
      {
        label: `${metric.charAt(0).toUpperCase() + metric.slice(1)} ${parameter} by Type`,
        data: values,
        backgroundColor: colors.map(color => color + "CC"), // Add transparency
        borderColor: colors,
        borderWidth: 2,
        hoverBackgroundColor: colors,
        hoverBorderColor: "#00f0ff",
        hoverBorderWidth: 3,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: true,
        position: "top",
        labels: {
          color: "#e8f0ff",
          font: {
            family: "'Rajdhani', sans-serif",
            size: 14,
            weight: "600",
          },
          padding: 15,
          usePointStyle: true,
          pointStyle: "circle",
        },
      },
      tooltip: {
        backgroundColor: "rgba(10, 14, 26, 0.95)",
        titleColor: "#00f0ff",
        bodyColor: "#e8f0ff",
        borderColor: "#00f0ff",
        borderWidth: 1,
        padding: 12,
        displayColors: true,
        titleFont: {
          family: "'Orbitron', sans-serif",
          size: 13,
          weight: "700",
        },
        bodyFont: {
          family: "'Rajdhani', sans-serif",
          size: 14,
          weight: "500",
        },
        callbacks: {
          label: function(context) {
            let label = context.dataset.label || '';
            if (label) {
              label += ': ';
            }
            if (context.parsed.y !== null) {
              label += context.parsed.y.toFixed(2);
            }
            return label;
          },
          title: function(tooltipItems) {
            return tooltipItems[0].label;
          }
        }
      },
    },
    scales: {
      x: {
        grid: {
          color: "rgba(0, 240, 255, 0.08)",
          borderColor: "rgba(0, 240, 255, 0.2)",
          borderWidth: 1,
        },
        ticks: {
          color: "#8fa5c7",
          font: {
            family: "'Rajdhani', sans-serif",
            size: 13,
            weight: "600",
          },
          padding: 8,
        },
      },
      y: {
        grid: {
          color: "rgba(0, 240, 255, 0.08)",
          borderColor: "rgba(0, 240, 255, 0.2)",
          borderWidth: 1,
        },
        ticks: {
          color: "#8fa5c7",
          font: {
            family: "'Rajdhani', sans-serif",
            size: 13,
            weight: "600",
          },
          padding: 8,
          callback: function(value) {
            return value.toFixed(1);
          }
        },
        beginAtZero: true,
      },
    },
    animation: {
      duration: 1500,
      easing: 'easeInOutQuart',
    },
  };

  return (
    <div className="chart-container">
      <Bar data={data} options={options} />
      <style>{`
        .chart-container {
          position: relative;
          height: 400px;
          padding: 1rem;
        }

        .chart-empty-state {
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          min-height: 300px;
          padding: 2rem;
        }

        .chart-empty-state .empty-icon {
          font-size: 4rem;
          opacity: 0.3;
          margin-bottom: 1rem;
          animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
          0%, 100% { transform: translateY(0); }
          50% { transform: translateY(-10px); }
        }

        .chart-empty-state .empty-message {
          font-family: 'Rajdhani', sans-serif;
          font-size: 1.2rem;
          color: #8fa5c7;
          margin: 0;
          font-weight: 500;
          letter-spacing: 1px;
        }

        @media (max-width: 768px) {
          .chart-container {
            height: 350px;
            padding: 0.5rem;
          }
        }
      `}</style>
    </div>
  );
};

export default TypePerformanceChart;