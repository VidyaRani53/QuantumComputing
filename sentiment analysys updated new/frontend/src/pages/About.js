import React from 'react';
import './About.css';

function About() {
    return (
        <div className="about-page">
            <section className="about-hero">
                <div className="about-container">
                    <h1 className="about-title">About Companion AI</h1>
                    <p className="about-lead">
                        A compassionate, AI-powered mental wellness companion designed to provide emotional support when you need it most.
                    </p>
                </div>
            </section>

            <section className="about-content">
                <div className="about-container">
                    <div className="content-block">
                        <h2>Our Mission</h2>
                        <p>
                            We believe everyone deserves access to emotional support, anytime, anywhere. Companion AI was created to bridge the gap
                            between traditional mental health resources and the immediate need for someone to talk to.
                        </p>
                        <p>
                            Our mission is to provide a safe, non-judgmental space where you can express yourself freely and receive thoughtful,
                            empathetic responses that help you navigate life's challenges.
                        </p>
                    </div>

                    <div className="content-block">
                        <h2>The Technology</h2>
                        <p>
                            Companion AI is powered by Google Gemini, one of the most advanced AI language models available. This cutting-edge
                            technology enables our companion to understand context, nuance, and emotional undertones in your messages.
                        </p>
                        <p>
                            We've carefully designed the system with emotional intelligence at its core, ensuring responses are not just accurate,
                            but also warm, supportive, and human-like.
                        </p>
                    </div>

                    <div className="content-block">
                        <h2>Design Philosophy</h2>
                        <p>
                            Every aspect of Companion AI—from the soothing color palette to the gentle animations—is intentionally designed to
                            reduce anxiety and create a sense of calm.
                        </p>
                        <p>
                            The interface "breathes" with you, using soft gradients and organic motion to create an experience that feels alive,
                            caring, and present. This isn't just a chat interface; it's a carefully crafted emotional environment.
                        </p>
                    </div>

                    <div className="content-block">
                        <h2>Privacy & Safety</h2>
                        <p>
                            Your privacy is our top priority. Conversations with Companion AI are designed to be confidential. We implement
                            industry-standard security measures to protect your data.
                        </p>
                        <p>
                            <strong>Important:</strong> While Companion AI can provide emotional support and a listening ear, it is not a replacement
                            for professional mental health care. If you're experiencing a crisis, please contact a mental health professional or crisis hotline.
                        </p>
                    </div>

                    <div className="content-block">
                        <h2>Who It's For</h2>
                        <ul className="about-list">
                            <li>Anyone feeling lonely and needing someone to talk to</li>
                            <li>People managing daily stress and anxiety</li>
                            <li>Those seeking a judgment-free space to express thoughts</li>
                            <li>Individuals looking for emotional validation and support</li>
                            <li>Anyone wanting to explore their feelings in a safe environment</li>
                        </ul>
                    </div>
                </div>
            </section>

            <section className="about-cta">
                <div className="about-container">
                    <h2>Ready to Begin?</h2>
                    <p>Your companion is waiting to listen. No judgment, no appointments, just support.</p>
                    <a href="/chat" className="btn btn-primary btn-lg">
                        Start Your Conversation
                    </a>
                </div>
            </section>
        </div>
    );
}

export default About;
