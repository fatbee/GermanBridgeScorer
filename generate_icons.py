#!/usr/bin/env python3
"""
Generate PWA icons for German Bridge Scorer
Requires: pip install pillow
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
except ImportError:
    print("❌ PIL (Pillow) not installed!")
    print("Install with: pip install pillow")
    exit(1)

def create_icon(size, filename):
    """Create a gradient icon with card emoji and text"""
    
    # Create image with gradient background
    img = Image.new('RGB', (size, size))
    draw = ImageDraw.Draw(img)
    
    # Draw gradient (purple to violet)
    for y in range(size):
        # Calculate color for this row
        ratio = y / size
        r = int(102 + (118 - 102) * ratio)  # 667eea to 764ba2
        g = int(126 + (75 - 126) * ratio)
        b = int(234 + (162 - 234) * ratio)
        
        draw.rectangle([(0, y), (size, y+1)], fill=(r, g, b))
    
    # Draw white circle background for emoji
    circle_size = int(size * 0.6)
    circle_pos = (size - circle_size) // 2
    draw.ellipse(
        [(circle_pos, circle_pos), (circle_pos + circle_size, circle_pos + circle_size)],
        fill='white',
        outline=None
    )
    
    # Try to add text (may not work on all systems without proper fonts)
    try:
        # Try to use a nice font
        font_size = int(size * 0.35)
        try:
            # Try common font paths
            font_paths = [
                '/System/Library/Fonts/Supplemental/Arial Unicode.ttf',  # Mac
                'C:\\Windows\\Fonts\\seguiemj.ttf',  # Windows emoji
                'C:\\Windows\\Fonts\\arial.ttf',  # Windows
                '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',  # Linux
            ]
            font = None
            for path in font_paths:
                if os.path.exists(path):
                    font = ImageFont.truetype(path, font_size)
                    break
            
            if font is None:
                font = ImageFont.load_default()
        except:
            font = ImageFont.load_default()
        
        # Draw card emoji
        emoji = "🎴"
        bbox = draw.textbbox((0, 0), emoji, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        text_x = (size - text_width) // 2
        text_y = (size - text_height) // 2 - int(size * 0.05)
        
        draw.text((text_x, text_y), emoji, fill='#667eea', font=font)
        
        # Draw text below
        small_font_size = int(size * 0.12)
        try:
            small_font = ImageFont.truetype(font.path, small_font_size) if hasattr(font, 'path') else font
        except:
            small_font = font
        
        text = "德國橋牌"
        bbox = draw.textbbox((0, 0), text, font=small_font)
        text_width = bbox[2] - bbox[0]
        text_x = (size - text_width) // 2
        text_y = int(size * 0.75)
        
        draw.text((text_x, text_y), text, fill='white', font=small_font)
        
    except Exception as e:
        print(f"⚠️  Could not add text: {e}")
        print("   Icon will be created with gradient only")
    
    # Save image
    img.save(filename, 'PNG')
    print(f"✅ Created {filename} ({size}x{size})")

def main():
    print("🎨 Generating PWA icons for German Bridge Scorer...\n")
    
    # Create icons
    create_icon(192, 'icon-192.png')
    create_icon(512, 'icon-512.png')
    
    print("\n✅ Icons created successfully!")
    print("\n📂 Files created:")
    print("   - icon-192.png (192x192)")
    print("   - icon-512.png (512x512)")
    print("\n📱 Next steps:")
    print("   1. Make sure all PWA files are in the same folder:")
    print("      - GermanBridge.html")
    print("      - manifest.json")
    print("      - service-worker.js")
    print("      - icon-192.png")
    print("      - icon-512.png")
    print("   2. Host on HTTPS server (GitHub Pages, Netlify, etc.)")
    print("   3. Open in Chrome/Safari and install!")
    print("\n🎉 Your PWA is ready!")

if __name__ == '__main__':
    main()

