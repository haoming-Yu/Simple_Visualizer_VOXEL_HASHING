#!/usr/bin/env python3
"""
Quick start script for Voxel Hashing Visualizer
Automatically detects the best available visualization method
"""

import os
import sys

def main():
    print("Voxel Hashing Visualizer - Quick Start")
    print("=" * 40)
    
    # Check for output directory
    output_dir = "/home/hmy/voxel_hashing/voxel_hashing/build/output"
    if not os.path.exists(output_dir):
        print(f"❌ Output directory not found: {output_dir}")
        print("Please run the voxel hashing program first to generate images.")
        return
    
    # Check for images
    subdirs = ['depth', 'albedo', 'normal', 'surface']
    image_counts = {}
    
    for subdir in subdirs:
        subdir_path = os.path.join(output_dir, subdir)
        if os.path.exists(subdir_path):
            png_files = [f for f in os.listdir(subdir_path) if f.endswith('.png')]
            image_counts[subdir] = len(png_files)
        else:
            image_counts[subdir] = 0
    
    total_images = sum(image_counts.values())
    print(f"📁 Found {total_images} total images:")
    for subdir, count in image_counts.items():
        print(f"   {subdir}: {count} images")
    
    if total_images == 0:
        print("❌ No images found!")
        return
    
    # Try GUI first, fallback to matplotlib
    try:
        print("\n🖥️  Starting GUI visualizer...")
        from visual import VoxelVisualizer
        import tkinter as tk
        
        root = tk.Tk()
        app = VoxelVisualizer(root)
        app.run()
        
    except ImportError as e:
        print(f"❌ GUI not available: {e}")
        print("🔄 Falling back to matplotlib viewer...")
        
        try:
            from simple_viewer import SimpleImageViewer
            viewer = SimpleImageViewer(output_dir)
            if viewer.total_frames > 0:
                print(f"📊 Displaying frame 0 of {viewer.total_frames}")
                viewer.display_frame(0)
            else:
                print("❌ No images to display")
        except ImportError as e2:
            print(f"❌ Matplotlib not available: {e2}")
            print("Please install dependencies: pip install -r requirements.txt")
    
    except Exception as e:
        print(f"❌ Error starting GUI: {e}")
        print("🔄 Falling back to matplotlib viewer...")
        
        try:
            from simple_viewer import SimpleImageViewer
            viewer = SimpleImageViewer(output_dir)
            if viewer.total_frames > 0:
                viewer.display_frame(0)
        except Exception as e2:
            print(f"❌ Error with matplotlib: {e2}")

if __name__ == "__main__":
    main()
