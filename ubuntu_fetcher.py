# Ubuntu-Inspired Image Fetcher
# Assignment: "I am because we are"
# This program fetches an image from a URL and saves it locally.

import os
import requests

def main():
    print("🌍 Ubuntu Image Fetcher - 'I am because we are' 🌍")
    
    # 1. Ask user for an image URL
    url = input("Please enter the image URL: ").strip()
    
    # 2. Create a directory for fetched images
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)
    
    try:
        # 3. Fetch the image from the URL
        response = requests.get(url, stream=True)
        response.raise_for_status()  # raises an error if status code is not 200 OK
        
        # 4. Extract filename from URL
        filename = url.split("/")[-1]
        if not filename:  # if URL ends with '/', generate a filename
            filename = "downloaded_image.jpg"
        
        # Full path where the image will be saved
        file_path = os.path.join(folder_name, filename)
        
        # 5. Save the image in binary mode
        with open(file_path, "wb") as f:
            for chunk in response.iter_content(1024):  # download in small chunks
                f.write(chunk)
        
        print(f"✅ Image successfully saved to: {file_path}")
    
    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please make sure you entered the correct link.")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as err:
        print(f"❌ An error occurred: {err}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
