import sys

try:
    from PIL import Image  # type: ignore[reportMissingImports]
except ImportError:
    print("Error: Pillow library is not installed. Install it with 'pip install pillow'.")
    sys.exit(1)

def process_image(image_path, output_path, key):
    try:
        img = Image.open(image_path)
        img = img.convert("RGB")
        width, height = img.size
        
        new_img = Image.new("RGB", (width, height))
        new_pixels = new_img.load()

        for x in range(width):
            for y in range(height):
                r, g, b = img.getpixel((x, y))
                
                r ^= key
                g ^= key
                b ^= key
                
                new_pixels[x, y] = (r, g, b)
        
        new_img.save(output_path, compress_level=0)
        print("Success! Perfect copy saved to: " + output_path)

    except Exception as e:
        print("Error processing image: " + str(e))

while True:
    print("\n--- Image Encryption Tool ---")
    choice = input("Enter 'encrypt' or 'decrypt' or 'exit': ").strip().lower()
    
    if choice == "exit":
        print("Goodbye!")
        break
        
    if choice == "encrypt" or choice == "decrypt":
        input_file = input("Enter image filename (e.g., sample.png): ").strip().strip('"')
        
        try:
            secret_key = int(input("Enter encryption key (1-255): "))
            if not (1 <= secret_key <= 255):
                print("Key must be between 1 and 255.")
                continue
        except ValueError:
            print("Invalid key!")
            continue
            
        output_file = "encrypted_image.png" if choice == "encrypt" else "decrypted_image.png"
        
        try:
            process_image(input_file, output_file, secret_key)
        except Exception as e:
            print("An error occurred: " + str(e))
    else:
        print("Invalid choice!")