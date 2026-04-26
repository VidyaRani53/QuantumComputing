"""
Model Loader Utility

Loads all trained emotion detection models for demonstration purposes.
Shows that models can be loaded and used in the pipeline.

For academic demonstration - models loaded but not integrated into main app.
"""

import torch
import torch.nn as nn
from pathlib import Path
from typing import Dict, Optional
import numpy as np


class TextEmotionModel(nn.Module):
    """Text emotion model architecture"""
    def __init__(self, input_dim=128, hidden_dim=64, output_dim=6):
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
        x = self.dropout1(self.relu1(self.fc1(x)))
        x = self.dropout2(self.relu2(self.fc2(x)))
        return self.softmax(self.fc3(x))


class AudioEmotionModel(nn.Module):
    """Audio emotion model architecture"""
    def __init__(self, input_channels=1, num_mfcc=40, time_steps=100, num_emotions=6):
        super(AudioEmotionModel, self).__init__()
        self.conv1 = nn.Conv1d(input_channels, 32, kernel_size=5, padding=2)
        self.bn1 = nn.BatchNorm1d(32)
        self.pool1 = nn.MaxPool1d(2)
        
        self.conv2 = nn.Conv1d(32, 64, kernel_size=5, padding=2)
        self.bn2 = nn.BatchNorm1d(64)
        self.pool2 = nn.MaxPool1d(2)
        
        self.conv3 = nn.Conv1d(64, 128, kernel_size=3, padding=1)
        self.bn3 = nn.BatchNorm1d(128)
        self.pool3 = nn.MaxPool1d(2)
        
        flatten_size = 128 * (num_mfcc // 8)
        self.fc1 = nn.Linear(flatten_size, 128)
        self.dropout1 = nn.Dropout(0.4)
        self.fc2 = nn.Linear(128, 64)
        self.dropout2 = nn.Dropout(0.4)
        self.fc3 = nn.Linear(64, num_emotions)
        self.softmax = nn.Softmax(dim=1)
    
    def forward(self, x):
        x = self.pool1(nn.ReLU()(self.bn1(self.conv1(x))))
        x = self.pool2(nn.ReLU()(self.bn2(self.conv2(x))))
        x = self.pool3(nn.ReLU()(self.bn3(self.conv3(x))))
        x = x.view(x.size(0), -1)
        x = self.dropout1(nn.ReLU()(self.fc1(x)))
        x = self.dropout2(nn.ReLU()(self.fc2(x)))
        return self.softmax(self.fc3(x))


class FacialEmotionModel(nn.Module):
    """Facial emotion model architecture"""
    def __init__(self, num_emotions=6):
        super(FacialEmotionModel, self).__init__()
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
        self.bn1 = nn.BatchNorm2d(32)
        self.pool1 = nn.MaxPool2d(2, 2)
        
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.bn2 = nn.BatchNorm2d(64)
        self.pool2 = nn.MaxPool2d(2, 2)
        
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.bn3 = nn.BatchNorm2d(128)
        self.pool3 = nn.MaxPool2d(2, 2)
        
        self.conv4 = nn.Conv2d(128, 256, kernel_size=3, padding=1)
        self.bn4 = nn.BatchNorm2d(256)
        self.pool4 = nn.MaxPool2d(2, 2)
        
        self.fc1 = nn.Linear(256 * 3 * 3, 512)
        self.dropout1 = nn.Dropout(0.5)
        self.fc2 = nn.Linear(512, 128)
        self.dropout2 = nn.Dropout(0.5)
        self.fc3 = nn.Linear(128, num_emotions)
        self.softmax = nn.Softmax(dim=1)
    
    def forward(self, x):
        x = self.pool1(nn.ReLU()(self.bn1(self.conv1(x))))
        x = self.pool2(nn.ReLU()(self.bn2(self.conv2(x))))
        x = self.pool3(nn.ReLU()(self.bn3(self.conv3(x))))
        x = self.pool4(nn.ReLU()(self.bn4(self.conv4(x))))
        x = x.view(x.size(0), -1)
        x = self.dropout1(nn.ReLU()(self.fc1(x)))
        x = self.dropout2(nn.ReLU()(self.fc2(x)))
        return self.softmax(self.fc3(x))


class QuantumEmotionClassifier(nn.Module):
    """Quantum-inspired emotion classifier"""
    def __init__(self, input_dim=8, hidden_dim=16, num_emotions=6):
        super(QuantumEmotionClassifier, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, num_emotions)
        self.softmax = nn.Softmax(dim=1)
    
    def forward(self, x):
        return self.softmax(self.fc2(self.relu(self.fc1(x))))


class ModelLoader:
    """
    Utility class to load all trained emotion detection models
    """
    
    def __init__(self, models_dir: str = "backend/trained_models"):
        self.models_dir = Path(models_dir)
        self.loaded_models = {}
        self.model_info = {}
    
    def load_text_model(self) -> Optional[TextEmotionModel]:
        """Load trained text emotion model"""
        model_path = self.models_dir / "text_emotion_model.pt"
        
        if not model_path.exists():
            print(f"⚠ Text model not found: {model_path}")
            return None
        
        try:
            checkpoint = torch.load(model_path, map_location=torch.device('cpu'))
            model = TextEmotionModel(
                input_dim=checkpoint.get('embedding_dim', 128),
                hidden_dim=checkpoint.get('hidden_dim', 64),
                output_dim=checkpoint.get('num_emotions', 6)
            )
            model.load_state_dict(checkpoint['model_state_dict'])
            model.eval()
            
            self.loaded_models['text'] = model
            self.model_info['text'] = {
                'emotions': checkpoint['emotions'],
                'accuracy': checkpoint.get('test_accuracy', 0),
                'size_kb': model_path.stat().st_size / 1024
            }
            
            print(f"✓ Loaded text model (accuracy: {checkpoint.get('test_accuracy', 0):.2f}%)")
            return model
            
        except Exception as e:
            print(f"✗ Error loading text model: {e}")
            return None
    
    def load_audio_model(self) -> Optional[AudioEmotionModel]:
        """Load trained audio emotion model"""
        model_path = self.models_dir / "audio_emotion_model.pt"
        
        if not model_path.exists():
            print(f"⚠ Audio model not found: {model_path}")
            return None
        
        try:
            checkpoint = torch.load(model_path, map_location=torch.device('cpu'))
            model = AudioEmotionModel(
                num_mfcc=checkpoint.get('num_mfcc', 40),
                num_emotions=checkpoint.get('num_emotions', 6)
            )
            model.load_state_dict(checkpoint['model_state_dict'])
            model.eval()
            
            self.loaded_models['audio'] = model
            self.model_info['audio'] = {
                'emotions': checkpoint['emotions'],
                'accuracy': checkpoint.get('test_accuracy', 0),
                'size_kb': model_path.stat().st_size / 1024
            }
            
            print(f"✓ Loaded audio model (accuracy: {checkpoint.get('test_accuracy', 0):.2f}%)")
            return model
            
        except Exception as e:
            print(f"✗ Error loading audio model: {e}")
            return None
    
    def load_facial_model(self) -> Optional[FacialEmotionModel]:
        """Load trained facial emotion model"""
        model_path = self.models_dir / "facial_emotion_model.pt"
        
        if not model_path.exists():
            print(f"⚠ Facial model not found: {model_path}")
            return None
        
        try:
            checkpoint = torch.load(model_path, map_location=torch.device('cpu'))
            model = FacialEmotionModel(num_emotions=checkpoint.get('num_emotions', 6))
            model.load_state_dict(checkpoint['model_state_dict'])
            model.eval()
            
            self.loaded_models['facial'] = model
            self.model_info['facial'] = {
                'emotions': checkpoint['emotions'],
                'accuracy': checkpoint.get('test_accuracy', 0),
                'size_kb': model_path.stat().st_size / 1024
            }
            
            print(f"✓ Loaded facial model (accuracy: {checkpoint.get('test_accuracy', 0):.2f}%)")
            return model
            
        except Exception as e:
            print(f"✗ Error loading facial model: {e}")
            return None
    
    def load_quantum_models(self) -> Dict[str, QuantumEmotionClassifier]:
        """Load all quantum-inspired models"""
        quantum_models = {}
        quantum_codes = ['qpm', 'qem', 'qdmn', 'qan', 'qimmn']
        
        for code in quantum_codes:
            model_path = self.models_dir / f"quantum_{code}_model.pt"
            
            if not model_path.exists():
                print(f"⚠ Quantum {code.upper()} model not found")
                continue
            
            try:
                checkpoint = torch.load(model_path, map_location=torch.device('cpu'))
                model = QuantumEmotionClassifier(num_emotions=checkpoint.get('num_emotions', 6))
                model.load_state_dict(checkpoint['model_state_dict'])
                model.eval()
                
                quantum_models[code] = model
                self.loaded_models[f'quantum_{code}'] = model
                self.model_info[f'quantum_{code}'] = {
                    'name': checkpoint.get('model_name', code.upper()),
                    'emotions': checkpoint['emotions'],
                    'accuracy': checkpoint.get('test_accuracy', 0),
                    'size_kb': model_path.stat().st_size / 1024
                }
                
                print(f"✓ Loaded quantum {code.upper()} (accuracy: {checkpoint.get('test_accuracy', 0):.2f}%)")
                
            except Exception as e:
                print(f"✗ Error loading quantum {code.upper()}: {e}")
        
        return quantum_models
    
    def load_all_models(self):
        """Load all available trained models"""
        print("\n" + "="*60)
        print("Loading Trained Emotion Detection Models")
        print("="*60 + "\n")
        
        self.load_text_model()
        self.load_audio_model()
        self.load_facial_model()
        self.load_quantum_models()
        
        print("\n" + "="*60)
        print(f"Successfully loaded {len(self.loaded_models)} models")
        print("="*60)
        
        return self.loaded_models
    
    def get_summary(self) -> Dict:
        """Get summary of all loaded models"""
        return {
            'num_models': len(self.loaded_models),
            'models': list(self.loaded_models.keys()),
            'info': self.model_info
        }
    
    def demonstrate_inference(self):
        """Demonstrate that models can make predictions"""
        print("\n" + "="*60)
        print("Model Inference Demonstration")
        print("="*60 + "\n")
        
        # Text model demo
        if 'text' in self.loaded_models:
            print("Text Model:")
            sample_input = torch.randn(1, 128)  # Random text embedding
            with torch.no_grad():
                output = self.loaded_models['text'](sample_input)
                probs = output.numpy()[0]
                predicted_idx = np.argmax(probs)
                emotions = self.model_info['text']['emotions']
                print(f"  Predicted: {emotions[predicted_idx]} (confidence: {probs[predicted_idx]:.3f})")
        
        # Audio model demo
        if 'audio' in self.loaded_models:
            print("\nAudio Model:")
            sample_input = torch.randn(1, 1, 40)  # Random audio features
            with torch.no_grad():
                output = self.loaded_models['audio'](sample_input)
                probs = output.numpy()[0]
                predicted_idx = np.argmax(probs)
                emotions = self.model_info['audio']['emotions']
                print(f"  Predicted: {emotions[predicted_idx]} (confidence: {probs[predicted_idx]:.3f})")
        
        # Facial model demo
        if 'facial' in self.loaded_models:
            print("\nFacial Model:")
            sample_input = torch.randn(1, 1, 48, 48)  # Random facial feature map
            with torch.no_grad():
                output = self.loaded_models['facial'](sample_input)
                probs = output.numpy()[0]
                predicted_idx = np.argmax(probs)
                emotions = self.model_info['facial']['emotions']
                print(f"  Predicted: {emotions[predicted_idx]} (confidence: {probs[predicted_idx]:.3f})")
        
        print("\n" + "="*60)


# Example usage
if __name__ == "__main__":
    loader = ModelLoader()
    models = loader.load_all_models()
    
    print("\n" + "="*60)
    print("Model Summary")
    print("="*60)
    
    summary = loader.get_summary()
    for model_key, info in summary['info'].items():
        model_name = info.get('name', model_key)
        accuracy = info.get('accuracy', 0)
        size = info.get('size_kb', 0)
        print(f"\n{model_key:20s}")
        print(f"  Name: {model_name}")
        print(f"  Accuracy: {accuracy:.2f}%")
        print(f"  Size: {size:.2f} KB")
    
    # Demonstrate inference
    loader.demonstrate_inference()
    
    print("\n✓ All models loaded and ready for use!")
