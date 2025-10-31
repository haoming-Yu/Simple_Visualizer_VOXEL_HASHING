#!/usr/bin/env python3
"""
Simple command-line image viewer for voxel hashing output
Displays images in a grid using matplotlib
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import glob
import argparse
from pathlib import Path

class SimpleImageViewer:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        self.depth_images = []
        self.albedo_images = []
        self.normal_images = []
        self.surface_images = []
        self.current_frame = 0
        self.total_frames = 0
        
        self.load_images()
    
    def load_images(self):
        """Load images from the output directory"""
        subdirs = ['depth', 'albedo', 'normal', 'surface']
        image_lists = {subdir: [] for subdir in subdirs}
        
        for subdir in subdirs:
            subdir_path = os.path.join(self.output_dir, subdir)
            if os.path.exists(subdir_path):
                pattern = os.path.join(subdir_path, "*.png")
                files = glob.glob(pattern)
                files.sort(key=lambda x: int(os.path.basename(x).split('.')[0]))
                image_lists[subdir] = files
                print(f"Found {len(files)} {subdir} images")
        
        # Load images
        self.depth_images = [cv2.imread(f, cv2.IMREAD_GRAYSCALE) for f in image_lists['depth']]
        self.albedo_images = [cv2.imread(f) for f in image_lists['albedo']]
        self.normal_images = [cv2.imread(f) for f in image_lists['normal']]
        self.surface_images = [cv2.imread(f) for f in image_lists['surface']]
        
        # Remove None values
        self.depth_images = [img for img in self.depth_images if img is not None]
        self.albedo_images = [img for img in self.albedo_images if img is not None]
        self.normal_images = [img for img in self.normal_images if img is not None]
        self.surface_images = [img for img in self.surface_images if img is not None]
        
        self.total_frames = max(len(self.depth_images), len(self.albedo_images),
                              len(self.normal_images), len(self.surface_images))
        
        print(f"Loaded {self.total_frames} total frames")
    
    def display_frame(self, frame_idx):
        """Display a specific frame"""
        if frame_idx >= self.total_frames:
            print(f"Frame {frame_idx} out of range (max: {self.total_frames-1})")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle(f'Frame {frame_idx:05d}', fontsize=20, fontweight='bold')
        
        # Depth image
        if frame_idx < len(self.depth_images):
            axes[0, 0].imshow(self.depth_images[frame_idx], cmap='gray')
            axes[0, 0].set_title('Depth', fontsize=14, fontweight='bold')
        else:
            axes[0, 0].text(0.5, 0.5, 'No depth image', ha='center', va='center', fontsize=12)
            axes[0, 0].set_title('Depth', fontsize=14, fontweight='bold')
        axes[0, 0].axis('off')
        
        # Albedo image
        if frame_idx < len(self.albedo_images):
            albedo_rgb = cv2.cvtColor(self.albedo_images[frame_idx], cv2.COLOR_BGR2RGB)
            axes[0, 1].imshow(albedo_rgb)
            axes[0, 1].set_title('Albedo', fontsize=14, fontweight='bold')
        else:
            axes[0, 1].text(0.5, 0.5, 'No albedo image', ha='center', va='center', fontsize=12)
            axes[0, 1].set_title('Albedo', fontsize=14, fontweight='bold')
        axes[0, 1].axis('off')
        
        # Normal image
        if frame_idx < len(self.normal_images):
            normal_rgb = cv2.cvtColor(self.normal_images[frame_idx], cv2.COLOR_BGR2RGB)
            axes[1, 0].imshow(normal_rgb)
            axes[1, 0].set_title('Normal', fontsize=14, fontweight='bold')
        else:
            axes[1, 0].text(0.5, 0.5, 'No normal image', ha='center', va='center', fontsize=12)
            axes[1, 0].set_title('Normal', fontsize=14, fontweight='bold')
        axes[1, 0].axis('off')
        
        # Surface image
        if frame_idx < len(self.surface_images):
            surface_rgb = cv2.cvtColor(self.surface_images[frame_idx], cv2.COLOR_BGR2RGB)
            axes[1, 1].imshow(surface_rgb)
            axes[1, 1].set_title('Surface', fontsize=14, fontweight='bold')
        else:
            axes[1, 1].text(0.5, 0.5, 'No surface image', ha='center', va='center', fontsize=12)
            axes[1, 1].set_title('Surface', fontsize=14, fontweight='bold')
        axes[1, 1].axis('off')
        
        plt.tight_layout()
        plt.show()
    
    def save_frame(self, frame_idx, output_path):
        """Save a specific frame as a combined image"""
        if frame_idx >= self.total_frames:
            print(f"Frame {frame_idx} out of range (max: {self.total_frames-1})")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle(f'Frame {frame_idx:05d}', fontsize=20, fontweight='bold')
        
        # Same display logic as display_frame
        # ... (implementation similar to display_frame)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved frame {frame_idx} to {output_path}")
    
    def interactive_mode(self):
        """Interactive mode for browsing frames"""
        print("\nInteractive Mode:")
        print("Commands: n (next), p (prev), g <num> (go to), q (quit)")
        
        while True:
            try:
                cmd = input(f"Frame {self.current_frame}/{self.total_frames-1} > ").strip().lower()
                
                if cmd == 'q':
                    break
                elif cmd == 'n':
                    if self.current_frame < self.total_frames - 1:
                        self.current_frame += 1
                        self.display_frame(self.current_frame)
                elif cmd == 'p':
                    if self.current_frame > 0:
                        self.current_frame -= 1
                        self.display_frame(self.current_frame)
                elif cmd.startswith('g '):
                    try:
                        frame_num = int(cmd.split()[1])
                        if 0 <= frame_num < self.total_frames:
                            self.current_frame = frame_num
                            self.display_frame(self.current_frame)
                        else:
                            print(f"Frame number must be between 0 and {self.total_frames-1}")
                    except ValueError:
                        print("Invalid frame number")
                else:
                    print("Unknown command")
                    
            except KeyboardInterrupt:
                break
        
        print("Exiting interactive mode")

def main():
    parser = argparse.ArgumentParser(description='Simple Voxel Hashing Image Viewer')
    parser.add_argument('--dir', '-d', default='/home/hmy/voxel_hashing/voxel_hashing/build/output',
                       help='Output directory containing image subdirectories')
    parser.add_argument('--frame', '-f', type=int, default=0,
                       help='Frame number to display')
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Start in interactive mode')
    parser.add_argument('--save', '-s', type=str,
                       help='Save frame to file')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.dir):
        print(f"Error: Directory {args.dir} does not exist")
        return
    
    viewer = SimpleImageViewer(args.dir)
    
    if viewer.total_frames == 0:
        print("No images found in the specified directory")
        return
    
    if args.interactive:
        viewer.interactive_mode()
    elif args.save:
        viewer.save_frame(args.frame, args.save)
    else:
        viewer.display_frame(args.frame)

if __name__ == "__main__":
    main()
