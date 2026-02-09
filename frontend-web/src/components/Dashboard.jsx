import { useEffect, useState } from 'react'
import CsvUploader from './Csvuploader'
import TypePerformanceChart from './TypePerformace';
import Trends from './Trends';
import { authFetch } from './api';
import './Dashboard.css';

function Dashboard() {

    const [history, setHistory] = useState([]);
    const parameters = history.length ? Object.keys(history[0].stats) : [];
    const [param, setParam] = useState("");
    const [metric, setMetric] = useState('mean');
    const [param2, setParam2] = useState("");
    const [metric2, setMetric2] = useState('mean');

    const metrices = ['mean', 'median', 'mode', 'max', 'min', 'std', 'q1', 'q3', 'iqr', 'outlier_count', 'p05', 'p95']
    const metrices2 = ['mean', 'median', 'max', 'min', 'std']

    useEffect(() => {
        if (parameters.length) setParam(parameters[0]);
    }, [history]);


    useEffect(() => {
        authFetch("http://127.0.0.1:8000/history/").then(res => res.json()).then(data => {
            setHistory(data)
        })
    }, []);



    const handleDownload = async () => {
        const id = history[0].id;
        const response = await authFetch(`http://127.0.0.1:8000/summary-pdf/${id}`)

        const blob = await response.blob()
        const url = window.URL.createObjectURL(blob)

        const a = document.createElement("a");
        a.href = url
        a.download = `chemflow_summary_${id}.pdf`
        document.body.appendChild(a)
        a.click()
        a.remove()
        window.URL.revokeObjectURL(url)
    };

    const handleLogout = () => {
        localStorage.removeItem("access");
        window.location.href = "/login";
    };



    return (
        <div className="chemflow-dashboard">
            <div className="dashboard-header">
                <div className="container-fluid">
                    <div className="header-content">
                        <div className="header-left">
                            <h1 className="dashboard-title">ChemFlow Dashboard</h1>
                            <p className="dashboard-subtitle">Equipment Analysis & Performance Monitoring</p>
                        </div>
                        <div className="header-right">
                            <div className="status-indicator">
                                <span className="status-dot"></span>
                                <span className="status-text">System Active</span>
                            </div>
                            <button className="btn btn-login" onClick={handleLogout}>Logout</button>
                        </div>
                    </div>
                </div>
            </div>

            <div className="container-fluid py-4">
                <div className="chemflow-card mb-4 upload-card">
                    <div className="card-header-custom">
                        <div className="card-icon"><i className="fa-solid fa-database"></i></div>
                        <h5 className="section-title">Upload Dataset</h5>
                    </div>
                    <div className="card-body-custom">
                        <CsvUploader />
                    </div>
                </div>

                <div className="chemflow-card mb-4 controls-card">
                    <div className="card-header-custom">
                        <div className="card-icon"><i className="fa-solid fa-gear"></i></div>
                        <h5 className="section-title">Analysis Controls</h5>
                    </div>
                    <div className="card-body-custom">
                        <div className="row g-4">
                            <div className="col-md-6">
                                <label className="form-label chemflow-label">
                                    Parameter
                                </label>
                                <div className="select-wrapper">
                                    <select
                                        className="form-select chemflow-select"
                                        value={param}
                                        onChange={e => setParam(e.target.value)}
                                    >
                                        <option value="">Select parameter</option>
                                        {parameters.map(p => (
                                            <option key={p} value={p}>{p}</option>
                                        ))}
                                    </select>
                                </div>
                            </div>

                            <div className="col-md-6">
                                <label className="form-label chemflow-label">
                                    Aggregation Metric
                                </label>
                                <div className="select-wrapper">
                                    <select
                                        className="form-select chemflow-select"
                                        value={metric}
                                        onChange={e => setMetric(e.target.value)}
                                    >
                                        {metrices.map(m => (
                                            <option key={m} value={m}>
                                                {m.charAt(0).toUpperCase() + m.slice(1)}
                                            </option>
                                        ))}
                                    </select>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                {history.length > 1 && param && metric && (
                    <div className="chemflow-card mb-4 chart-card">
                        <div className="card-header-custom">
                            <h5 className="section-title">
                                Parameter Trend Across Uploads
                            </h5>
                            <div className="trend-badge">
                                {history.length} uploads analyzed
                            </div>
                        </div>
                        <div className="card-body-custom">
                            <Trends
                                history={history}
                                parameter={param}
                                metric={metric}
                            />
                        </div>
                    </div>
                )}

                <div className="chemflow-card mb-4 controls-card">
                    <div className="card-header-custom">
                        <div className="card-icon"><i className="fa-solid fa-gear"></i></div>
                        <h5 className="section-title">Analysis Controls</h5>
                    </div>
                    <div className="card-body-custom">
                        <div className="row g-4">
                            <div className="col-md-6">
                                <label className="form-label chemflow-label">
                                    Parameter
                                </label>
                                <div className="select-wrapper">
                                    <select
                                        className="form-select chemflow-select"
                                        value={param2}
                                        onChange={e => setParam2(e.target.value)}
                                    >
                                        <option value="">Select parameter</option>
                                        {parameters.map(p => (
                                            <option key={p} value={p}>{p}</option>
                                        ))}
                                    </select>
                                </div>
                            </div>

                            <div className="col-md-6">
                                <label className="form-label chemflow-label">
                                    Aggregation Metric
                                </label>
                                <div className="select-wrapper">
                                    <select
                                        className="form-select chemflow-select"
                                        value={metric2}
                                        onChange={e => setMetric2(e.target.value)}
                                    >
                                        {metrices2.map(m => (
                                            <option key={m} value={m}>
                                                {m.charAt(0).toUpperCase() + m.slice(1)}
                                            </option>
                                        ))}
                                    </select>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>



                {history.length > 0 && param2 && metric2 && (
                    <div className="chemflow-card mb-4 chart-card">
                        <div className="card-header-custom">
                            <h5 className="section-title">
                                Equipment Type Performance
                            </h5>
                            <div className="performance-badge">
                                {param2} • {metric2}
                            </div>
                        </div>
                        <div className="card-body-custom">
                            <TypePerformanceChart
                                history={history}
                                parameter={param2}
                                metric={metric2}
                            />
                        </div>
                    </div>
                )}

                {history.length > 0 && (
                    <div className="download-section">
                        <button
                            className="chemflow-btn"
                            onClick={handleDownload}
                        >
                            Download PDF Report
                            <span className="btn-shine"></span>
                        </button>
                    </div>
                )}

                {history.length === 0 && (
                    <div className="empty-state">
                        <div className="empty-icon">📂</div>
                        <h3 className="empty-title">No Data Available</h3>
                        <p className="empty-description">
                            Upload a CSV file to begin analyzing your chemical equipment data
                        </p>
                    </div>
                )}
            </div>
        </div>
    );

}

export default Dashboard;