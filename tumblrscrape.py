#!/usr/bin/env python3
import pytumblr
import requests
import os
import random
from pathlib import Path
from datetime import datetime

# Configuration
API_KEY = 'elft91riZAz7EETySVZrXpAiQLEC9EuFVufvFufx4wiJ0t6KnX'
BLOG_NAME = 'calvinandhobbes-daily'
OUTPUT_DIR = os.path.expanduser('~/Pictures/CalvinAndHobbes')

# Initialize client (read-only, no OAuth needed)
client = pytumblr.TumblrRestClient(API_KEY)

# Create output directory
Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

def download_image(url, filepath):
    """Download an image from URL to filepath"""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Downloaded: {filepath}")
        return True
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False

def scrape_random_image(blog_name):
    """Scrape a random image from a Tumblr blog"""
    # Get blog info to find total post count
    blog_info = client.blog_info(blog_name)
    total_posts = blog_info['blog']['total_posts']
    
    print(f"Total posts on blog: {total_posts}")
    
    # Pick a random offset
    max_offset = min(total_posts - 1, 1000)  # Tumblr API limits offset
    random_offset = random.randint(0, max_offset)
    
    print(f"Fetching post at offset {random_offset}...")
    
    # Get posts at random offset
    posts = client.posts(blog_name, limit=20, offset=random_offset)
    
    if not posts.get('posts'):
        print("No posts found")
        return
    
    # Filter to only photo posts
    photo_posts = [p for p in posts['posts'] if p['type'] == 'photo']
    
    if not photo_posts:
        print("No photo posts found in this batch, trying again...")
        return scrape_random_image(blog_name)  # Retry
    
    # Pick a random photo post from the batch
    post = random.choice(photo_posts)
    
    # Get first photo from the post
    photo = post.get('photos', [])[0]
    original = photo['original_size']
    url = original['url']
    
    # Get file extension
    ext = os.path.splitext(url.split('?')[0])[1]
    if not ext:
        ext = '.jpg'
    
    # Create filename with timestamp
    timestamp = datetime.now().strftime('%Y-%m-%d_%H%M%S')
    filename = f'random_{timestamp}{ext}'
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    # Download
    if download_image(url, filepath):
        print(f"Successfully downloaded random comic!")
        return filepath
    
    return None

if __name__ == '__main__':
    scrape_random_image(BLOG_NAME)