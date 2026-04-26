import React from 'react';
import { Link } from 'react-router-dom';
import './Home.css';

function Home() {
    return (
        <div className="home-page">
            {/* Hero Section */}
            <section className="hero">
                <div className="hero-content">
                    <div className="hero-badge">
                        <span className="badge-dot"></span>
                        <span>AI-Powered Mental Wellness</span>
                    </div>
                    <h1 className="hero-title">
                        Your Safe Space for
                        <span className="gradient-text"> Emotional Support</span>
                    </h1>
                    <p className="hero-subtitle">
                        A compassionate AI companion powered by Google Gemini, designed to listen, understand, and support you through every moment.
                    </p>
                    <div className="hero-buttons">
                        <Link to="/chat" className="btn btn-primary">
                            Start Conversation
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                                <line x1="5" y1="12" x2="19" y2="12"></line>
                                <polyline points="12 5 19 12 12 19"></polyline>
                            </svg>
                        </Link>
                        <Link to="/about" className="btn btn-secondary">
                            Learn More
                        </Link>
                    </div>
                </div>
                <div className="hero-visual">
                    <div className="floating-card card-1">
                        <div className="card-icon">💜</div>
                        <div className="card-text">Safe & Confidential</div>
                    </div>
                    <div className="floating-card card-2">
                        <div className="card-icon">🌟</div>
                        <div className="card-text">24/7 Available</div>
                    </div>
                    <div className="floating-card card-3">
                        <div className="card-icon">🤝</div>
                        <div className="card-text">Empathetic AI</div>
                    </div>
                </div>
            </section>

            {/* What Is This Section */}
            <section className="what-is">
                <div className="section-container">
                    <h2 className="section-title">What is Companion AI?</h2>
                    <p className="section-description">
                        Companion AI is an emotionally intelligent chatbot designed specifically for mental health support.
                        Using advanced Google Gemini AI technology, it provides a warm, non-judgmental space where you can
                        express your thoughts and feelings freely.
                    </p>

                    <div className="features-grid">
                        <div className="feature-card">
                            <div className="feature-icon">🧠</div>
                            <h3>Emotional Intelligence</h3>
                            <p>Understands context, emotions, and provides thoughtful, personalized responses.</p>
                        </div>

                        <div className="feature-card">
                            <div className="feature-icon">🛡️</div>
                            <h3>Privacy First</h3>
                            <p>Your conversations are private and secure. We prioritize your confidentiality.</p>
                        </div>

                        <div className="feature-card">
                            <div className="feature-icon">⚡</div>
                            <h3>Instant Support</h3>
                            <p>Available 24/7 whenever you need someone to talk to, without appointments or wait times.</p>
                        </div>

                        <div className="feature-card">
                            <div className="feature-icon">💬</div>
                            <h3>Natural Conversation</h3>
                            <p>Powered by Google Gemini for human-like, contextual, and meaningful dialogue.</p>
                        </div>
                    </div>
                </div>
            </section>

            {/* How It Helps Section */}
            <section className="how-it-helps">
                <div className="section-container">
                    <h2 className="section-title">How It Helps</h2>

                    <div className="help-cards">
                        <div className="help-card">
                            <div className="help-number">01</div>
                            <h3>Reduces Anxiety</h3>
                            <p>Calm, reassuring interface and responses designed to lower stress levels and create emotional safety.</p>
                        </div>

                        <div className="help-card">
                            <div className="help-number">02</div>
                            <h3>Encourages Openness</h3>
                            <p>Non-judgmental AI creates a safe environment where you can be completely honest about your feelings.</p>
                        </div>

                        <div className="help-card">
                            <div className="help-number">03</div>
                            <h3>Provides Validation</h3>
                            <p>Acknowledges your emotions and experiences, helping you feel heard and understood.</p>
                        </div>

                        <div className="help-card">
                            <div className="help-number">04</div>
                            <h3>Offers Perspective</h3>
                            <p>Gentle suggestions and insights that can help you navigate difficult situations.</p>
                        </div>
                    </div>
                </div>
            </section>

            {/* CTA Section */}
            <section className="cta-section">
                <div className="cta-content">
                    <h2>Ready to Start Your Journey?</h2>
                    <p>Take the first step towards better emotional wellbeing. Your companion is waiting.</p>
                    <Link to="/chat" className="btn btn-primary btn-lg">
                        Begin Conversation
                    </Link>
                </div>
            </section>
        </div>
    );
}

export default Home;
