"""
Quantum Density Matrix Network (QDMN)

A quantum-inspired neural network that uses density matrices to represent
mixed quantum states of emotions. Handles uncertainty and decoherence
in emotion detection more naturally than pure states.

Key Concepts:
- Density matrix representation (mixed states)
- Quantum decoherence modeling
- Trace operations
- Partial trace for subsystems

Academic demonstration only - NOT integrated with production system.
"""

import numpy as np
from typing import Dict, List, Tuple


class QuantumDensityMatrixNetwork:
    """
    Quantum Density Matrix Network for emotion detection
    
    Uses density matrices to model mixed emotional states and uncertainty.
    """
    
    def __init__(self, num_qubits: int = 3, emotion_labels: List[str] = None):
        """
        Initialize QDMN
        
        Args:
            num_qubits: Number of qubits (dimension = 2^num_qubits)
            emotion_labels: List of emotion names
        """
        if emotion_labels is None:
            emotion_labels = ['happy', 'sad', 'angry', 'fearful', 'surprised', 'neutral']
        
        self.emotion_labels = emotion_labels
        self.num_emotions = len(emotion_labels)
        self.num_qubits = num_qubits
        self.dim = 2 ** num_qubits
        
        # Initialize density matrix (maximally mixed state)
        self.density_matrix = self._initialize_density_matrix()
    
    def _initialize_density_matrix(self) -> np.ndarray:
        """
        Initialize density matrix to maximally mixed state
        
        Returns:
            Density matrix ρ = I/d (identity matrix scaled)
        """
        # Maximally mixed state: ρ = I/d
        density_matrix = np.eye(self.dim, dtype=complex) / self.dim
        return density_matrix
    
    def create_pure_state_density_matrix(self, state: np.ndarray) -> np.ndarray:
        """
        Create density matrix from pure state: ρ = |ψ⟩⟨ψ|
        
        Args:
            state: Pure quantum state vector
        
        Returns:
            Density matrix
        """
        # Ensure state is column vector
        state = state.reshape(-1, 1)
        
        # ρ = |ψ⟩⟨ψ|
        density_matrix = state @ np.conj(state).T
        
        return density_matrix
    
    def create_mixed_state(self, states: List[np.ndarray], weights: List[float]) -> np.ndarray:
        """
        Create mixed state from multiple pure states
        
        Args:
            states: List of pure quantum states
            weights: Probability weights for each state
        
        Returns:
            Mixed state density matrix
        """
        # Normalize weights
        weights = np.array(weights)
        weights = weights / np.sum(weights)
        
        # ρ = ∑ pᵢ |ψᵢ⟩⟨ψᵢ|
        density_matrix = np.zeros((self.dim, self.dim), dtype=complex)
        
        for state, weight in zip(states, weights):
            # Ensure correct dimension
            if len(state) < self.dim:
                padded = np.zeros(self.dim, dtype=complex)
                padded[:len(state)] = state
                state = padded
            elif len(state) > self.dim:
                state = state[:self.dim]
            
            pure_dm = self.create_pure_state_density_matrix(state)
            density_matrix += weight * pure_dm
        
        return density_matrix
    
    def apply_decoherence(self, density_matrix: np.ndarray, decoherence_rate: float = 0.1) -> np.ndarray:
        """
        Apply quantum decoherence (dephasing)
        
        Args:
            density_matrix: Input density matrix
            decoherence_rate: Rate of decoherence [0, 1]
        
        Returns:
            Decohered density matrix
        """
        # Decoherence: ρ → (1-γ)ρ + γI/d
        # This models information loss to environment
        
        maximally_mixed = np.eye(self.dim, dtype=complex) / self.dim
        
        decohered = (1 - decoherence_rate) * density_matrix + decoherence_rate * maximally_mixed
        
        return decohered
    
    def compute_purity(self, density_matrix: np.ndarray) -> float:
        """
        Compute purity of quantum state: Tr(ρ²)
        
        Args:
            density_matrix: Density matrix
        
        Returns:
            Purity value [1/d, 1] (1 = pure, 1/d = maximally mixed)
        """
        purity = np.trace(density_matrix @ density_matrix)
        return float(np.real(purity))
    
    def compute_von_neumann_entropy(self, density_matrix: np.ndarray) -> float:
        """
        Compute von Neumann entropy: S = -Tr(ρ log ρ)
        
        Args:
            density_matrix: Density matrix
        
        Returns:
            Entropy value (0 = pure, log(d) = maximally mixed)
        """
        # Compute eigenvalues
        eigenvalues = np.linalg.eigvalsh(density_matrix)
        eigenvalues = eigenvalues[eigenvalues > 1e-10]  # Filter numerical zeros
        
        # S = -∑ λᵢ log(λᵢ)
        entropy = -np.sum(eigenvalues * np.log2(eigenvalues + 1e-10))
        
        return float(entropy)
    
    def partial_trace(self, density_matrix: np.ndarray, subsystem: int) -> np.ndarray:
        """
        Compute partial trace over subsystem (trace out qubits)
        
        Args:
            density_matrix: Full density matrix
            subsystem: Which qubit to trace out (0-indexed)
        
        Returns:
            Reduced density matrix
        """
        # Simplified partial trace for demonstration
        # In practice, would need tensor reshaping
        
        dim_reduced = self.dim // 2
        reduced = np.zeros((dim_reduced, dim_reduced), dtype=complex)
        
        # Sum over traced-out subsystem
        for i in range(dim_reduced):
            for j in range(dim_reduced):
                reduced[i, j] = density_matrix[i, j] + density_matrix[i + dim_reduced, j + dim_reduced]
        
        return reduced
    
    def encode_features(self, features: np.ndarray) -> np.ndarray:
        """
        Encode features into density matrix
        
        Args:
            features: Input feature vector
        
        Returns:
            Density matrix encoding the features
        """
        # Create multiple pure states from features
        states = []
        weights = []
        
        # Split features into groups for different states
        feature_groups = np.array_split(features, min(3, len(features)))
        
        for i, group in enumerate(feature_groups):
            # Create state from feature group
            state = np.zeros(self.dim, dtype=complex)
            for j, val in enumerate(group):
                if j < self.dim:
                    state[j] = val
            
            # Normalize
            norm = np.linalg.norm(state)
            if norm > 0:
                state = state / norm
            
            states.append(state)
            weights.append(1.0 / len(feature_groups))
        
        # Create mixed state
        density_matrix = self.create_mixed_state(states, weights)
        
        return density_matrix
    
    def predict(self, features: np.ndarray, apply_decoherence: bool = True) -> Dict:
        """
        Predict emotion using density matrix network
        
        Args:
            features: Input feature vector
            apply_decoherence: Whether to apply decoherence
        
        Returns:
            Dictionary with prediction results
        """
        # Encode features into density matrix
        density_matrix = self.encode_features(features)
        
        # Apply decoherence if requested
        if apply_decoherence:
            density_matrix = self.apply_decoherence(density_matrix, decoherence_rate=0.1)
        
        # Compute measurement probabilities from diagonal elements
        probabilities = np.real(np.diag(density_matrix))
        
        # Map to emotion probabilities (group by emotion bins)
        emotion_probs = {}
        bins_per_emotion = self.dim // self.num_emotions
        
        for i, emotion in enumerate(self.emotion_labels):
            start_idx = i * bins_per_emotion
            end_idx = start_idx + bins_per_emotion
            emotion_probs[emotion] = np.sum(probabilities[start_idx:end_idx])
        
        # Normalize
        total = sum(emotion_probs.values())
        if total > 0:
            emotion_probs = {k: v/total for k, v in emotion_probs.items()}
        else:
            emotion_probs = {k: 1.0/self.num_emotions for k in self.emotion_labels}
        
        # Get top prediction
        predicted_emotion = max(emotion_probs, key=emotion_probs.get)
        confidence = emotion_probs[predicted_emotion]
        
        # Compute quantum measures
        purity = self.compute_purity(density_matrix)
        entropy = self.compute_von_neumann_entropy(density_matrix)
        
        return {
            'emotion': predicted_emotion,
            'confidence': confidence,
            'probability_distribution': emotion_probs,
            'density_matrix': density_matrix,
            'purity': purity,
            'entropy': entropy
        }


# Example usage (demonstration only)
if __name__ == "__main__":
    print("=== Quantum Density Matrix Network (QDMN) Demo ===\n")
    
    # Initialize model
    qdmn = QuantumDensityMatrixNetwork(num_qubits=3)
    print(f"Emotions: {qdmn.emotion_labels}")
    print(f"Qubits: {qdmn.num_qubits}, Dimension: {qdmn.dim}\n")
    
    # Test prediction
    print("Test 1: Pure emotional state")
    features = np.array([0.9, 0.1, 0.0, 0.0, 0.2, 0.1, 0.0, 0.0])
    result = qdmn.predict(features, apply_decoherence=False)
    print(f"Predicted: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Purity: {result['purity']:.3f}")
    print(f"Entropy: {result['entropy']:.3f}\n")
    
    print("Test 2: With decoherence (mixed state)")
    result = qdmn.predict(features, apply_decoherence=True)
    print(f"Predicted: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Purity: {result['purity']:.3f} (lower = more mixed)")
    print(f"Entropy: {result['entropy']:.3f} (higher = more uncertain)\n")
    
    print("Test 3: Mixed emotional state")
    features_mixed = np.array([0.5, 0.5, 0.3, 0.3, 0.2, 0.1, 0.1, 0.0])
    result = qdmn.predict(features_mixed)
    print(f"Predicted: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Probabilities: {result['probability_distribution']}\n")
    
    print("QDMN demonstration complete.")
