"""
Quantum Embedding Model (QEM)

A quantum-inspired model that embeds emotions into a high-dimensional
quantum Hilbert space, allowing for richer representation and quantum
entanglement between emotion dimensions.

Key Concepts:
- Quantum embeddings in Hilbert space
- Entanglement between emotion features
- Quantum tensor products
- Non-classical correlations

Academic demonstration only - NOT integrated with production system.
"""

import numpy as np
from typing import List, Dict, Tuple


class QuantumEmbeddingModel:
    """
    Quantum Embedding Model for emotion detection
    
    Embeds emotions in high-dimensional quantum space with entanglement.
    """
    
    def __init__(self, embedding_dim: int = 8, emotion_labels: List[str] = None):
        """
        Initialize QEM
        
        Args:
            embedding_dim: Dimension of quantum embedding space (must be power of 2)
            emotion_labels: List of emotion names
        """
        if emotion_labels is None:
            emotion_labels = ['happy', 'sad', 'angry', 'fearful', 'surprised', 'neutral']
        
        self.emotion_labels = emotion_labels
        self.num_emotions = len(emotion_labels)
        self.embedding_dim = embedding_dim
        
        # Initialize quantum embeddings for each emotion
        self.emotion_embeddings = self._initialize_embeddings()
    
    def _initialize_embeddings(self) -> Dict[str, np.ndarray]:
        """
        Initialize quantum embeddings for each emotion
        
        Returns:
            Dictionary mapping emotion labels to quantum embeddings
        """
        embeddings = {}
        
        for i, emotion in enumerate(self.emotion_labels):
            # Create orthogonal quantum states for each emotion
            embedding = np.zeros(self.embedding_dim, dtype=complex)
            
            # Use basis states with quantum superposition
            # |emotion⟩ = α|0⟩ + β|1⟩ + γ|2⟩ + ...
            
            # Primary component
            embedding[i % self.embedding_dim] = 0.8
            
            # Secondary components (creates entanglement)
            embedding[(i + 1) % self.embedding_dim] = 0.3
            embedding[(i + 2) % self.embedding_dim] = 0.2
            
            # Add phase information
            phase = 2 * np.pi * i / self.num_emotions
            embedding = embedding * np.exp(1j * phase)
            
            # Normalize
            norm = np.sqrt(np.sum(np.abs(embedding)**2))
            if norm > 0:
                embedding = embedding / norm
            
            embeddings[emotion] = embedding
        
        return embeddings
    
    def encode_features(self, features: np.ndarray) -> np.ndarray:
        """
        Encode input features into quantum embedding space
        
        Args:
            features: Input feature vector
        
        Returns:
            Quantum state in embedding space
        """
        # Extend features to embedding dimension
        if len(features) < self.embedding_dim:
            extended = np.zeros(self.embedding_dim)
            extended[:len(features)] = features
            features = extended
        elif len(features) > self.embedding_dim:
            features = features[:self.embedding_dim]
        
        # Convert to complex quantum state
        quantum_embedding = features.astype(complex)
        
        # Add quantum phase information
        phases = np.angle(np.fft.fft(features))
        quantum_embedding = quantum_embedding * np.exp(1j * phases[:self.embedding_dim])
        
        # Normalize
        norm = np.sqrt(np.sum(np.abs(quantum_embedding)**2))
        if norm > 0:
            quantum_embedding = quantum_embedding / norm
        
        return quantum_embedding
    
    def create_entangled_state(self, state1: np.ndarray, state2: np.ndarray) -> np.ndarray:
        """
        Create entangled quantum state from two states
        
        Args:
            state1: First quantum state
            state2: Second quantum state
        
        Returns:
            Entangled quantum state (tensor product)
        """
        # Tensor product: |ψ⟩ ⊗ |φ⟩
        entangled = np.kron(state1, state2)
        
        # Add entanglement by mixing components
        n = len(entangled)
        mixing_matrix = np.eye(n, dtype=complex)
        for i in range(min(n-1, 5)):
            mixing_matrix[i, i+1] = 0.1 * np.exp(1j * np.pi/4)
            mixing_matrix[i+1, i] = 0.1 * np.exp(-1j * np.pi/4)
        
        entangled = mixing_matrix @ entangled
        
        # Normalize
        norm = np.sqrt(np.sum(np.abs(entangled)**2))
        if norm > 0:
            entangled = entangled / norm
        
        return entangled
    
    def compute_inner_product(self, state1: np.ndarray, state2: np.ndarray) -> complex:
        """
        Compute quantum inner product (overlap between states)
        
        Args:
            state1: First quantum state
            state2: Second quantum state
        
        Returns:
            Complex inner product ⟨ψ|φ⟩
        """
        # Ensure same dimension
        min_dim = min(len(state1), len(state2))
        state1 = state1[:min_dim]
        state2 = state2[:min_dim]
        
        # Inner product: ⟨ψ|φ⟩ = ∑ψ*φ
        inner_product = np.sum(np.conj(state1) * state2)
        
        return inner_product
    
    def compute_similarity(self, state: np.ndarray, emotion: str) -> float:
        """
        Compute similarity between input state and emotion embedding
        
        Args:
            state: Input quantum state
            emotion: Emotion label
        
        Returns:
            Similarity score [0, 1]
        """
        emotion_embedding = self.emotion_embeddings[emotion]
        
        # Quantum fidelity: F = |⟨ψ|φ⟩|^2
        inner_product = self.compute_inner_product(state, emotion_embedding)
        fidelity = np.abs(inner_product)**2
        
        return float(fidelity)
    
    def predict(self, features: np.ndarray) -> Dict:
        """
        Predict emotion using quantum embeddings
        
        Args:
            features: Input feature vector
        
        Returns:
            Dictionary with prediction results
        """
        # Encode features into quantum space
        quantum_state = self.encode_features(features)
        
        # Compute similarity to each emotion embedding
        similarities = {}
        for emotion in self.emotion_labels:
            similarity = self.compute_similarity(quantum_state, emotion)
            similarities[emotion] = similarity
        
        # Normalize to probability distribution
        total = sum(similarities.values())
        if total > 0:
            probabilities = {k: v/total for k, v in similarities.items()}
        else:
            probabilities = {k: 1.0/self.num_emotions for k in self.emotion_labels}
        
        # Get top prediction
        predicted_emotion = max(probabilities, key=probabilities.get)
        confidence = probabilities[predicted_emotion]
        
        return {
            'emotion': predicted_emotion,
            'confidence': confidence,
            'probability_distribution': probabilities,
            'quantum_embedding': quantum_state,
            'similarities': similarities
        }
    
    def get_entanglement_measure(self, state: np.ndarray) -> float:
        """
        Compute entanglement measure (von Neumann entropy)
        
        Args:
            state: Quantum state
        
        Returns:
            Entanglement entropy
        """
        # Create density matrix: ρ = |ψ⟩⟨ψ|
        density_matrix = np.outer(state, np.conj(state))
        
        # Compute eigenvalues
        eigenvalues = np.linalg.eigvalsh(density_matrix)
        eigenvalues = eigenvalues[eigenvalues > 1e-10]  # Filter near-zero
        
        # Von Neumann entropy: S = -Tr(ρ log ρ)
        entropy = -np.sum(eigenvalues * np.log2(eigenvalues + 1e-10))
        
        return float(entropy)


# Example usage (demonstration only)
if __name__ == "__main__":
    print("=== Quantum Embedding Model (QEM) Demo ===\n")
    
    # Initialize model
    qem = QuantumEmbeddingModel(embedding_dim=8)
    print(f"Emotions: {qem.emotion_labels}")
    print(f"Embedding dimension: {qem.embedding_dim}\n")
    
    # Test predictions
    print("Test 1: Happy features")
    happy_features = np.array([0.9, 0.1, 0.0, 0.0, 0.3, 0.2, 0.1, 0.0])
    result = qem.predict(happy_features)
    print(f"Predicted: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Probabilities: {result['probability_distribution']}\n")
    
    print("Test 2: Compute entanglement")
    entanglement = qem.get_entanglement_measure(result['quantum_embedding'])
    print(f"Entanglement entropy: {entanglement:.3f}\n")
    
    print("Test 3: Create entangled state")
    state1 = qem.encode_features(happy_features)
    state2 = qem.emotion_embeddings['sad']
    entangled = qem.create_entangled_state(state1, state2)
    print(f"Entangled state dimension: {len(entangled)}\n")
    
    print("QEM demonstration complete.")
