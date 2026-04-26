"""
Facial Emotion Model Training Script

Trains a 2D CNN for facial emotion detection from facial landmarks/features.
For academic demonstration purposes.

Model: 2D Convolutional Neural Network
Input: Facial feature maps (simulated from landmarks)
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
IMAGE_SIZE = 48  # Simplified facial feature map
NUM_EPOCHS = 50
LEARNING_RATE = 0.001
BATCH_SIZE = 16


class FacialEmotionModel(nn.Module):
    """
    2D CNN for facial emotion classification
    """
    def __init__(self, num_emotions=NUM_EMOTIONS):
        super(FacialEmotionModel, self).__init__()
        
        # Conv block 1
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
        self.bn1 = nn.BatchNorm2d(32)
        self.relu1 = nn.ReLU()
        self.pool1 = nn.MaxPool2d(2, 2)
        
        # Conv block 2
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.bn2 = nn.BatchNorm2d(64)
        self.relu2 = nn.ReLU()
        self.pool2 = nn.MaxPool2d(2, 2)
        
        # Conv block 3
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.bn3 = nn.BatchNorm2d(128)
        self.relu3 = nn.ReLU()
        self.pool3 = nn.MaxPool2d(2, 2)
        
        # Conv block 4
        self.conv4 = nn.Conv2d(128, 256, kernel_size=3, padding=1)
        self.bn4 = nn.BatchNorm2d(256)
        self.relu4 = nn.ReLU()
        self.pool4 = nn.MaxPool2d(2, 2)
        
        # Flatten size: 256 * (48/16) * (48/16) = 256 * 3 * 3 = 2304
        self.flatten_size = 256 * 3 * 3
        
        # Fully connected layers
        self.fc1 = nn.Linear(self.flatten_size, 512)
        self.dropout1 = nn.Dropout(0.5)
        self.fc2 = nn.Linear(512, 128)
        self.dropout2 = nn.Dropout(0.5)
        self.fc3 = nn.Linear(128, num_emotions)
        self.softmax = nn.Softmax(dim=1)
    
    def forward(self, x):
        # Conv blocks
        x = self.pool1(self.relu1(self.bn1(self.conv1(x))))
        x = self.pool2(self.relu2(self.bn2(self.conv2(x))))
        x = self.pool3(self.relu3(self.bn3(self.conv3(x))))
        x = self.pool4(self.relu4(self.bn4(self.conv4(x))))
        
        # Flatten
        x = x.view(x.size(0), -1)
        
        # FC layers
        x = self.dropout1(nn.ReLU()(self.fc1(x)))
        x = self.dropout2(nn.ReLU()(self.fc2(x)))
        x = self.fc3(x)
        x = self.softmax(x)
        
        return x


def generate_synthetic_facial_data(num_samples=1000, image_size=IMAGE_SIZE):
    """
    Generate synthetic facial emotion data (simulated facial feature maps)
    
    Returns:
        X: Facial feature maps (num_samples, 1, image_size, image_size)
        y: Emotion labels (num_samples,)
    """
    X = []
    y = []
    
    for emotion_id in range(NUM_EMOTIONS):
        samples_per_class = num_samples // NUM_EMOTIONS
        
        for _ in range(samples_per_class):
            # Base facial feature map with noise
            face_map = np.random.randn(image_size, image_size) * 0.1
            
            # Add emotion-specific facial patterns
            if emotion_id == 0:  # happy (mouth smile, cheek raise)
                # Mouth region (bottom third)
                face_map[32:, 16:32] += np.random.uniform(0.5, 1.0, (16, 16))
                # Cheek region
                face_map[16:32, 8:16] += np.random.uniform(0.3, 0.6, (16, 8))
                face_map[16:32, 32:40] += np.random.uniform(0.3, 0.6, (16, 8))
                
            elif emotion_id == 1:  # sad (mouth frown, brow down)
                # Mouth region (frown)
                face_map[36:, 20:28] -= np.random.uniform(0.3, 0.7, (12, 8))
                # Brow region (down)
                face_map[8:16, :] -= np.random.uniform(0.2, 0.5, (8, 48))
                
            elif emotion_id == 2:  # angry (brow down, jaw forward)
                # Brow region (furrowed)
                face_map[8:16, 16:32] += np.random.uniform(0.6, 1.0, (8, 16))
                # Jaw region (tense)
                face_map[40:, :] += np.random.uniform(0.4, 0.7, (8, 48))
                
            elif emotion_id == 3:  # fearful (eyes wide, brow raise)
                # Eye region (wide)
                face_map[16:24, 12:20] += np.random.uniform(0.5, 0.9, (8, 8))
                face_map[16:24, 28:36] += np.random.uniform(0.5, 0.9, (8, 8))
                # Brow region (raised)
                face_map[4:12, :] += np.random.uniform(0.3, 0.6, (8, 48))
                
            elif emotion_id == 4:  # surprised (eyes wide, jaw drop, brow raise)
                # Eyes wide
                face_map[14:26, 10:22] += np.random.uniform(0.6, 1.0, (12, 12))
                face_map[14:26, 26:38] += np.random.uniform(0.6, 1.0, (12, 12))
                # Jaw drop
                face_map[38:, 18:30] += np.random.uniform(0.5, 0.8, (10, 12))
                # Brow raise
                face_map[2:10, :] += np.random.uniform(0.4, 0.7, (8, 48))
                
            else:  # neutral (balanced)
                face_map += np.random.uniform(0.0, 0.2, (image_size, image_size))
            
            X.append(face_map)
            y.append(emotion_id)
    
    X = np.array(X, dtype=np.float32)
    y = np.array(y, dtype=np.int64)
    
    # Add channel dimension (batch, channel, height, width)
    X = X[:, np.newaxis, :, :]
    
    # Shuffle
    indices = np.random.permutation(len(X))
    X = X[indices]
    y = y[indices]
    
    return X, y


def train_model():
    """
    Train the facial emotion model
    """
    print("=" * 60)
    print("Facial Emotion Model Training")
    print("=" * 60)
    
    # Generate synthetic data
    print("\n[1/4] Generating synthetic facial data...")
    X_train, y_train = generate_synthetic_facial_data(num_samples=1000)
    X_test, y_test = generate_synthetic_facial_data(num_samples=200)
    
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    print(f"Facial map shape: {X_train[0].shape}")
    print(f"Emotions: {EMOTIONS}")
    
    # Convert to PyTorch tensors
    X_train_tensor = torch.FloatTensor(X_train)
    y_train_tensor = torch.LongTensor(y_train)
    X_test_tensor = torch.FloatTensor(X_test)
    y_test_tensor = torch.LongTensor(y_test)
    
    # Initialize model
    print("\n[2/4] Initializing 2D CNN model...")
    model = FacialEmotionModel()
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
    
    model_path = output_dir / "facial_emotion_model.pt"
    torch.save({
        'model_state_dict': model.state_dict(),
        'emotions': EMOTIONS,
        'image_size': IMAGE_SIZE,
        'num_emotions': NUM_EMOTIONS,
        'test_accuracy': accuracy
    }, model_path)
    
    print(f"\n✓ Model saved to: {model_path}")
    print(f"  - Test accuracy: {accuracy:.2f}%")
    print(f"  - Model size: {model_path.stat().st_size / 1024:.2f} KB")
    
    return model, accuracy


if __name__ == "__main__":
    model, accuracy = train_model()
    print("\nFacial emotion model training complete!")
