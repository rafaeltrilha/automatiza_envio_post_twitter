import tweepy
import os
import json
from datetime import datetime

class TwitterBot:
    def __init__(self, api_key, api_secret, access_token, access_token_secret):
        """Initialize Twitter API client."""
        auth = tweepy.OAuthHandler(api_key, api_secret)
        auth.set_access_token(access_token, access_token_secret)
        self.api = tweepy.API(auth)
        self.client = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )

    def get_pending_posts(self, posts_dir="posts"):
        """Get list of pending posts from the posts directory."""
        pending_posts = []
        
        # Check all files in the posts directory
        for filename in os.listdir(posts_dir):
            if filename.endswith(".txt"):
                file_path = os.path.join(posts_dir, filename)
                
                # Check if file has been posted
                posted_marker = file_path + ".posted"
                if not os.path.exists(posted_marker):
                    # Read the content of the post
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read().strip()
                    
                    pending_posts.append({
                        'content': content,
                        'file_path': file_path
                    })
        
        return pending_posts

    def post_tweet(self, content):
        """Post a tweet to Twitter."""
        try:
            # Create the tweet
            self.client.create_tweet(text=content)
            return True
        except Exception as e:
            print(f"Error posting tweet: {str(e)}")
            return False

    def mark_as_posted(self, file_path):
        """Mark a post as completed by creating a .posted file."""
        posted_marker = file_path + ".posted"
        
        # Create a marker file with timestamp
        with open(posted_marker, 'w') as f:
            json.dump({
                'posted_at': datetime.now().isoformat(),
                'original_file': file_path
            }, f)

    def delete_posted_content(self, file_path):
        """Optionally delete the original content file after posting."""
        try:
            os.remove(file_path)
            return True
        except Exception as e:
            print(f"Error deleting file: {str(e)}")
            return False