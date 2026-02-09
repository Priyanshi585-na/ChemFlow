import React, { useState, useEffect } from 'react';
import 'bootstrap/dist/css/bootstrap.min.css';
import { useNavigate } from 'react-router-dom';

export default function ChemFlowLanding() {
  const [scrollY, setScrollY] = useState(0);
  const [isVisible, setIsVisible] = useState(false);
  const navigator = useNavigate();

  useEffect(() => {
    setIsVisible(true);
    const handleScroll = () => setScrollY(window.scrollY);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <div className="chemflow-landing">
      <style>{`
        * {
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }

        :root {
          --primary-cyan: #00f0ff;
          --primary-blue: #0066ff;
          --accent-orange: #ff6600;
          --dark-bg: #0a0e1a;
          --darker-bg: #050810;
          --card-bg: rgba(15, 25, 45, 0.6);
          --border-glow: rgba(0, 240, 255, 0.3);
          --text-primary: #e8f0ff;
          --text-secondary: #8fa5c7;
        }

        body {
          font-family: 'Rajdhani', sans-serif;
          background: var(--dark-bg);
          color: var(--text-primary);
          overflow-x: hidden;
        }

        .chemflow-landing {
          min-height: 100vh;
          position: relative;
          background: linear-gradient(135deg, var(--darker-bg) 0%, var(--dark-bg) 50%, #0f1628 100%);
        }

        /* Animated background grid */
        .chemflow-landing::before {
          content: '';
          position: fixed;
          top: 0;
          left: 0;
          width: 100%;
          height: 100%;
          background-image: 
            linear-gradient(rgba(0, 240, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 240, 255, 0.03) 1px, transparent 1px);
          background-size: 50px 50px;
          z-index: 0;
          animation: gridMove 20s linear infinite;
        }

        @keyframes gridMove {
          0% { transform: translate(0, 0); }
          100% { transform: translate(50px, 50px); }
        }

        /* Floating particles */
        .chemflow-landing::after {
          content: '';
          position: fixed;
          top: 0;
          left: 0;
          width: 100%;
          height: 100%;
          background-image: 
            radial-gradient(circle at 20% 30%, rgba(0, 240, 255, 0.1) 0%, transparent 3%),
            radial-gradient(circle at 80% 70%, rgba(255, 102, 0, 0.1) 0%, transparent 3%),
            radial-gradient(circle at 40% 80%, rgba(0, 102, 255, 0.1) 0%, transparent 3%),
            radial-gradient(circle at 90% 20%, rgba(0, 240, 255, 0.08) 0%, transparent 2%);
          z-index: 0;
          animation: particleFloat 15s ease-in-out infinite;
        }

        @keyframes particleFloat {
          0%, 100% { opacity: 0.3; transform: translateY(0); }
          50% { opacity: 0.6; transform: translateY(-20px); }
        }

        /* Header */
        .navbar-custom {
          position: relative;
          z-index: 10;
          padding: 1.5rem 0;
          background: rgba(10, 14, 26, 0.8);
          backdrop-filter: blur(10px);
          border-bottom: 1px solid var(--border-glow);
        }

        .logo-text {
          font-family: 'Orbitron', sans-serif;
          font-size: 2rem;
          font-weight: 900;
          background: linear-gradient(135deg, var(--primary-cyan), var(--primary-blue));
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
          letter-spacing: 3px;
          text-transform: uppercase;
          position: relative;
          display: inline-block;
        }

        .logo-text::after {
          content: '';
          position: absolute;
          bottom: -5px;
          left: 0;
          width: 40px;
          height: 3px;
          background: var(--accent-orange);
          animation: logoUnderline 2s ease-in-out infinite;
        }

        @keyframes logoUnderline {
          0%, 100% { width: 40px; }
          50% { width: 80px; }
        }

        .btn-login {
          font-family: 'Rajdhani', sans-serif;
          font-weight: 600;
          font-size: 1.1rem;
          padding: 0.7rem 2rem;
          background: transparent;
          color: var(--primary-cyan);
          border: 2px solid var(--primary-cyan);
          border-radius: 0;
          text-transform: uppercase;
          letter-spacing: 2px;
          position: relative;
          overflow: hidden;
          transition: all 0.4s cubic-bezier(0.645, 0.045, 0.355, 1);
        }

        .btn-login::before {
          content: '';
          position: absolute;
          top: 0;
          left: -100%;
          width: 100%;
          height: 100%;
          background: var(--primary-cyan);
          transition: left 0.4s cubic-bezier(0.645, 0.045, 0.355, 1);
          z-index: -1;
        }

        .btn-login:hover {
          color: var(--darker-bg);
          border-color: var(--primary-cyan);
          box-shadow: 0 0 20px rgba(0, 240, 255, 0.5);
        }

        .btn-login:hover::before {
          left: 0;
        }

        /* Hero Section */
        .hero-section {
          position: relative;
          z-index: 5;
          padding: 8rem 0 6rem;
          opacity: 0;
          transform: translateY(30px);
          animation: fadeInUp 1.2s ease-out forwards;
        }

        @keyframes fadeInUp {
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }

        .hero-title {
          font-family: 'Orbitron', sans-serif;
          font-size: 5.5rem;
          font-weight: 900;
          line-height: 1.1;
          margin-bottom: 1.5rem;
          background: linear-gradient(135deg, #fff 0%, var(--primary-cyan) 50%, var(--primary-blue) 100%);
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
          text-transform: uppercase;
          letter-spacing: 5px;
          animation: titleGlow 3s ease-in-out infinite;
        }

        @keyframes titleGlow {
          0%, 100% { filter: drop-shadow(0 0 10px rgba(0, 240, 255, 0.3)); }
          50% { filter: drop-shadow(0 0 30px rgba(0, 240, 255, 0.6)); }
        }

        .hero-subtitle {
          font-size: 1.8rem;
          font-weight: 300;
          color: var(--text-secondary);
          margin-bottom: 3rem;
          letter-spacing: 2px;
          animation: fadeInUp 1.2s ease-out 0.3s forwards;
          opacity: 0;
        }

        .hero-description {
          font-size: 1.3rem;
          line-height: 1.8;
          color: var(--text-secondary);
          max-width: 700px;
          margin: 0 auto 3rem;
          animation: fadeInUp 1.2s ease-out 0.6s forwards;
          opacity: 0;
        }

        .btn-cta {
          font-family: 'Rajdhani', sans-serif;
          font-weight: 700;
          font-size: 1.3rem;
          padding: 1.2rem 3rem;
          background: linear-gradient(135deg, var(--accent-orange), #ff3300);
          color: white;
          border: none;
          border-radius: 0;
          text-transform: uppercase;
          letter-spacing: 3px;
          position: relative;
          overflow: hidden;
          box-shadow: 0 10px 40px rgba(255, 102, 0, 0.3);
          transition: all 0.4s ease;
          animation: fadeInUp 1.2s ease-out 0.9s forwards;
          opacity: 0;
        }

        .btn-cta::before {
          content: '';
          position: absolute;
          top: 50%;
          left: 50%;
          width: 0;
          height: 0;
          border-radius: 50%;
          background: rgba(255, 255, 255, 0.3);
          transform: translate(-50%, -50%);
          transition: width 0.6s, height 0.6s;
        }

        .btn-cta:hover::before {
          width: 300px;
          height: 300px;
        }

        .btn-cta:hover {
          transform: translateY(-3px);
          box-shadow: 0 15px 50px rgba(255, 102, 0, 0.5);
        }

        /* Features Section */
        .features-section {
          position: relative;
          z-index: 5;
          padding: 6rem 0;
        }

        .section-title {
          font-family: 'Orbitron', sans-serif;
          font-size: 3rem;
          font-weight: 700;
          text-align: center;
          margin-bottom: 4rem;
          color: var(--text-primary);
          text-transform: uppercase;
          letter-spacing: 4px;
          position: relative;
        }

        .section-title::after {
          content: '';
          position: absolute;
          bottom: -15px;
          left: 50%;
          transform: translateX(-50%);
          width: 100px;
          height: 4px;
          background: linear-gradient(90deg, transparent, var(--accent-orange), transparent);
        }

        .feature-card {
          background: var(--card-bg);
          border: 1px solid var(--border-glow);
          border-radius: 0;
          padding: 3rem 2rem;
          height: 100%;
          position: relative;
          overflow: hidden;
          transition: all 0.4s cubic-bezier(0.645, 0.045, 0.355, 1);
          backdrop-filter: blur(10px);
        }

        .feature-card::before {
          content: '';
          position: absolute;
          top: 0;
          left: -100%;
          width: 100%;
          height: 100%;
          background: linear-gradient(90deg, transparent, rgba(0, 240, 255, 0.1), transparent);
          transition: left 0.6s;
        }

        .feature-card:hover::before {
          left: 100%;
        }

        .feature-card:hover {
          transform: translateY(-10px);
          border-color: var(--primary-cyan);
          box-shadow: 0 20px 60px rgba(0, 240, 255, 0.2);
        }

        .feature-icon {
          width: 80px;
          height: 80px;
          margin: 0 auto 2rem;
          background: linear-gradient(135deg, var(--primary-cyan), var(--primary-blue));
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: 2.5rem;
          color: white;
          position: relative;
          animation: iconPulse 3s ease-in-out infinite;
        }

        @keyframes iconPulse {
          0%, 100% { box-shadow: 0 0 0 0 rgba(0, 240, 255, 0.7); }
          50% { box-shadow: 0 0 0 20px rgba(0, 240, 255, 0); }
        }

        .feature-title {
          font-family: 'Orbitron', sans-serif;
          font-size: 1.5rem;
          font-weight: 700;
          color: var(--primary-cyan);
          margin-bottom: 1rem;
          text-transform: uppercase;
          letter-spacing: 2px;
        }

        .feature-description {
          font-size: 1.1rem;
          line-height: 1.7;
          color: var(--text-secondary);
        }

        /* Stats Section */
        .stats-section {
          position: relative;
          z-index: 5;
          padding: 5rem 0;
          background: rgba(15, 25, 45, 0.3);
          backdrop-filter: blur(10px);
          border-top: 1px solid var(--border-glow);
          border-bottom: 1px solid var(--border-glow);
        }

        .stat-card {
          text-align: center;
          padding: 2rem;
        }

        .stat-number {
          font-family: 'Orbitron', sans-serif;
          font-size: 4rem;
          font-weight: 900;
          background: linear-gradient(135deg, var(--primary-cyan), var(--accent-orange));
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
          margin-bottom: 0.5rem;
          display: block;
        }

        .stat-label {
          font-size: 1.2rem;
          color: var(--text-secondary);
          text-transform: uppercase;
          letter-spacing: 2px;
          font-weight: 500;
        }

        /* Footer */
        .footer-section {
          position: relative;
          z-index: 5;
          padding: 3rem 0;
          text-align: center;
          color: var(--text-secondary);
          font-size: 1rem;
          border-top: 1px solid rgba(0, 240, 255, 0.1);
        }

        .footer-text {
          margin-bottom: 1rem;
        }

        .footer-links a {
          color: var(--primary-cyan);
          text-decoration: none;
          margin: 0 1rem;
          transition: color 0.3s;
          font-weight: 500;
          letter-spacing: 1px;
        }

        .footer-links a:hover {
          color: var(--accent-orange);
        }

        /* Responsive */
        @media (max-width: 768px) {
          .hero-title {
            font-size: 3rem;
            letter-spacing: 2px;
          }

          .hero-subtitle {
            font-size: 1.3rem;
          }

          .hero-description {
            font-size: 1.1rem;
          }

          .section-title {
            font-size: 2rem;
          }

          .stat-number {
            font-size: 2.5rem;
          }

          .feature-card {
            margin-bottom: 2rem;
          }
        }

        /* Custom scrollbar */
        ::-webkit-scrollbar {
          width: 10px;
        }

        ::-webkit-scrollbar-track {
          background: var(--darker-bg);
        }

        ::-webkit-scrollbar-thumb {
          background: var(--primary-cyan);
          border-radius: 5px;
        }

        ::-webkit-scrollbar-thumb:hover {
          background: var(--accent-orange);
        }
      `}</style>

      <nav className="navbar-custom">
        <div className="container">
          <div className="d-flex justify-content-between align-items-center">
            <div className="logo-text">ChemFlow</div>
            <button className="btn btn-login" onClick={() => navigator('/login')}>Login</button>
          </div>
        </div>
      </nav>

      <section className="hero-section">
        <div className="container">
          <div className="text-center">
            <h1 className="hero-title">ChemFlow</h1>
            <p className="hero-subtitle">Advanced Chemical Equipment Analysis Platform</p>
            <p className="hero-description">
              Harness the power of intelligent data analysis for your chemical processing equipment.
              Upload, analyze, and optimize your equipment performance with cutting-edge analytics
              and real-time insights.
            </p>
            <button className="btn btn-cta">Get Started</button>
          </div>
        </div>
      </section>

      <section className="features-section">
        <div className="container">
          <h2 className="section-title">Core Capabilities</h2>
          <div className="row">
            <div className="col-md-4 mb-4">
              <div className="feature-card">
                <div className="feature-icon"><i className="fa-solid fa-database"></i></div>
                <h3 className="feature-title">Data Upload</h3>
                <p className="feature-description">
                  Seamlessly upload CSV files containing equipment data including flowrates,
                  pressures, temperatures, and operational parameters for instant processing.
                </p>
              </div>
            </div>
            <div className="col-md-4 mb-4">
              <div className="feature-card">
                <div className="feature-icon"><i className="fa-solid fa-gear"></i></div>
                <h3 className="feature-title">Real-Time Analysis</h3>
                <p className="feature-description">
                  Advanced algorithms parse and analyze your equipment data, identifying
                  trends, anomalies, and optimization opportunities with precision.
                </p>
              </div>
            </div>
            <div className="col-md-4 mb-4">
              <div className="feature-card">
                <div className="feature-icon"><i className="fa-solid fa-chart-simple"></i></div>
                <h3 className="feature-title">Statistical Insights</h3>
                <p className="feature-description">
                  Generate comprehensive summary statistics, visualizations, and actionable
                  insights to drive informed decision-making across your operations.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="stats-section">
        <div className="container">
          <div className="row">
            <div className="col-md-4">
              <div className="stat-card">
                <span className="stat-number">99.9%</span>
                <div className="stat-label">Accuracy</div>
              </div>
            </div>
            <div className="col-md-4">
              <div className="stat-card">
                <span className="stat-number">&lt;2s</span>
                <div className="stat-label">Processing Time</div>
              </div>
            </div>
            <div className="col-md-4">
              <div className="stat-card">
                <span className="stat-number">24/7</span>
                <div className="stat-label">Availability</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="features-section">
        <div className="container">
          <h2 className="section-title">Why ChemFlow?</h2>
          <div className="row justify-content-center">
            <div className="col-md-8">
              <div className="feature-card">
                <p className="feature-description" style={{ fontSize: '1.2rem', textAlign: 'center', marginBottom: 0 }}>
                  ChemFlow revolutionizes chemical equipment management by combining robust data processing
                  with intelligent analytics. Our platform empowers chemical engineers and plant operators
                  to monitor equipment performance, identify inefficiencies, and optimize processes with
                  unprecedented ease. Built on Django's powerful backend architecture and designed for
                  scalability, ChemFlow handles complex datasets while delivering actionable insights
                  through an intuitive interface.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <footer className="footer-section">
        <div className="container">
          <p className="footer-text">© 2026 ChemFlow. Advanced Chemical Equipment Analysis Platform.</p>
          <div className="footer-links">
            <a href="#privacy">Privacy Policy</a>
            <a href="#terms">Terms of Service</a>
            <a href="#contact">Contact</a>
          </div>
        </div>
      </footer>
    </div>
  );
}