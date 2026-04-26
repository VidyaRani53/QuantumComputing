"""
Quantum Probability Model (QPM)

A quantum-inspired model that represents emotions as probability amplitudes
in a quantum state superposition. Emotions can exist in multiple states
simultaneously until "measured" (classified).

Key Concepts:
- Quantum superposition of emotion states
- Probability amplitudes (complex numbers)
- Wave function collapse to discrete emotion
- Quantum interference effects

Academic demonstration only - NOT integrated with production system.
"""

import numpy as np
from typing import Dict, List, Tuple


class QuantumProbabilityModel:
    """
    Quantum Probability Model for emotion detection
    
    Represents emotions as quantum states with probability amplitudes.
    Uses quantum superposition and measurement to classify emotions.
    """
    
    def __init__(self, emotion_labels: List[str] = None):
        """
        Initialize QPM with emotion labels
        
        Args:
            emotion_labels: List of emotion names (e.g., ['happy', 'sad', 'angry'])
        """
        if emotion_labels is None:
            emotion_labels = ['happy', 'sad', 'angry', 'fearful', 'surprised', 'neutral']
        
        self.emotion_labels = emotion_labels
        self.num_emotions = len(emotion_labels)
        
        # Initialize quantum state (uniform superposition)
        self.quantum_state = self._initialize_state()
    
    def _initialize_state(self) -> np.ndarray:
        """
        Initialize quantum state in uniform superposition
        
        Returns:
            Complex-valued quantum state vector
        """
        # Equal superposition: |ψ⟩ = 1/√n (|e1⟩ + |e2⟩ + ... + |en⟩)
        amplitude = 1.0 / np.sqrt(self.num_emotions)
        state = np.ones(self.num_emotions, dtype=complex) * amplitude
        return state
    
    def encode_input(self, features: np.ndarray) -> np.ndarray:
        """
        Encode input features into quantum amplitudes
        
        Args:
            features: Input feature vector (e.g., from text/audio/video)
        
        Returns:
            Quantum state with encoded features
        """
        # Normalize features to create probability amplitudes
        feature_norm = np.linalg.norm(features)
        if feature_norm > 0:
            normalized = features / feature_norm
        else:
            normalized = features
        
        # Pad or truncate to match emotion dimensions
        if len(normalized) < self.num_emotions:
            padded = np.zeros(self.num_emotions)
            padded[:len(normalized)] = normalized
            normalized = padded
        elif len(normalized) > self.num_emotions:
            normalized = normalized[:self.num_emotions]
        
        # Convert to complex amplitudes (real part from features)
        quantum_state = normalized.astype(complex)
        
        # Normalize to ensure valid quantum state (sum of |amplitudes|^2 = 1)
        norm = np.sqrt(np.sum(np.abs(quantum_state)**2))
        if norm > 0:
            quantum_state = quantum_state / norm
        
        return quantum_state
    
    def apply_quantum_interference(self, state: np.ndarray, phase_shifts: np.ndarray = None) -> np.ndarray:
        """
        Apply quantum interference by introducing phase shifts
        
        Args:
            state: Current quantum state
            phase_shifts: Phase shifts for each emotion (optional)
        
        Returns:
            State after interference
        """
        if phase_shifts is None:
            # Default: random phase shifts between 0 and 2π
            phase_shifts = np.random.uniform(0, 2 * np.pi, self.num_emotions)
        
        # Apply phase rotation: |ψ⟩ → e^(iθ)|ψ⟩
        phase_factors = np.exp(1j * phase_shifts)
        interfered_state = state * phase_factors
        
        # Renormalize
        norm = np.sqrt(np.sum(np.abs(interfered_state)**2))
        if norm > 0:
            interfered_state = interfered_state / norm
        
        return interfered_state
    
    def measure(self, state: np.ndarray) -> Tuple[int, str, float]:
        """
        Perform quantum measurement (wave function collapse)
        
        Args:
            state: Quantum state to measure
        
        Returns:
            Tuple of (emotion_index, emotion_label, probability)
        """
        # Born rule: P(emotion) = |amplitude|^2
        probabilities = np.abs(state)**2
        
        # Ensure probabilities sum to 1
        probabilities = probabilities / np.sum(probabilities)
        
        # Measure (sample from probability distribution)
        emotion_idx = np.random.choice(self.num_emotions, p=probabilities)
        emotion_label = self.emotion_labels[emotion_idx]
        confidence = probabilities[emotion_idx]
        
        return emotion_idx, emotion_label, confidence
    
    def get_probability_distribution(self, state: np.ndarray) -> Dict[str, float]:
        """
        Get probability distribution over all emotions
        
        Args:
            state: Quantum state
        
        Returns:
            Dictionary mapping emotion labels to probabilities
        """
        probabilities = np.abs(state)**2
        probabilities = probabilities / np.sum(probabilities)
        
        return {
            label: float(prob) 
            for label, prob in zip(self.emotion_labels, probabilities)
        }
    
    def predict(self, features: np.ndarray, apply_interference: bool = False) -> Dict:
        """
        Predict emotion from input features using quantum model
        
        Args:
            features: Input feature vector
            apply_interference: Whether to apply quantum interference
        
        Returns:
            Dictionary with prediction results
        """
        # Encode features into quantum state
        quantum_state = self.encode_input(features)
        
        # Optionally apply quantum interference
        if apply_interference:
            quantum_state = self.apply_quantum_interference(quantum_state)
        
        # Measure the quantum state
        emotion_idx, emotion_label, confidence = self.measure(quantum_state)
        
        # Get full probability distribution
        prob_dist = self.get_probability_distribution(quantum_state)
        
        return {
            'emotion': emotion_label,
            'confidence': confidence,
            'probability_distribution': prob_dist,
            'quantum_state': quantum_state
        }


# Example usage (demonstration only)
if __name__ == "__main__":
    print("=== Quantum Probability Model (QPM) Demo ===\n")
    
    # Initialize model
    qpm = QuantumProbabilityModel()
    print(f"Emotions: {qpm.emotion_labels}\n")
    
    # Simulate input features (e.g., from text embedding)
    print("Test 1: Happy features")
    happy_features = np.array([0.8, 0.1, 0.0, 0.0, 0.3, 0.2])
    result = qpm.predict(happy_features)
    print(f"Predicted emotion: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Probability distribution: {result['probability_distribution']}\n")
    
    print("Test 2: Sad features")
    sad_features = np.array([0.1, 0.9, 0.2, 0.1, 0.0, 0.1])
    result = qpm.predict(sad_features)
    print(f"Predicted emotion: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Probability distribution: {result['probability_distribution']}\n")
    
    print("Test 3: With quantum interference")
    result = qpm.predict(happy_features, apply_interference=True)
    print(f"Predicted emotion: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Probability distribution: {result['probability_distribution']}\n")
    
    print("QPM demonstration complete.")
