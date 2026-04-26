import React from 'react';
import { Link } from 'react-router-dom';
import './Features.css';

function Features() {
    return (
        <div className="features-page">
            <section className="features-hero">
                <div className="features-container">
                    <h1 className="features-title">Everything You Need for Emotional Wellness</h1>
                    <p className="features-lead">
                        Discover how Companion AI combines cutting-edge technology with human-centered design to create a truly supportive experience.
                    </p>
                </div>
            </section>

            <section className="features-main">
                <div className="features-container">

                    <div className="feature-detail">
                        <div className="feature-icon-large">🧠</div>
                        <h2>Advanced Emotional Intelligence</h2>
                        <p>
                            Powered by Google Gemini, our AI understands not just what you say, but how you feel. It picks up on emotional context,
                            tone, and subtle nuances to provide responses that truly resonate.
                        </p>
                        <ul className="feature-list">
                            <li>Context-aware conversations that remember your chat history</li>
                            <li>Personalized responses based on your emotional state</li>
                            <li>Natural language understanding for authentic dialogue</li>
                        </ul>
                    </div>

                    <div className="feature-detail">
                        <div className="feature-icon-large">🎨</div>
                        <h2>Calming Design System</h2>
                        <p>
                            Every color, animation, and interaction is intentionally designed to reduce anxiety and create psychological safety.
                            The interface "breathes" with you, using organic motion and warm gradients.
                        </p>
                        <ul className="feature-list">
                            <li>Soft, warm color palette that soothes the mind</li>
                            <li>Gentle animations that feel human, not mechanical</li>
                            <li>Glassmorphic design for a premium, modern feel</li>
                        </ul>
                    </div>

                    <div className="feature-detail">
                        <div className="feature-icon-large">🛡️</div>
                        <h2>Privacy & Security</h2>
                        <p>
                            Your conversations are private and confidential. We use industry-standard security practices to ensure your data
                            remains protected at all times.
                        </p>
                        <ul className="feature-list">
                            <li>Encrypted connections for secure communication</li>
                            <li>No conversation data shared with third parties</li>
                            <li>Transparent data handling practices</li>
                        </ul>
                    </div>

                    <div className="feature-detail">
                        <div className="feature-icon-large">⏰</div>
                        <h2>Always Available</h2>
                        <p>
                            Emotional needs don't follow a 9-to-5 schedule. Companion AI is available 24/7, ready to listen whenever you need support,
                            without appointments or waiting rooms.
                        </p>
                        <ul className="feature-list">
                            <li>Instant responses, no waiting times</li>
                            <li>Available across all time zones</li>
                            <li>No sessions to schedule or book</li>
                        </ul>
                    </div>

                    <div className="feature-detail">
                        <div className="feature-icon-large">💜</div>
                        <h2>Non-Judgmental Support</h2>
                        <p>
                            Express yourself freely without fear of judgment. Companion AI creates a safe space where all feelings are valid and
                            every experience is met with empathy and understanding.
                        </p>
                        <ul className="feature-list">
                            <li>Completely judgment-free environment</li>
                            <li>Validates your emotions and experiences</li>
                            <li>Encourages authentic self-expression</li>
                        </ul>
                    </div>

                    <div className="feature-detail">
                        <div className="feature-icon-large">🎯</div>
                        <h2>Focused on You</h2>
                        <p>
                            Unlike generic chatbots, Companion AI is purpose-built for emotional support. Every aspect is optimized to help you
                            feel heard, validated, and supported.
                        </p>
                        <ul className="feature-list">
                            <li>Specialized training for emotional conversations</li>
                            <li>Warm, empathetic communication style</li>
                            <li>Focus on listening before offering suggestions</li>
                        </ul>
                    </div>

                </div>
            </section>

            <section className="features-cta">
                <div className="features-container">
                    <h2>Experience the Difference</h2>
                    <p>See how Companion AI can support your emotional wellness journey.</p>
                    <Link to="/chat" className="btn btn-primary btn-lg">
                        Try It Now
                    </Link>
                </div>
            </section>
        </div>
    );
}

export default Features;
