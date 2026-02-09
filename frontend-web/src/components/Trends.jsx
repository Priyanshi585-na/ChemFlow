import { Chart as ChartJS, LineElement, PointElement, CategoryScale, LinearScale, Tooltip, Legend, Filler } from "chart.js";
import { Line } from "react-chartjs-2";

ChartJS.register(LineElement, PointElement, CategoryScale, LinearScale, Tooltip, Legend, Filler);

const Trends = ({ history, parameter, metric }) => {
  if (!Array.isArray(history) || history.length === 0) {
    return (
      <div className="chart-empty-state">
        <div className="empty-icon">📈</div>
        <p className="empty-message">No trend data available</p>
      </div>
    );
  }

  const sortedHistory = [...history].reverse();

  const labels = sortedHistory.map((item, idx) => `Upload ${idx + 1}`);
  const values = sortedHistory.map((item) => {
    const stats = item.stats?.[parameter];
    return stats?.[metric] || 0;
  });

  const data = {
    labels,
    datasets: [
      {
        label: `${metric.charAt(0).toUpperCase() + metric.slice(1)} of ${parameter}`,
        data: values,
        borderColor: "#00f0ff",
        backgroundColor: "rgba(0, 240, 255, 0.1)",
        borderWidth: 3,
        pointBackgroundColor: "#ff6600",
        pointBorderColor: "#00f0ff",
        pointBorderWidth: 2,
        pointRadius: 6,
        pointHoverRadius: 8,
        pointHoverBackgroundColor: "#ff6600",
        pointHoverBorderColor: "#fff",
        pointHoverBorderWidth: 3,
        tension: 0.4,
        fill: true,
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
      },
    },
    interaction: {
      mode: 'index',
      intersect: false,
    },
    animation: {
      duration: 1500,
      easing: 'easeInOutQuart',
    },
  };

  return (
    <div className="chart-container">
      <Line data={data} options={options} />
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

export default Trends;