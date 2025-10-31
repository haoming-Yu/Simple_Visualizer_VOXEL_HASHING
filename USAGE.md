# Voxel Hashing Visualizer - Usage Guide

## 🚀 Quick Start

```bash
cd /home/hmy/voxel_hashing/Simple_visualization
python3 quick_start.py
```

## 🖥️ GUI Visualizer (Recommended)

### Launch
```bash
python3 visual.py
```

### UI Features
- **Window size**: 1600x1000 (resizable)
- **Image size**: 500x500 px (normal), 800x800 px (fullscreen)
- **High-quality scaling**: LANCZOS4 interpolation

### Controls

#### Mouse
- **Select directory**: Click "Select Output Directory"
- **Playback**: Play/Pause button
- **Frame navigation**: Slider and navigation buttons
- **Speed**: 0.1x to 5.0x via speed slider
- **Fullscreen**: Toggle the "Fullscreen" checkbox

#### Keyboard shortcuts
- **Left/Right**: Previous/Next frame
- **Home/End**: First/Last frame
- **Space**: Play/Pause
- **Esc**: Exit fullscreen

### Display modes
1. **Normal**: 500x500 images for everyday viewing
2. **Fullscreen**: 800x800 images for detailed inspection

## 📊 Command-line Viewer

### Launch
```bash
# Interactive mode
python3 simple_viewer.py --interactive

# Show a specific frame
python3 simple_viewer.py --frame 10

# Save a frame as an image
python3 simple_viewer.py --frame 5 --save frame_005.png
```

### Features
- **Figure size**: 16x12 inches (high-res)
- **Typography**: Bold titles for readability
- **Interactive commands**:
  - `n`: Next frame
  - `p`: Previous frame
  - `g <num>`: Go to frame
  - `q`: Quit

## 📁 Expected Directory Structure

```
output/
├── depth/     (grayscale depth images)
├── albedo/    (color albedo images)
├── normal/    (RGB-encoded normals)
└── surface/   (shaded surface render)
```

## 🔧 Troubleshooting

### Images appear too small
- Use fullscreen mode (toggle Fullscreen)
- Resize the window
- Use the command-line viewer (larger figures)

### Keyboard shortcuts don't work
- Ensure the window has focus (click anywhere on it)
- Check if you're in fullscreen mode

### Performance issues
- Reduce playback speed
- Use the command-line viewer
- Close other apps to free memory

## 💡 Tips

1. **Quick browse**: Use Left/Right arrow keys
2. **Detailed analysis**: Switch to fullscreen
3. **Export**: Use the CLI viewer to save frames
4. **Batch review**: Use interactive mode to browse all frames
