"""
Text Emotion Model Training Script

Trains a simple neural network for text-based emotion detection.
For academic demonstration purposes.

Model: Simple feedforward neural network
Input: Text embeddings (simulated)
Output: 6 emotion classes
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
from pathlib import Path

# Emotion labels
EMOTIONS = ['happy', 'sad', 'angry', 'fearful', 'surprised', 'neutral']
NUM_EMOTIONS = len(EMOTIONS)

# Model hyperparameters
EMBEDDING_DIM = 128
HIDDEN_DIM = 64
NUM_EPOCHS = 50
LEARNING_RATE = 0.001
BATCH_SIZE = 16


class TextEmotionModel(nn.Module):
    """
    Simple feedforward neural network for text emotion classification
    """
    def __init__(self, input_dim=EMBEDDING_DIM, hidden_dim=HIDDEN_DIM, output_dim=NUM_EMOTIONS):
        super(TextEmotionModel, self).__init__()
        
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu1 = nn.ReLU()
        self.dropout1 = nn.Dropout(0.3)
        
        self.fc2 = nn.Linear(hidden_dim, hidden_dim // 2)
        self.relu2 = nn.ReLU()
        self.dropout2 = nn.Dropout(0.3)
        
        self.fc3 = nn.Linear(hidden_dim // 2, output_dim)
        self.softmax = nn.Softmax(dim=1)
    
    def forward(self, x):
        x = self.fc1(x)
        x = self.relu1(x)
        x = self.dropout1(x)
        
        x = self.fc2(x)
        x = self.relu2(x)
        x = self.dropout2(x)
        
        x = self.fc3(x)
        x = self.softmax(x)
        
        return x


def generate_synthetic_data(num_samples=1000):
    """
    Generate synthetic text emotion data for training
    
    Returns:
        X: Text embeddings (num_samples, EMBEDDING_DIM)
        y: Emotion labels (num_samples,)
    """
    X = []
    y = []
    
    for emotion_id in range(NUM_EMOTIONS):
        samples_per_class = num_samples // NUM_EMOTIONS
        
        # Create emotion-specific patterns
        for _ in range(samples_per_class):
            # Base embedding with noise
            embedding = np.random.randn(EMBEDDING_DIM) * 0.3
            
            # Add emotion-specific features
            if emotion_id == 0:  # happy
                embedding[0:20] += np.random.uniform(0.5, 1.0, 20)
            elif emotion_id == 1:  # sad
                embedding[20:40] += np.random.uniform(0.5, 1.0, 20)
            elif emotion_id == 2:  # angry
                embedding[40:60] += np.random.uniform(0.5, 1.0, 20)
            elif emotion_id == 3:  # fearful
                embedding[60:80] += np.random.uniform(0.5, 1.0, 20)
            elif emotion_id == 4:  # surprised
                embedding[80:100] += np.random.uniform(0.5, 1.0, 20)
            else:  # neutral
                embedding[100:120] += np.random.uniform(0.5, 1.0, 20)
            
            X.append(embedding)
            y.append(emotion_id)
    
    X = np.array(X, dtype=np.float32)
    y = np.array(y, dtype=np.int64)
    
    # Shuffle
    indices = np.random.permutation(len(X))
    X = X[indices]
    y = y[indices]
    
    return X, y


def train_model():
    """
    Train the text emotion model
    """
    print("=" * 60)
    print("Text Emotion Model Training")
    print("=" * 60)
    
    # Generate synthetic data
    print("\n[1/4] Generating synthetic training data...")
    X_train, y_train = generate_synthetic_data(num_samples=1000)
    X_test, y_test = generate_synthetic_data(num_samples=200)
    
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    print(f"Emotions: {EMOTIONS}")
    
    # Convert to PyTorch tensors
    X_train_tensor = torch.FloatTensor(X_train)
    y_train_tensor = torch.LongTensor(y_train)
    X_test_tensor = torch.FloatTensor(X_test)
    y_test_tensor = torch.LongTensor(y_test)
    
    # Initialize model
    print("\n[2/4] Initializing model...")
    model = TextEmotionModel()
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
    
    print(f"Model architecture:\n{model}")
    print(f"Trainable parameters: {sum(p.numel() for p in model.parameters())}")
    
    # Training loop
    print(f"\n[3/4] Training for {NUM_EPOCHS} epochs...")
    model.train()
    
    for epoch in range(NUM_EPOCHS):
        # Mini-batch training
        total_loss = 0
        correct = 0
        total = 0
        
        for i in range(0, len(X_train_tensor), BATCH_SIZE):
            batch_X = X_train_tensor[i:i+BATCH_SIZE]
            batch_y = y_train_tensor[i:i+BATCH_SIZE]
            
            # Forward pass
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = criterion(outputs, batch_y)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            # Track metrics
            total_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += batch_y.size(0)
            correct += (predicted == batch_y).sum().item()
        
        # Print progress every 10 epochs
        if (epoch + 1) % 10 == 0:
            avg_loss = total_loss / (len(X_train_tensor) // BATCH_SIZE)
            accuracy = 100 * correct / total
            print(f"Epoch [{epoch+1}/{NUM_EPOCHS}] - Loss: {avg_loss:.4f}, Accuracy: {accuracy:.2f}%")
    
    # Evaluate on test set
    print("\n[4/4] Evaluating on test set...")
    model.eval()
    with torch.no_grad():
        outputs = model(X_test_tensor)
        _, predicted = torch.max(outputs.data, 1)
        accuracy = 100 * (predicted == y_test_tensor).sum().item() / len(y_test_tensor)
        print(f"Test Accuracy: {accuracy:.2f}%")
    
    # Save model
    output_dir = Path("backend/trained_models")
    output_dir.mkdir(exist_ok=True)
    
    model_path = output_dir / "text_emotion_model.pt"
    torch.save({
        'model_state_dict': model.state_dict(),
        'emotions': EMOTIONS,
        'embedding_dim': EMBEDDING_DIM,
        'hidden_dim': HIDDEN_DIM,
        'num_emotions': NUM_EMOTIONS,
        'test_accuracy': accuracy
    }, model_path)
    
    print(f"\n✓ Model saved to: {model_path}")
    print(f"  - Test accuracy: {accuracy:.2f}%")
    print(f"  - Model size: {model_path.stat().st_size / 1024:.2f} KB")
    
    return model, accuracy


if __name__ == "__main__":
    model, accuracy = train_model()
    print("\nText emotion model training complete!")
