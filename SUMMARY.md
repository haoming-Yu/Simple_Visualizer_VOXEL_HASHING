# Voxel Hashing Visualization Tools

This directory contains multiple visualization tools for viewing the output of the voxel hashing reconstruction system.

## Files Overview

### Main Visualization Tools

1. **`visual.py`** - Full-featured GUI visualizer
   - Tkinter-based interface
   - Synchronized 2x2 grid display
   - Play/pause video functionality
   - Frame navigation controls
   - Speed adjustment

2. **`simple_viewer.py`** - Command-line matplotlib viewer
   - Matplotlib-based display
   - Interactive mode for browsing
   - Save individual frames
   - Command-line interface

3. **`quick_start.py`** - Auto-detection launcher
   - Automatically chooses best available method
   - Falls back gracefully if dependencies missing
   - One-command startup

### Utility Files

4. **`example_usage.py`** - Usage examples and dependency checking
5. **`run_visualizer.sh`** - Bash launcher script
6. **`requirements.txt`** - Python dependencies
7. **`README.md`** - Detailed documentation

## Quick Start

### Option 1: Quick Start (Recommended)
```bash
cd /home/hmy/voxel_hashing/Simple_visualization
python3 quick_start.py
```

### Option 2: GUI Visualizer
```bash
cd /home/hmy/voxel_hashing/Simple_visualization
python3 visual.py
```

### Option 3: Command Line Viewer
```bash
cd /home/hmy/voxel_hashing/Simple_visualization
python3 simple_viewer.py --interactive
```

## Features

### GUI Visualizer (`visual.py`)
- ✅ 2x2 synchronized grid display
- ✅ Play/pause video playback
- ✅ Frame slider navigation
- ✅ Speed control (0.1x to 5.0x)
- ✅ Directory selection
- ✅ Auto-loading from default path
- ✅ Responsive image resizing

### Command Line Viewer (`simple_viewer.py`)
- ✅ Matplotlib-based display
- ✅ Interactive browsing mode
- ✅ Frame saving functionality
- ✅ Command-line arguments
- ✅ No GUI dependencies required

## Image Types Displayed

1. **Depth** - Grayscale depth map
2. **Albedo** - Surface color information
3. **Normal** - Surface normal vectors (RGB encoded)
4. **Surface** - Rendered surface with lighting

## Dependencies

- Python 3.6+
- OpenCV (`opencv-python`)
- NumPy
- Matplotlib
- Pillow (PIL)
- Tkinter (usually included with Python)

## Directory Structure Expected

```
output/
├── depth/
│   ├── 00000.png
│   ├── 00001.png
│   └── ...
├── albedo/
│   ├── 00000.png
│   ├── 00001.png
│   └── ...
├── normal/
│   ├── 00000.png
│   ├── 00001.png
│   └── ...
└── surface/
    ├── 00000.png
    ├── 00001.png
    └── ...
```

## Troubleshooting

### GUI Not Working
- Try `simple_viewer.py` instead
- Check if tkinter is installed: `python3 -c "import tkinter"`

### Matplotlib Issues
- Install matplotlib: `pip install matplotlib`
- Check display backend: `echo $DISPLAY`

### No Images Found
- Ensure voxel hashing program has been run
- Check directory path in the scripts
- Verify PNG files exist in subdirectories

### Performance Issues
- Reduce image size in the GUI
- Use command-line viewer for large sequences
- Adjust playback speed

## Usage Examples

### View Specific Frame
```bash
python3 simple_viewer.py --frame 10
```

### Save Frame as Image
```bash
python3 simple_viewer.py --frame 5 --save frame_005.png
```

### Interactive Browsing
```bash
python3 simple_viewer.py --interactive
```

### Custom Directory
```bash
python3 simple_viewer.py --dir /path/to/your/output
```

## Integration with Voxel Hashing

The visualizers are designed to work with the output from the modified voxel hashing system that now generates:
- Depth maps in `output/depth/`
- Albedo maps in `output/albedo/`
- Normal maps in `output/normal/`
- Surface-rendered images in `output/surface/`

The surface rendering uses Phong lighting with camera-following illumination for realistic visualization.
