"""
Quantum Attention Network (QAN)

A quantum-inspired attention mechanism that uses quantum superposition
and measurement to selectively attend to different emotion features.
Inspired by quantum query algorithms.

Key Concepts:
- Quantum attention mechanism
- Amplitude amplification
- Quantum query and oracle
- Selective measurement

Academic demonstration only - NOT integrated with production system.
"""

import numpy as np
from typing import Dict, List, Tuple


class QuantumAttentionNetwork:
    """
    Quantum Attention Network for emotion detection
    
    Uses quantum-inspired attention to focus on relevant emotion features.
    """
    
    def __init__(self, num_features: int = 8, emotion_labels: List[str] = None):
        """
        Initialize QAN
        
        Args:
            num_features: Number of input features to attend to
            emotion_labels: List of emotion names
        """
        if emotion_labels is None:
            emotion_labels = ['happy', 'sad', 'angry', 'fearful', 'surprised', 'neutral']
        
        self.emotion_labels = emotion_labels
        self.num_emotions = len(emotion_labels)
        self.num_features = num_features
        
        # Initialize attention weights (quantum amplitudes)
        self.attention_weights = self._initialize_attention()
    
    def _initialize_attention(self) -> np.ndarray:
        """
        Initialize attention weights to uniform superposition
        
        Returns:
            Attention weight vector (quantum amplitudes)
        """
        # Uniform superposition: equal attention to all features
        weights = np.ones(self.num_features, dtype=complex) / np.sqrt(self.num_features)
        return weights
    
    def compute_query_key_value(self, features: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Compute query, key, and value vectors (quantum-inspired)
        
        Args:
            features: Input feature vector
        
        Returns:
            Tuple of (query, key, value) vectors
        """
        # Ensure correct dimension
        if len(features) < self.num_features:
            padded = np.zeros(self.num_features)
            padded[:len(features)] = features
            features = padded
        elif len(features) > self.num_features:
            features = features[:self.num_features]
        
        # Query: what we're looking for (emotion signature)
        query = features.astype(complex)
        
        # Key: what each feature represents
        key = features.astype(complex) * np.exp(1j * np.pi / 4)
        
        # Value: the actual feature values with quantum phase
        value = features.astype(complex) * np.exp(1j * np.pi / 2)
        
        # Normalize
        for vec in [query, key, value]:
            norm = np.linalg.norm(vec)
            if norm > 0:
                vec[:] = vec / norm
        
        return query, key, value
    
    def quantum_attention_scores(self, query: np.ndarray, key: np.ndarray) -> np.ndarray:
        """
        Compute quantum attention scores using inner products
        
        Args:
            query: Query vector
            key: Key vector
        
        Returns:
            Attention scores (probabilities)
        """
        # Quantum attention: a = |⟨q|k⟩|²
        attention_amplitudes = query * np.conj(key)
        
        # Born rule: probability = |amplitude|²
        attention_scores = np.abs(attention_amplitudes)**2
        
        # Normalize to probability distribution
        total = np.sum(attention_scores)
        if total > 0:
            attention_scores = attention_scores / total
        
        return attention_scores
    
    def apply_amplitude_amplification(self, amplitudes: np.ndarray, target_indices: List[int], iterations: int = 2) -> np.ndarray:
        """
        Apply Grover-like amplitude amplification to boost target features
        
        Args:
            amplitudes: Current amplitude vector
            target_indices: Indices of features to amplify
            iterations: Number of amplification iterations
        
        Returns:
            Amplified amplitude vector
        """
        amplified = amplitudes.copy()
        
        for _ in range(iterations):
            # Oracle: mark target states with phase flip
            oracle = np.ones(len(amplitudes), dtype=complex)
            for idx in target_indices:
                if idx < len(oracle):
                    oracle[idx] = -1
            
            amplified = amplified * oracle
            
            # Diffusion operator: inversion about average
            average = np.mean(amplified)
            amplified = 2 * average - amplified
        
        # Renormalize
        norm = np.linalg.norm(amplified)
        if norm > 0:
            amplified = amplified / norm
        
        return amplified
    
    def apply_attention(self, value: np.ndarray, attention_scores: np.ndarray) -> np.ndarray:
        """
        Apply attention scores to value vector
        
        Args:
            value: Value vector
            attention_scores: Attention probability distribution
        
        Returns:
            Attended output
        """
        # Weighted sum: output = ∑ attention[i] * value[i]
        attended = value * attention_scores
        
        return attended
    
    def multi_head_attention(self, features: np.ndarray, num_heads: int = 2) -> np.ndarray:
        """
        Apply multi-head quantum attention
        
        Args:
            features: Input features
            num_heads: Number of attention heads
        
        Returns:
            Multi-head attended output
        """
        outputs = []
        
        for head in range(num_heads):
            # Different query/key/value for each head
            query, key, value = self.compute_query_key_value(features)
            
            # Add head-specific phase rotation
            phase = 2 * np.pi * head / num_heads
            query = query * np.exp(1j * phase)
            
            # Compute attention
            attention_scores = self.quantum_attention_scores(query, key)
            
            # Apply attention
            output = self.apply_attention(value, attention_scores)
            outputs.append(output)
        
        # Concatenate heads
        multi_head_output = np.concatenate(outputs)
        
        # Normalize
        norm = np.linalg.norm(multi_head_output)
        if norm > 0:
            multi_head_output = multi_head_output / norm
        
        return multi_head_output
    
    def predict(self, features: np.ndarray, use_multi_head: bool = True) -> Dict:
        """
        Predict emotion using quantum attention
        
        Args:
            features: Input feature vector
            use_multi_head: Whether to use multi-head attention
        
        Returns:
            Dictionary with prediction results
        """
        # Compute query, key, value
        query, key, value = self.compute_query_key_value(features)
        
        # Compute attention scores
        attention_scores = self.quantum_attention_scores(query, key)
        
        # Apply attention
        if use_multi_head:
            attended_features = self.multi_head_attention(features, num_heads=2)
        else:
            attended_features = self.apply_attention(value, attention_scores)
        
        # Map attended features to emotion probabilities
        emotion_probs = {}
        
        # Simple mapping: sum of attended features per emotion bin
        features_per_emotion = len(attended_features) // self.num_emotions
        
        for i, emotion in enumerate(self.emotion_labels):
            start = i * features_per_emotion
            end = start + features_per_emotion
            if end <= len(attended_features):
                emotion_probs[emotion] = float(np.sum(np.abs(attended_features[start:end])**2))
            else:
                emotion_probs[emotion] = 0.0
        
        # Normalize
        total = sum(emotion_probs.values())
        if total > 0:
            emotion_probs = {k: v/total for k, v in emotion_probs.items()}
        else:
            emotion_probs = {k: 1.0/self.num_emotions for k in self.emotion_labels}
        
        # Get prediction
        predicted_emotion = max(emotion_probs, key=emotion_probs.get)
        confidence = emotion_probs[predicted_emotion]
        
        return {
            'emotion': predicted_emotion,
            'confidence': confidence,
            'probability_distribution': emotion_probs,
            'attention_scores': attention_scores.tolist(),
            'attended_features': attended_features
        }


# Example usage (demonstration only)
if __name__ == "__main__":
    print("=== Quantum Attention Network (QAN) Demo ===\n")
    
    # Initialize model
    qan = QuantumAttentionNetwork(num_features=8)
    print(f"Emotions: {qan.emotion_labels}")
    print(f"Features: {qan.num_features}\n")
    
    # Test single-head attention
    print("Test 1: Single-head attention")
    features = np.array([0.8, 0.6, 0.3, 0.2, 0.1, 0.1, 0.0, 0.0])
    result = qan.predict(features, use_multi_head=False)
    print(f"Predicted: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Attention scores: {np.array(result['attention_scores'])[:4]}")  # Show first 4
    print()
    
    # Test multi-head attention
    print("Test 2: Multi-head attention")
    result = qan.predict(features, use_multi_head=True)
    print(f"Predicted: {result['emotion']} (confidence: {result['confidence']:.3f})")
    print(f"Probabilities: {result['probability_distribution']}\n")
    
    # Test amplitude amplification
    print("Test 3: Amplitude amplification")
    amplitudes = np.ones(8, dtype=complex) / np.sqrt(8)
    amplified = qan.apply_amplitude_amplification(amplitudes, target_indices=[0, 1], iterations=3)
    print(f"Original amplitudes: {np.abs(amplitudes)[:4]}")
    print(f"Amplified amplitudes: {np.abs(amplified)[:4]}")
    print()
    
    print("QAN demonstration complete.")
