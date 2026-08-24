from agent import generate_linkedin_post


def main():
    print("LinkedIn Post Generator Agent\n")

    topic = input("Enter the topic of your post: ").strip()
    language = input(
        "Enter the language (e.g., English, Bengali, Spanish): "
    ).strip()

    print("\nGenerating your post...\n")

    post = generate_linkedin_post(topic, language)

    print("-" * 60)
    print(post)
    print("-" * 60)


if __name__ == "__main__":
    main()