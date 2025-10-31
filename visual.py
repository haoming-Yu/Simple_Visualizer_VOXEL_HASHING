#!/usr/bin/env python3
"""
Voxel Hashing Visualization Tool
Displays depth, albedo, normal, and surface images in a synchronized video player
"""

import cv2
import numpy as np
import os
import glob
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading
import time

class VoxelVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Voxel Hashing Visualizer")
        self.root.geometry("1600x1000")
        # Make window resizable
        self.root.minsize(1200, 800)
        
        # Data storage
        self.depth_images = []
        self.albedo_images = []
        self.normal_images = []
        self.surface_images = []
        self.current_frame = 0
        self.total_frames = 0
        self.is_playing = False
        self.play_speed = 1.0
        
        # UI setup
        self.setup_ui()
        
        # Load default directory if exists
        default_dir = "/home/hmy/voxel_hashing/voxel_hashing/build/output"
        if os.path.exists(default_dir):
            self.load_images(default_dir)
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Control panel
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Directory selection
        ttk.Button(control_frame, text="Select Output Directory", 
                  command=self.select_directory).pack(side=tk.LEFT, padx=(0, 10))
        
        # Add some spacing
        ttk.Separator(control_frame, orient='vertical').pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        # Playback controls
        ttk.Button(control_frame, text="◀◀", 
                  command=self.first_frame).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="◀", 
                  command=self.prev_frame).pack(side=tk.LEFT, padx=2)
        
        self.play_button = ttk.Button(control_frame, text="▶", 
                                    command=self.toggle_play)
        self.play_button.pack(side=tk.LEFT, padx=2)
        
        ttk.Button(control_frame, text="▶", 
                  command=self.next_frame).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="▶▶", 
                  command=self.last_frame).pack(side=tk.LEFT, padx=2)
        
        # Frame info
        self.frame_label = ttk.Label(control_frame, text="Frame: 0/0", font=('Arial', 10, 'bold'))
        self.frame_label.pack(side=tk.LEFT, padx=(20, 0))
        
        # Speed control
        ttk.Label(control_frame, text="Speed:").pack(side=tk.LEFT, padx=(20, 5))
        self.speed_var = tk.DoubleVar(value=1.0)
        speed_scale = ttk.Scale(control_frame, from_=0.1, to=5.0, 
                               variable=self.speed_var, orient=tk.HORIZONTAL, length=100)
        speed_scale.pack(side=tk.LEFT, padx=5)
        
        # Add separator
        ttk.Separator(control_frame, orient='vertical').pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        # Fullscreen toggle
        self.fullscreen_var = tk.BooleanVar()
        fullscreen_check = ttk.Checkbutton(control_frame, text="Fullscreen", 
                                         variable=self.fullscreen_var,
                                         command=self.toggle_fullscreen)
        fullscreen_check.pack(side=tk.LEFT, padx=5)
        
        # Frame slider
        self.frame_var = tk.IntVar()
        self.frame_slider = ttk.Scale(main_frame, from_=0, to=0, 
                                     variable=self.frame_var, orient=tk.HORIZONTAL,
                                     command=self.on_slider_change)
        self.frame_slider.pack(fill=tk.X, pady=(0, 10))
        
        # Image display area
        image_frame = ttk.Frame(main_frame)
        image_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create 2x2 grid for images
        self.image_labels = {}
        image_types = ['depth', 'albedo', 'normal', 'surface']
        positions = [(0, 0), (0, 1), (1, 0), (1, 1)]
        
        for img_type, (row, col) in zip(image_types, positions):
            # Title
            title_label = ttk.Label(image_frame, text=img_type.upper(), 
                                   font=('Arial', 14, 'bold'))
            title_label.grid(row=row*2, column=col, pady=(0, 8))
            
            # Image display
            img_label = ttk.Label(image_frame, text="No image", 
                                 relief=tk.SUNKEN, anchor=tk.CENTER,
                                 font=('Arial', 10))
            img_label.grid(row=row*2+1, column=col, padx=8, pady=8, 
                          sticky="nsew")
            self.image_labels[img_type] = img_label
        
        # Configure grid weights
        for i in range(2):
            image_frame.grid_rowconfigure(i*2+1, weight=1)
            image_frame.grid_columnconfigure(i, weight=1)
        
        # Bind keyboard shortcuts
        self.root.bind('<Left>', lambda e: self.prev_frame())
        self.root.bind('<Right>', lambda e: self.next_frame())
        self.root.bind('<Home>', lambda e: self.first_frame())
        self.root.bind('<End>', lambda e: self.last_frame())
        self.root.bind('<space>', lambda e: self.toggle_play())
        self.root.bind('<Escape>', lambda e: self.exit_fullscreen())
        self.root.focus_set()  # Enable keyboard focus
    
    def select_directory(self):
        """Select output directory containing image folders"""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.load_images(directory)
    
    def load_images(self, directory):
        """Load images from the specified directory"""
        try:
            # Find all PNG files in each subdirectory
            subdirs = ['depth', 'albedo', 'normal', 'surface']
            image_lists = {subdir: [] for subdir in subdirs}
            
            for subdir in subdirs:
                subdir_path = os.path.join(directory, subdir)
                if os.path.exists(subdir_path):
                    # Find all PNG files and sort by frame number
                    pattern = os.path.join(subdir_path, "*.png")
                    files = glob.glob(pattern)
                    files.sort(key=lambda x: int(os.path.basename(x).split('.')[0]))
                    image_lists[subdir] = files
            
            # Check if we have any images
            if not any(image_lists.values()):
                messagebox.showerror("Error", "No images found in the selected directory")
                return
            
            # Load images
            self.depth_images = self.load_image_sequence(image_lists['depth'])
            self.albedo_images = self.load_image_sequence(image_lists['albedo'])
            self.normal_images = self.load_image_sequence(image_lists['normal'])
            self.surface_images = self.load_image_sequence(image_lists['surface'])
            
            # Determine total frames
            self.total_frames = max(len(self.depth_images), len(self.albedo_images),
                                  len(self.normal_images), len(self.surface_images))
            
            if self.total_frames == 0:
                messagebox.showerror("Error", "No valid images found")
                return
            
            # Update UI
            self.current_frame = 0
            self.frame_slider.config(to=max(0, self.total_frames - 1))
            self.frame_var.set(0)
            self.update_frame_info()
            self.display_current_frame()
            
            print(f"Loaded {self.total_frames} frames from {directory}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load images: {str(e)}")
    
    def load_image_sequence(self, file_list):
        """Load a sequence of images from file list"""
        images = []
        for file_path in file_list:
            try:
                img = cv2.imread(file_path)
                if img is not None:
                    # Convert BGR to RGB for display
                    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    images.append(img_rgb)
            except Exception as e:
                print(f"Warning: Could not load {file_path}: {e}")
        return images
    
    def display_current_frame(self):
        """Display the current frame in all image panels"""
        if self.total_frames == 0:
            return
        
        # Ensure current_frame is within bounds
        self.current_frame = max(0, min(self.current_frame, self.total_frames - 1))
        
        # Display each image type
        image_data = {
            'depth': self.depth_images,
            'albedo': self.albedo_images,
            'normal': self.normal_images,
            'surface': self.surface_images
        }
        
        for img_type, images in image_data.items():
            if self.current_frame < len(images) and images[self.current_frame] is not None:
                img = images[self.current_frame]
                
                # Resize image to fit in the display area
                display_img = self.resize_for_display(img)
                
                # Convert to PhotoImage
                pil_img = Image.fromarray(display_img)
                photo = ImageTk.PhotoImage(pil_img)
                
                # Update label
                self.image_labels[img_type].config(image=photo, text="")
                self.image_labels[img_type].image = photo  # Keep a reference
            else:
                self.image_labels[img_type].config(image="", text="No image")
    
    def resize_for_display(self, img, max_size=500):
        """Resize image to fit display area while maintaining aspect ratio"""
        h, w = img.shape[:2]
        if max(h, w) <= max_size:
            return img
        
        if h > w:
            new_h = max_size
            new_w = int(w * max_size / h)
        else:
            new_w = max_size
            new_h = int(h * max_size / w)
        
        return cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_LANCZOS4)
    
    def update_frame_info(self):
        """Update frame information display"""
        self.frame_label.config(text=f"Frame: {self.current_frame + 1}/{self.total_frames}")
    
    def on_slider_change(self, value):
        """Handle slider change"""
        self.current_frame = int(float(value))
        self.update_frame_info()
        self.display_current_frame()
    
    def first_frame(self):
        """Go to first frame"""
        self.current_frame = 0
        self.frame_var.set(0)
        self.update_frame_info()
        self.display_current_frame()
    
    def last_frame(self):
        """Go to last frame"""
        self.current_frame = max(0, self.total_frames - 1)
        self.frame_var.set(self.current_frame)
        self.update_frame_info()
        self.display_current_frame()
    
    def prev_frame(self):
        """Go to previous frame"""
        if self.current_frame > 0:
            self.current_frame -= 1
            self.frame_var.set(self.current_frame)
            self.update_frame_info()
            self.display_current_frame()
    
    def next_frame(self):
        """Go to next frame"""
        if self.current_frame < self.total_frames - 1:
            self.current_frame += 1
            self.frame_var.set(self.current_frame)
            self.update_frame_info()
            self.display_current_frame()
    
    def toggle_play(self):
        """Toggle play/pause"""
        if self.is_playing:
            self.is_playing = False
            self.play_button.config(text="▶")
        else:
            self.is_playing = True
            self.play_button.config(text="⏸")
            self.play_loop()
    
    def play_loop(self):
        """Main play loop"""
        if self.is_playing:
            self.next_frame()
            # Schedule next frame based on speed
            delay = int(1000 / (30 * self.speed_var.get()))  # 30 FPS base
            self.root.after(delay, self.play_loop)
    
    def toggle_fullscreen(self):
        """Toggle fullscreen mode"""
        if self.fullscreen_var.get():
            self.root.attributes('-fullscreen', True)
            # Increase image size for fullscreen
            self.resize_for_display = lambda img, max_size=800: self._resize_for_display(img, max_size)
        else:
            self.root.attributes('-fullscreen', False)
            # Reset to normal size
            self.resize_for_display = lambda img, max_size=500: self._resize_for_display(img, max_size)
        # Refresh current frame
        self.display_current_frame()
    
    def _resize_for_display(self, img, max_size=500):
        """Internal resize function"""
        h, w = img.shape[:2]
        if max(h, w) <= max_size:
            return img
        
        if h > w:
            new_h = max_size
            new_w = int(w * max_size / h)
        else:
            new_w = max_size
            new_h = int(h * max_size / w)
        
        return cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_LANCZOS4)
    
    def exit_fullscreen(self):
        """Exit fullscreen mode"""
        if self.fullscreen_var.get():
            self.fullscreen_var.set(False)
            self.toggle_fullscreen()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

def main():
    """Main function"""
    root = tk.Tk()
    app = VoxelVisualizer(root)
    app.run()

if __name__ == "__main__":
    main()
