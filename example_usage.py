#!/usr/bin/env python3
"""
Example usage of the Voxel Hashing Visualizer
"""

import os
import sys

def check_dependencies():
    """Check if required dependencies are available"""
    missing_deps = []
    
    try:
        import cv2
    except ImportError:
        missing_deps.append("opencv-python")
    
    try:
        import numpy
    except ImportError:
        missing_deps.append("numpy")
    
    try:
        import matplotlib
    except ImportError:
        missing_deps.append("matplotlib")
    
    try:
        import tkinter
    except ImportError:
        missing_deps.append("tkinter (usually included with Python)")
    
    if missing_deps:
        print("Missing dependencies:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\nInstall with: pip install -r requirements.txt")
        return False
    
    return True

def main():
    print("Voxel Hashing Visualizer - Example Usage")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\nPlease install missing dependencies first.")
        return
    
    # Check if output directory exists
    output_dir = "/home/hmy/voxel_hashing/voxel_hashing/build/output"
    if not os.path.exists(output_dir):
        print(f"Output directory not found: {output_dir}")
        print("Please run the voxel hashing program first to generate images.")
        return
    
    # Check for image subdirectories
    subdirs = ['depth', 'albedo', 'normal', 'surface']
    found_subdirs = []
    
    for subdir in subdirs:
        subdir_path = os.path.join(output_dir, subdir)
        if os.path.exists(subdir_path):
            png_files = [f for f in os.listdir(subdir_path) if f.endswith('.png')]
            found_subdirs.append((subdir, len(png_files)))
            print(f"Found {len(png_files)} {subdir} images")
    
    if not found_subdirs:
        print("No image subdirectories found!")
        return
    
    print(f"\nFound {len(found_subdirs)} image types")
    
    # Choose visualization method
    print("\nChoose visualization method:")
    print("1. GUI Visualizer (recommended)")
    print("2. Simple Matplotlib Viewer")
    print("3. Interactive Command Line")
    
    try:
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == "1":
            print("Starting GUI visualizer...")
            from visual import VoxelVisualizer
            import tkinter as tk
            root = tk.Tk()
            app = VoxelVisualizer(root)
            app.run()
            
        elif choice == "2":
            print("Starting matplotlib viewer...")
            from simple_viewer import SimpleImageViewer
            viewer = SimpleImageViewer(output_dir)
            if viewer.total_frames > 0:
                viewer.display_frame(0)
            else:
                print("No images to display")
                
        elif choice == "3":
            print("Starting interactive mode...")
            from simple_viewer import SimpleImageViewer
            viewer = SimpleImageViewer(output_dir)
            if viewer.total_frames > 0:
                viewer.interactive_mode()
            else:
                print("No images to display")
        else:
            print("Invalid choice")
            
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
