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

    print("Bot iniciado! Monitorando diretório de posts...")
    
    while True:
        try:
            # Check for new posts in the posts directory
            posts = bot.get_pending_posts(config.POSTS_DIR)
            
            for post in posts:
                print(f"\nEncontrando novo post: {post['file_path']}")
                print(f"Conteúdo: {post['content'][:100]}...")
                
                # Post the content to Twitter (with image if present)
                result = bot.create_tweet(
                    text=post['content'],
                    image_path=post.get('image_path')
                )
                
                if result:
                    # Mark post as published
                    bot.mark_as_posted(post['file_path'])
                    print(f"✓ Tweet postado com sucesso! ID: {result['id']}")
                    if post.get('image_path'):
                        print(f"  ✓ Imagem anexada: {os.path.basename(post['image_path'])}")
                else:
                    print("✗ Falha ao postar tweet.")

            # Wait before next check
            time.sleep(60)  # Check every minute

        except KeyboardInterrupt:
            print("\nBot finalizado pelo usuário.")
            break
        except Exception as e:
            print(f"\nErro: {str(e)}")
            time.sleep(30)  # Wait 30s before retry on error

if __name__ == "__main__":
    main()