import tweepy
import os
import json
from datetime import datetime

class TwitterBot:
    def __init__(self, api_key, api_secret, access_token, access_token_secret):
        """Initialize Twitter API client."""
        # Initialize modern Twitter API v2 client
        self.auth = tweepy.OAuthHandler(api_key, api_secret)
        self.auth.set_access_token(access_token, access_token_secret)
        
        # We need both client for v2 endpoints and api for media upload
        self.client = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )
        self.api = tweepy.API(self.auth)

    def upload_media(self, image_path):
        """Upload media file to Twitter.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            int: Media ID if successful, None if failed
        """
        try:
            # Upload the image
            media = self.api.media_upload(filename=image_path)
            return media.media_id
        except Exception as e:
            print(f"Error uploading media: {str(e)}")
            return None

    def create_tweet(self, text, image_path=None):
        """Create a new tweet with text and optional image.
        
        Args:
            text (str): The text content of the tweet
            image_path (str, optional): Path to an image file to attach
            
        Returns:
            dict: Tweet data if successful, None if failed
        """
        try:
            # If we have an image, upload it first
            media_ids = None
            if image_path and os.path.exists(image_path):
                media_id = self.upload_media(image_path)
                if media_id:
                    media_ids = [media_id]
            
            # Create the tweet with or without media
            response = self.client.create_tweet(
                text=text,
                media_ids=media_ids
            )
            return response.data
        except Exception as e:
            print(f"Error posting tweet: {str(e)}")
            return None

    def get_pending_posts(self, posts_dir="posts"):
        """Get list of pending posts from the posts directory."""
        pending_posts = []
        
        # Check all files in the posts directory
        if os.path.exists(posts_dir):
            for filename in os.listdir(posts_dir):
                if filename.endswith(".txt"):
                    file_path = os.path.join(posts_dir, filename)
                    
                    # Check if file has been posted
                    posted_marker = file_path + ".posted"
                    if not os.path.exists(posted_marker):
                        # Read the content of the post
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read().strip()
                        
                        # Look for an image with the same name
                        base_name = os.path.splitext(file_path)[0]
                        image_path = None
                        for ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
                            img = base_name + ext
                            if os.path.exists(img):
                                image_path = img
                                break
                        
                        pending_posts.append({
                            'content': content,
                            'file_path': file_path,
                            'image_path': image_path
                        })
        
        return pending_posts

    def post_tweet(self, content):
        """Post a tweet to Twitter (alias for create_tweet)."""
        result = self.create_tweet(content)
        return result is not None

    def mark_as_posted(self, file_path):
        """Mark a post as completed by creating a .posted file."""
        posted_marker = file_path + ".posted"
        
        # Create a marker file with timestamp
        with open(posted_marker, 'w') as f:
            json.dump({
                'posted_at': datetime.now().isoformat(),
                'original_file': file_path
            }, f)