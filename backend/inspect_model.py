import h5py

file_path = "app/models/cnn_lstm_pose_model.h5"

with h5py.File(file_path, 'r') as f:
    print("Keys:", list(f.keys()))
    
    if 'model_weights' in f:
        print("\nLayers in model:")
        for layer in f['model_weights'].keys():
            print(layer)