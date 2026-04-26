import React from 'react';
import { Link } from 'react-router-dom';
import './Navbar.css';

function Navbar() {
    return (
        <nav className="navbar">
            <div className="nav-container">
                <Link to="/" className="nav-logo">
                    <span className="logo-icon">💜</span>
                    <span className="logo-text">Companion AI</span>
                </Link>

                <ul className="nav-menu">
                    <li className="nav-item">
                        <Link to="/" className="nav-link">Home</Link>
                    </li>
                    <li className="nav-item">
                        <Link to="/about" className="nav-link">About</Link>
                    </li>
                    <li className="nav-item">
                        <Link to="/features" className="nav-link">Features</Link>
                    </li>
                    <li className="nav-item">
                        <Link to="/chat" className="nav-link nav-link-primary">
                            Try It Now
                        </Link>
                    </li>
                </ul>
            </div>
        </nav>
    );
}

export default Navbar;
