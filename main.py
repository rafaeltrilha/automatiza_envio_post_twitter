from functions import TwitterBot
import config
import time
import os

def main():
    # Initialize the Twitter bot
    bot = TwitterBot(
        api_key=config.TWITTER_API_KEY,
        api_secret=config.TWITTER_API_SECRET,
        access_token=config.TWITTER_ACCESS_TOKEN,
        access_token_secret=config.TWITTER_ACCESS_TOKEN_SECRET
    )

    # Create posts directory if it doesn't exist
    if not os.path.exists(config.POSTS_DIR):
        os.makedirs(config.POSTS_DIR)

    while True:
        try:
            # Check for new posts in the posts directory
            posts = bot.get_pending_posts()
            
            for post in posts:
                # Post the content to Twitter
                success = bot.post_tweet(post['content'])
                if success:
                    # Mark post as published
                    bot.mark_as_posted(post['file_path'])
                    print(f"Successfully posted: {post['content'][:50]}...")
                else:
                    print(f"Failed to post: {post['content'][:50]}...")

            # Wait for some time before checking for new posts
            time.sleep(300)  # Wait 5 minutes between checks

        except Exception as e:
            print(f"An error occurred: {str(e)}")
            time.sleep(60)  # Wait 1 minute before retrying if there's an error

if __name__ == "__main__":
    main()