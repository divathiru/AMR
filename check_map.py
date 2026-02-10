#!/usr/bin/env python3
"""Check if a point is free space on the map"""
import sys
from PIL import Image
import yaml

# Load map metadata
with open('/home/amr/amr_map.yaml', 'r') as f:
    map_info = yaml.safe_load(f)

resolution = map_info['resolution']
origin_x = map_info['origin'][0]
origin_y = map_info['origin'][1]

# Load map image
img = Image.open('/home/amr/amr_map.pgm')
width, height = img.size
pixels = img.load()

print(f"Map: {width}x{height} at {resolution}m/px")
print(f"Origin: ({origin_x}, {origin_y})")
print(f"Map covers: X[{origin_x:.2f} to {origin_x + width*resolution:.2f}]")
print(f"            Y[{origin_y:.2f} to {origin_y + height*resolution:.2f}]")
print()

# Check some points
test_points = [
    (0.0, 0.0, "Origin/Start"),
    (1.0, 0.5, "Your goal"),
    (0.5, 0.0, "0.5m forward"),
    (0.3, 0.0, "0.3m forward"),
    (0.0, 0.3, "0.3m left"),
    (-0.5, 0.0, "0.5m backward"),
]

print("Point check (254=free, 0=obstacle, 205=unknown):")
print("-" * 55)
for x, y, name in test_points:
    # Convert world coords to pixel coords
    px = int((x - origin_x) / resolution)
    py = height - 1 - int((y - origin_y) / resolution)
    
    if 0 <= px < width and 0 <= py < height:
        val = pixels[px, py]
        if val > 230:
            status = "FREE ✓"
        elif val < 50:
            status = "OBSTACLE ✗"
        else:
            status = "UNKNOWN ?"
        print(f"  ({x:6.2f}, {y:6.2f}) pixel=({px:3d},{py:3d}) val={val:3d} {status}  [{name}]")
    else:
        print(f"  ({x:6.2f}, {y:6.2f}) OUT OF MAP  [{name}]")

# Find some guaranteed free points near origin
print()
print("Finding free points near robot start (0,0):")
print("-" * 55)
found = 0
for dx in range(-20, 21, 5):
    for dy in range(-20, 21, 5):
        x = dx * resolution
        y = dy * resolution
        px = int((x - origin_x) / resolution)
        py = height - 1 - int((y - origin_y) / resolution)
        if 0 <= px < width and 0 <= py < height:
            val = pixels[px, py]
            if val > 230 and found < 10:
                dist = (x**2 + y**2)**0.5
                if 0.3 < dist < 2.0:
                    print(f"  FREE: ({x:.2f}, {y:.2f}) dist={dist:.2f}m")
                    found += 1