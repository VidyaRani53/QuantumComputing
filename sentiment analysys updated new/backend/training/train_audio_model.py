"""
Audio Emotion Model Training Script

Trains a 1D CNN for audio-based emotion detection from spectral features.
For academic demonstration purposes.

Model: 1D Convolutional Neural Network
Input: Audio spectral features (simulated MFCCs)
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
NUM_MFCC = 40  # Number of MFCC features
TIME_STEPS = 100  # Time steps in audio
NUM_EPOCHS = 50
LEARNING_RATE = 0.001
BATCH_SIZE = 16


class AudioEmotionModel(nn.Module):
    """
    1D CNN for audio emotion classification from spectral features
    """
    def __init__(self, input_channels=1, num_mfcc=NUM_MFCC, time_steps=TIME_STEPS, num_emotions=NUM_EMOTIONS):
        super(AudioEmotionModel, self).__init__()
        
        # Conv layers
        self.conv1 = nn.Conv1d(input_channels, 32, kernel_size=5, padding=2)
        self.bn1 = nn.BatchNorm1d(32)
        self.relu1 = nn.ReLU()
        self.pool1 = nn.MaxPool1d(2)
        
        self.conv2 = nn.Conv1d(32, 64, kernel_size=5, padding=2)
        self.bn2 = nn.BatchNorm1d(64)
        self.relu2 = nn.ReLU()
        self.pool2 = nn.MaxPool1d(2)
        
        self.conv3 = nn.Conv1d(64, 128, kernel_size=3, padding=1)
        self.bn3 = nn.BatchNorm1d(128)
        self.relu3 = nn.ReLU()
        self.pool3 = nn.MaxPool1d(2)
        
        # Calculate flattened size
        flatten_size = 128 * (num_mfcc // 8)
        
        # Fully connected layers
        self.fc1 = nn.Linear(flatten_size, 128)
        self.dropout1 = nn.Dropout(0.4)
        self.fc2 = nn.Linear(128, 64)
        self.dropout2 = nn.Dropout(0.4)
        self.fc3 = nn.Linear(64, num_emotions)
        self.softmax = nn.Softmax(dim=1)
    
    def forward(self, x):
        # Conv blocks
        x = self.conv1(x)
        x = self.bn1(x)
        x = self.relu1(x)
        x = self.pool1(x)
        
        x = self.conv2(x)
        x = self.bn2(x)
        x = self.relu2(x)
        x = self.pool2(x)
        
        x = self.conv3(x)
        x = self.bn3(x)
        x = self.relu3(x)
        x = self.pool3(x)
        
        # Flatten
        x = x.view(x.size(0), -1)
        
        # FC layers
        x = self.fc1(x)
        x = self.dropout1(x)
        x = nn.ReLU()(x)
        
        x = self.fc2(x)
        x = self.dropout2(x)
        x = nn.ReLU()(x)
        
        x = self.fc3(x)
        x = self.softmax(x)
        
        return x


def generate_synthetic_audio_data(num_samples=1000):
    """
    Generate synthetic audio emotion data (simulated MFCCs)
    
    Returns:
        X: Audio features (num_samples, 1, NUM_MFCC)
        y: Emotion labels (num_samples,)
    """
    X = []
    y = []
    
    for emotion_id in range(NUM_EMOTIONS):
        samples_per_class = num_samples // NUM_EMOTIONS
        
        for _ in range(samples_per_class):
            # Base spectral features with noise
            audio_features = np.random.randn(NUM_MFCC) * 0.2
            
            # Add emotion-specific spectral patterns
            if emotion_id == 0:  # happy (higher frequencies, upward trend)
                audio_features[20:] += np.random.uniform(0.4, 0.8, 20)
                audio_features += np.linspace(0, 0.3, NUM_MFCC)
            elif emotion_id == 1:  # sad (lower frequencies, downward trend)
                audio_features[:20] += np.random.uniform(0.4, 0.8, 20)
                audio_features += np.linspace(0.3, 0, NUM_MFCC)
            elif emotion_id == 2:  # angry (high energy, mid frequencies)
                audio_features[10:30] += np.random.uniform(0.6, 1.0, 20)
            elif emotion_id == 3:  # fearful (variable energy)
                audio_features[15:25] += np.random.uniform(0.3, 0.7, 10)
            elif emotion_id == 4:  # surprised (sharp peaks)
                peak_indices = np.random.choice(NUM_MFCC, 5, replace=False)
                audio_features[peak_indices] += np.random.uniform(0.7, 1.2, 5)
            else:  # neutral (balanced)
                audio_features += np.random.uniform(0.1, 0.3, NUM_MFCC)
            
            X.append(audio_features)
            y.append(emotion_id)
    
    X = np.array(X, dtype=np.float32)
    y = np.array(y, dtype=np.int64)
    
    # Add channel dimension (batch, channel, features)
    X = X[:, np.newaxis, :]
    
    # Shuffle
    indices = np.random.permutation(len(X))
    X = X[indices]
    y = y[indices]
    
    return X, y


def train_model():
    """
    Train the audio emotion model
    """
    print("=" * 60)
    print("Audio Emotion Model Training")
    print("=" * 60)
    
    # Generate synthetic data
    print("\n[1/4] Generating synthetic audio data...")
    X_train, y_train = generate_synthetic_audio_data(num_samples=1000)
    X_test, y_test = generate_synthetic_audio_data(num_samples=200)
    
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    print(f"Audio features shape: {X_train[0].shape}")
    print(f"Emotions: {EMOTIONS}")
    
    # Convert to PyTorch tensors
    X_train_tensor = torch.FloatTensor(X_train)
    y_train_tensor = torch.LongTensor(y_train)
    X_test_tensor = torch.FloatTensor(X_test)
    y_test_tensor = torch.LongTensor(y_test)
    
    # Initialize model
    print("\n[2/4] Initializing 1D CNN model...")
    model = AudioEmotionModel()
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
    
    print(f"Trainable parameters: {sum(p.numel() for p in model.parameters())}")
    
    # Training loop
    print(f"\n[3/4] Training for {NUM_EPOCHS} epochs...")
    model.train()
    
    for epoch in range(NUM_EPOCHS):
        total_loss = 0
        correct = 0
        total = 0
        
        for i in range(0, len(X_train_tensor), BATCH_SIZE):
            batch_X = X_train_tensor[i:i+BATCH_SIZE]
            batch_y = y_train_tensor[i:i+BATCH_SIZE]
            
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += batch_y.size(0)
            correct += (predicted == batch_y).sum().item()
        
        if (epoch + 1) % 10 == 0:
            avg_loss = total_loss / (len(X_train_tensor) // BATCH_SIZE)
            accuracy = 100 * correct / total
            print(f"Epoch [{epoch+1}/{NUM_EPOCHS}] - Loss: {avg_loss:.4f}, Accuracy: {accuracy:.2f}%")
    
    # Evaluate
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
    
    model_path = output_dir / "audio_emotion_model.pt"
    torch.save({
        'model_state_dict': model.state_dict(),
        'emotions': EMOTIONS,
        'num_mfcc': NUM_MFCC,
        'time_steps': TIME_STEPS,
        'num_emotions': NUM_EMOTIONS,
        'test_accuracy': accuracy
    }, model_path)
    
    print(f"\n✓ Model saved to: {model_path}")
    print(f"  - Test accuracy: {accuracy:.2f}%")
    print(f"  - Model size: {model_path.stat().st_size / 1024:.2f} KB")
    
    return model, accuracy


if __name__ == "__main__":
    model, accuracy = train_model()
    print("\nAudio emotion model training complete!")
